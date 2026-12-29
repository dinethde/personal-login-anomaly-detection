# My design decisions

One entry per question. Where an entry differs from the first project plan, the entry wins. All of this was fixed on
29 December 2026, **before any model was trained**. Numbers marked "tuned" may change once, in the tuning step, and never after
the test months are opened.

## The question
Does a model that knows the **user** catch more account takeovers than a model that only knows **everyone**, at the same number
of false alarms? Does knowing **similar users** help further?

## Data
| # | Decision | Why |
|---|---|---|
| 1 | Use 3 February to 30 November 2020. Train to 31 August, leave out 1 to 7 September, test from 8 September | The file has no takeover after 23 November. The empty week stops near-identical logins from sitting on both sides of the cut, because the published times contain some randomness |
| 2 | **Normal login** = successful, not from an attack IP, not marked as takeover | The model should learn only normal behaviour. The marks remove rows; they are never a clue |
| 3 | 20,000 random users with 5 or more normal logins **in the training months** ("regular"), 5,000 random users with fewer or who first appear later ("short"), and every user who was taken over | Personal clues need a past. Only the training months decide: my first version also counted test-month logins, which favours predictable users, and an independent check caught it |
| 4 | False alarms are counted on **random users only**, first for regular users, then for all users. In the full file short users make 64% of normal test logins, so the number for all users weighs the two groups by `population.csv` | Taken-over users were picked because they were attacked. Regular users alone would hide how the system treats people it hardly knows |
| 5 | Keep only the name of the browser and the system: `Chrome 73.0.3654` becomes `Chrome` | An update should not look like a new browser |
| 6 | Empty device type becomes `unknown`. Round-trip time is dropped | It is empty in 96% of rows |

## Clues
The five **values** of a login are country, network, browser, system and device.

**A user's past** is every earlier *successful* login in the sample, strictly before the login being scored. It uses no labels, so
a real system could do the same. Simulated attacks never enter anybody's past.

**Share for everyone.** P = (count + 1) / (n + V + 1). n is the number of normal training logins of the random users, count is how
many have this value, and V is how many different values there are. A value nobody had gets the smallest share, never zero.

**Share for one user.** s = (c + m x P) / (N + m). c is how many of the user's N earlier logins had this value. **m = 2**.
The user starts from "everyone" and moves towards their own habits as N grows.

- The formula is the published m-estimate (Zadrozny and Elkan, 2001, p. 2). **The value 2 is my own choice.** No source I read
  recommends it, and their rule of thumb would give a much larger m, for a different kind of problem (`research/S1.2-build.md`).
- Why 2: most users here have few logins (half of the regular ones have 8 or fewer), so their own habits must start to count early.

| Clue | Formula | Version |
|---|---|---|
| Surprise, five numbers | -ln(P) | A, B, C |
| Hour and weekday, four numbers | sine and cosine, so that 23:00 is close to 01:00 | A, B, C |
| Personal ratio, five numbers | ln(P / s). 0 when N = 0 | B, C |
| New for this user, five flags | 1 when c = 0 and N > 0. 0 when N = 0 | B, C |
| Length of the past | ln(1 + N) | B, C |
| Burst | ln((logins in the last 24 hours + 1) / (usual logins per day + 1)). 0 when N = 0 | B, C |
| Group ratio, one number | Sum over the five values of ln(P / g). g is the blend above, with the training logins of the *other* users in the group in place of the user's. 0 when N = 0 | C |

- **What the ratio means.** Below 0: usual for this user. Above 0: less usual for this user than for everyone.
  A never-used value always gives ln((N + m) / m), however rare it is. This repairs a fault in the usual ratio, where a value
  that is rare for everyone can look safe.
- **"Can't tell" instead of "new".** With no past, every personal clue is 0 and the past length says why. First logins stay in training.
- **Scaling.** Take away the average and divide by the spread, both from the training logins the model learns from.
- **What-if check:** m = 1, 5 and 10. The main result stays m = 2, whatever they show.

## Peer groups
- K-means on a short profile of each user: share of logins on a mobile, ln of the number of different countries, networks and
  systems, and ln(1 + logins per week). The middles come from the training months, from users with 2 or more logins.
- k from 2 to 10. Take the k with the highest Calinski-Harabasz score, and check it with the silhouette. Describe each group in words.
- **A login's group is looked up from the user's earlier logins only.** With no past there is no group.

## Models
| Model | Learns from | Settings |
|---|---|---|
| Autoencoder A, B, C | Normal training logins | inputs, 16, middle, 16, inputs. Tuned: middle A 2, B 8, C 4; learning rate A and C 0.001, B 0.003; batch 256; stops when the kept-aside error no longer falls |
| Freeman score | Counts only | ln(P / s) summed over the five values, with the smoothing of Freeman et al. (2016): (c / N) x (1 - M / (N + M)) if seen, 1 / (N + M) if not, M = 2. The attack terms are treated as equal for every login, because I have no attack history or reputation data to fill them. The term for how often a user logs in is left out too: on the training months the score caught fewer simulated attacks with it (29 Dec) |
| Logistic regression | Normal training logins, and simulated attacks from the training months | All clues of version C; both classes weigh the same; strength C = 0.01 (tuned) |

**Score of the autoencoder:** the average squared mistake over the scaled inputs. High means surprising.

**An unfair point I must state:** logistic regression has seen attacks built the same way as the test attacks. The autoencoder
has never seen an attack.

## Kept-aside logins and alarm lines
- 10% of the random users are kept aside, chosen by user: half ("tune") to stop training and to compare settings, half
  ("alarm") to set the alarm lines. The model learns from the other 90% ("fit").
