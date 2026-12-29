# %% [markdown]
# # 4. The autoencoder
#
# An **autoencoder** is a small neural network with an odd job: its output should be a copy of its input (Goodfellow et al.,
# 2016, p. 499). Here the input is the list of clues of one login. The network has to pass them through a narrow middle layer,
# so it cannot simply hand them over. It has to learn which clue values usually go together (p. 500).
#
# It learns from **normal logins only**. It gets good at copying the kind of login it has seen many times, and stays bad at
# copying a kind it has hardly seen. So the size of its copying mistake is my measure of surprise:
#
# $$\text{score} = \frac{1}{\text{number of clues}} \sum_{\text{clues}} (\text{clue} - \text{rebuilt clue})^2$$
#
# **Why this model.** It needs no examples of attacks, and a real service has very few of those. It also shows which clue it
# failed to copy, so an alarm can be explained. **Its weak side:** nothing forces it to copy an attack badly. A strange login
# can still be rebuilt well (Bouman and Heskes, 2025, p. 1), so a low score does not prove that a login is honest.
#
# **Three versions**, so that I can see what each kind of knowledge adds:
#
# | Version | Clues | It knows |
# |---|---|---|
# | A | shared | everyone |
# | B | A and personal | everyone and this user |
# | C | B and the group ratio | everyone, this user and similar users |

# %%
import torch
from torch import nn

torch.set_num_threads(4)

VERSIONS = {"A": SHARED_CLUES, "B": SHARED_CLUES + PERSONAL_CLUES, "C": SHARED_CLUES + PERSONAL_CLUES + GROUP_CLUES}

# %% [markdown]
# ## The network
# Clues go in, shrink to 16 numbers, then to 8, grow to 16 again and come out as the same number of clues. Each step is a
# weighted sum followed by ReLU, which turns negative results into 0. Without such a bend the whole network could only draw
# straight lines. The last step has no ReLU, because a scaled clue can be negative.
#
# * **Narrow middle.** A network with too much room can copy anything and learns nothing useful (Goodfellow et al., p. 501).
#   Version A has only 9 clues, so for A the middle layer of 8 squeezes very little.
# * **Scaling.** Clues have very different sizes. Each one has its average taken away and is divided by its spread, so that no
#   clue counts for more only because its numbers are bigger. Both come from the "fit" logins only.
#
# The layer sizes and the learning rate are my starting values from `settings.json`, not results.


# %%
def build_network(inputs, layers):
    sizes = [inputs, *layers, inputs]
    steps = []
    for narrow_in, narrow_out in zip(sizes[:-1], sizes[1:]):
        steps += [nn.Linear(narrow_in, narrow_out), nn.ReLU()]
    return nn.Sequential(*steps[:-1])  # no ReLU after the last step


class Autoencoder:
    """A trained network together with the scaling it learned from."""

    def __init__(self, columns, clues_fit, layers):
        self.columns = columns
        self.average = clues_fit[columns].mean()
        self.spread = clues_fit[columns].std().replace(0, 1)  # a clue that never changes must not divide by 0
        self.network = build_network(len(columns), layers)
        self.history = None

    def scale(self, clues):
        scaled = (clues[self.columns] - self.average) / self.spread
        return torch.tensor(scaled.to_numpy(dtype=np.float32))

    def mistakes(self, clues):
        """The squared copying mistake, one row per login and one column per clue."""
        inputs = self.scale(clues)
        with torch.no_grad():
            squared = (self.network(inputs) - inputs) ** 2
        return pd.DataFrame(squared.numpy(), index=clues.index, columns=self.columns)

    def score(self, clues):
        """The average mistake of each login. High means surprising."""
        return self.mistakes(clues).to_numpy().mean(axis=1)


# %% [markdown]
# ## Training
# The network starts with random weights and copies badly. It sees 256 logins at a time (a **batch**), measures its mistake and
# moves every weight a little in the direction that makes the mistake smaller. The **learning rate** says how little. I use Adam,
# a common method that adjusts the step for each weight by itself. One pass over all logins is a **round**.
#
# **When to stop.** After every round the network copies the "tune" logins, which belong to users it does not learn from. When
# their mistake has not become smaller for 5 rounds, training stops and the weights of the best round come back. This stops the
# network from learning the fit logins by heart.
#
# The **seed** fixes the random starting weights and the order of the logins, so a run can be repeated.


