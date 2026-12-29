# %% [markdown]
# # 6. The rival that learns: one decision tree
# A decision tree asks yes/no questions one after another. It can find clues that matter **only together**, such as "new network *and*
# a rare one", which logistic regression can only add up. I use one CART tree with the Gini measure: at each step it picks the question that
# separates honest logins from thieves best.
#
# It gets the same clues and the same training logins as logistic regression. The only setting tried is the depth, at most 5, so
# that a person can still read the tree. Every leaf must hold at least 50 training logins.

# %%
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree


def train_tree(clues, is_thief, names, depth):
    tree = DecisionTreeClassifier(
        criterion="gini", max_depth=depth, min_samples_leaf=50, class_weight="balanced", random_state=SEED
    )
    return tree.fit(clues[names], is_thief)


def tree_score(tree, clues):
    """The share of thieves among the training logins in the leaf where a login ends."""
    return tree.predict_proba(clues[list(tree.feature_names_in_)])[:, 1]


depths = {}
for depth in (2, 3, 4, 5):
    tree = train_tree(train_clues, train_is_thief, MODEL_CLUES, depth)
    depths[depth] = {"leaves": tree.get_n_leaves(), **catches_on_aside(lambda clues: tree_score(tree, clues))}
depths = pd.DataFrame(depths).T.astype({"leaves": int}).rename_axis("depth")
save(depths.round(3), "06_depths")
DEPTH = int(depths["copycat (simulated)"].idxmax())
print(f"chosen: depth {DEPTH}")

# %% [markdown]
# *Caught at 1% false alarms, learning months, people kept aside. The depth with the most simulated copycats is chosen.*

# %%
tree = train_tree(train_clues, train_is_thief, MODEL_CLUES, DEPTH)
figure, axis = plt.subplots(figsize=(17, 8))
plot_tree(
    tree,
    max_depth=2,
    feature_names=MODEL_CLUES,
    class_names=["honest", "thief"],
    filled=True,
    impurity=False,
    proportion=True,
    precision=2,
    fontsize=11,
    ax=axis,
)
axis.set_title("The first three levels of the tree. Go left if the answer is yes. Orange: honest, blue: thief")
save(figure, "06_tree")

# %% [markdown]
# *"samples" is the share of training logins that get there, and "value" is the share of honest logins and of simulated thieves among
# them. The whole tree as text. "class: True" means mostly simulated thieves. Two leaves can have the same class but different shares, and
# the share is the score. The shares are not printed here. Section 7 follows one login to its share:*

# %%
print(export_text(tree, feature_names=MODEL_CLUES, decimals=2))

# %% [markdown]
# ## Did it learn "strange for this person", or our list of attacks?
# The home-network copycat was never used for training or for a choice. If a method only learned which networks our simulated thieves use,
# it will catch far fewer of these.

# %%
def methods_with(regression, tree):
    """The four methods. Each turns a table of clues into scores, where high means suspicious."""
    return {
        "checklist": lambda clues: simple_scores(clues)["checklist"],
        RIVAL: lambda clues: simple_scores(clues)[RIVAL],
        "logistic regression": lambda clues: regression.decision_function(clues[MODEL_CLUES]),
        "decision tree": lambda clues: tree_score(tree, clues),
    }


METHODS = methods_with(regression, tree)
aside_clues["home-network copycat"] = build_clues(
    make_thieves("home-network copycat", aside_logins, 5_000, SEED), history, everyone
)
comparison = pd.DataFrame(
    {name: catches_on_aside(score) for name, score in METHODS.items()}
).T.rename_axis("caught at 1% false alarms")
save(comparison.round(3), "06_methods_aside")
del aside_clues["home-network copycat"]



def draw_catches(table, title):
    """Bars for each simulated thief and method. `table` has methods as rows and thieves as columns."""
    figure, axis = plt.subplots(figsize=(9, 4))
    table.rename(columns=lambda name: name.replace(" (", "\n(")).T.plot.bar(ax=axis, rot=0, width=0.8)
    axis.set(ylabel="share of simulated thieves caught", ylim=(0, 1), title=title)
    axis.legend(fontsize=8, ncols=4, loc="upper center", bbox_to_anchor=(0.5, -0.17))
    return figure


save(
    draw_catches(comparison, "Caught at 1% false alarms (learning months, people kept aside)"),
    "06_methods_aside",
)

# %% [markdown]
# *Learning months, people kept aside. The tree catches the most ordinary copycats, but it falls the most when the copycat hides behind a home
# network: perhaps because part of what it learned is "which networks our simulated thieves use". This table alone does not prove it: the network
# score, which learns nothing, falls almost as much. The exam gives better evidence (section 9). Logistic regression
# falls much less.*