- **Two alarm lines**, one for logins with fewer than 8 earlier logins and one for 8 or more. Each is the score that 5% of the
  "alarm" logins go above.
- The share of false alarms in the test months will not be exactly 5%. I report what it really is.

## Attackers
Simulated from **failed logins in the file from attack IPs**. The training attacks use rows from the training months, the test attacks
rows from the test months. One attack of each type for every 100 normal logins of regular users.

| Attacker | Knows | How it is built |
|---|---|---|
| Naive | The password | A random attack row, with every network equally likely, because one network holds 65% of the rows |
| VPN | Also the country | An attack row from the main country, with the browser, system and device of a random normal training login of another user |
| Targeted | Also the device | An attack row from the main country, with the browser, system and device the victim used most |
| Very targeted | What a real attacker knew | The takeovers marked in the data: 34 in the test months. Not simulated by me |

- **Victim:** a random regular user with at least one earlier login. Attacks that train or tune a model use only users of that part. For VPN and targeted, one whose usual country is the main country.
- **Time:** a random moment after one of the victim's normal logins, inside the same months.
- Marked takeovers and simulated attacks are never mixed into one number. Takeovers are shown as counts, split by length of the
  past, and with and without Romania, where 79 of the 141 come from.

## How I judge it
- **Main number:** the share of attacks caught when 5% of the normal test logins of regular users raise an alarm. The same point
  for every model, so the comparison is fair. The two alarm lines are judged separately, as a real system would use them.
- **All users:** the same catch rate, with the 5% counted on regular and short logins weighed by their size in the full file.
- Also: precision-recall curve and its area, share of users asked to log in again, false alarms by length of the past.
- **Five seeds.** Each changes the training and draws new attacks. All models see the same attacks within a seed.

**The idea works if both are true** (B against A, then C against A):
1. On VPN **and** on targeted attacks, the worst of its five runs is better than the best of A's five.
2. On naive attacks, its average is not lower than A's by more than A's own spread (highest minus lowest).

I also say whether it beats the Freeman score by the same test, and what C adds to B. If the answer is no, the report says no.

**Added on 29 Dec, after the first results on the training months:** a fifth rival that is no model at all, the network ratio alone.
On those months this one clue caught more simulated attacks than the autoencoder, so leaving it out would hide something. The two
rules above did not change.

## Interface between the sections
Sections run in order in one shared namespace, as cells of one notebook. A section may use names from earlier sections only.
Files use `# %%` for a code cell and `# %% [markdown]` for a text cell. Each section starts with a text cell that says what it does
and why, in plain words. Do not import one section from another.

| Section | Gives | What it is |
|---|---|---|
| runner | `QUICK`, `OPEN_TEST` | True or False. In the notebook, section 01 sets them if they are missing |
| `01_data.py` | `SETTINGS` | `settings.json` as a dictionary |
| | `VALUES` | `["country", "network", "browser", "system", "device"]` |
| | `save_table(table, name)`, `save_chart(figure, name)` | Save to `outputs/<name>.csv` or `.png`, and show it |
| | `logins` | One row per login, sorted by user and time. Columns: `time`, `user`, the five values, `attack_ip`, `takeover`, `group` (`regular`, `short`, `takeover`), `normal`, `period` (`train`, `gap`, `test`), `part` (`fit`, `tune`, `alarm` for random users, else empty) |
| | `attack_pool` | Failed logins from attack IPs: `time`, the five values, `period` |
| `02_clues.py` | `count_before(events, past, column=None, days=None)` | For each event, how many earlier logins the user had, with the same value in `column` if given, within the last `days` if given |
| | `share_for_everyone(events, column)` | P for each event |
| | `build_clues(events, m=None)` | Table with the same index as `events`: all shared and personal clues, and `past_logins` (N, not a model input) |
| | `SHARED_CLUES`, `PERSONAL_CLUES` | Lists of column names |
| `03_groups.py` | `group_of(events)` | Group number, or -1 with no past |
| | `all_clues(events, m=None)` | `build_clues` plus `group_ratio` |
| | `GROUP_CLUES` | `["group_ratio"]` |
| `04_autoencoder.py` | `VERSIONS` | `{"A": [...], "B": [...], "C": [...]}`, lists of clue names |
| | `train_version(version, clues_fit, clues_tune, seed, settings=None)` | Returns a model with `.score(clues)`, an array, high = surprising, and `.mistakes(clues)`, a table with the mistake per clue |
| | `alarm_lines(scores, past_logins)`, `raises_alarm(scores, past_logins, lines)` | The two lines, and True or False per login |
| `05_attackers.py` | `make_attacks(kind, period, seed, among=None)` | `kind` is `naive`, `vpn` or `targeted`. Rows with `time`, `user`, the five values and `attacker`, ready for `all_clues` |
| `06_baselines.py` | `freeman_score(events)` | Array, high = surprising |
| | `train_logistic(clues_normal, clues_attack, settings=None)` | Returns a model with `.score(clues)` |
| `07_results.py` | `catch_rate(normal_scores, attack_scores, false_alarms=0.05)` | Share caught |

`events` is any table with `time`, `user` and the five values. **The test months stay closed:** unless `OPEN_TEST` is True, no section
scores a login or attack with `period == "test"`. Building clues for tests on training logins is fine.

## Added after the test months were opened (29 December 2026)
Section 11 looks inside the finished models to explain the result. It changes no setting, model or verdict. The success rule and
all earlier decisions stay as they were.