# %%
def train_one_round(network, optimiser, inputs, batch, order):
    shuffled = inputs[torch.randperm(len(inputs), generator=order)]
    for rows in shuffled.split(batch):  # much faster here than a DataLoader, which fetches row by row
        optimiser.zero_grad()
        nn.functional.mse_loss(network(rows), rows).backward()
        optimiser.step()


def average_mistake(network, inputs):
    with torch.no_grad():
        return nn.functional.mse_loss(network(inputs), inputs).item()


def train_version(version, clues_fit, clues_tune, seed, settings=None):
    """Trains version "A", "B" or "C". `settings` has the shape of the "autoencoder" part of settings.json."""
    settings = SETTINGS["autoencoder"] if settings is None else settings
    torch.manual_seed(seed)  # starting weights
    order = torch.Generator().manual_seed(seed)  # order of the logins
    model = Autoencoder(VERSIONS[version], clues_fit, settings[version]["layers"])
    fit, tune = model.scale(clues_fit), model.scale(clues_tune)
    optimiser = torch.optim.Adam(model.network.parameters(), lr=settings[version]["learning_rate"])

    history, best_mistake, best_round = [], np.inf, 0
    for round_number in range(1, settings["max_rounds"] + 1):
        train_one_round(model.network, optimiser, fit, settings["batch"], order)
        mistake = average_mistake(model.network, tune)
        history.append({"round": round_number, "fit": average_mistake(model.network, fit), "tune": mistake})
        if mistake < best_mistake:
            best_mistake, best_round = mistake, round_number
            best_weights = {name: value.clone() for name, value in model.network.state_dict().items()}
        elif round_number - best_round >= settings["patience"]:
            break
    model.network.load_state_dict(best_weights)
    model.history = pd.DataFrame(history).set_index("round")
    return model


# %% [markdown]
# A check on a few real logins: training twice with the same seed gives exactly the same scores.

# %%
few_fit = all_clues(logins[logins["part"] == "fit"].head(2000))
few_tune = all_clues(logins[logins["part"] == "tune"].head(500))
two_rounds = {**SETTINGS["autoencoder"], "max_rounds": 2}
first_try, second_try = (train_version("B", few_fit, few_tune, 1, two_rounds).score(few_tune) for _ in range(2))
assert np.array_equal(first_try, second_try)
print("the same seed gives the same scores")

# %% [markdown]
# ## Two alarm lines
# A score needs a line above which it raises an alarm. I set it on the "alarm" logins: normal logins of users that the network
# neither learned from nor used to stop. The line is the score that 5% of them go above, so it costs about 5% false alarms.
# Fuentes et al. (2025, p. 9) set theirs in a similar way.
#
# There are **two lines**, one for users with fewer than 8 earlier logins and one for 8 or more. With little history the personal
# clues can say little, so the two kinds of login may score differently. With one shared line, one kind could then get more than
# its share of false alarms. No test login is used here.


# %%
def alarm_lines(scores, past_logins):
    """The score that the allowed share of normal logins goes above, for short and for long histories."""
    short = np.asarray(past_logins) < SETTINGS["short_past_below"]
    keep_quiet = 1 - SETTINGS["false_alarms"]
    scores = np.asarray(scores)
    return {"short": np.quantile(scores[short], keep_quiet), "long": np.quantile(scores[~short], keep_quiet)}


def raises_alarm(scores, past_logins, lines):
    short = np.asarray(past_logins) < SETTINGS["short_past_below"]
    return np.asarray(scores) > np.where(short, lines["short"], lines["long"])


# Made-up scores: 100 short histories scoring 1 to 100, and 100 long ones scoring ten times lower.
toy_scores = np.concatenate([np.arange(1, 101), np.arange(1, 101) / 10])
toy_past = np.repeat([0, 20], 100)
toy_alarms = raises_alarm(toy_scores, toy_past, alarm_lines(toy_scores, toy_past))
assert toy_alarms[:100].sum() == 5 and toy_alarms[100:].sum() == 5  # each kind gets its own 5%
