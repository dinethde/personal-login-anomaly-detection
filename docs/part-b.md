# Part B: Compare and evaluate AI techniques

## Goal

The goal is to spot account takeover by asking: is this login strange **for this person**? A technique for this job must:

- work with very few real thefts to learn from
- rank logins from normal to odd, so that an alarm line can be set
- explain an alarm
- be cheap, because it runs at every login.

I compare the three techniques named in Part A: logistic regression, a decision tree and an autoencoder. They come from three module topics: regression, decision trees and neural networks. A "clue" is one input number, such as how unusual the network is for this person. Part C explains the clues.

## 1. Logistic regression

**How it works.** Logistic regression is supervised: it learns from logins already labelled as honest or theft. It gives each clue a weight and adds up the results. Training looks for the weights with the lowest log loss, a measure that punishes confident wrong answers most, plus a penalty on large weights. Despite its name, it is "a linear model for classification rather than regression" (scikit-learn developers, no date b, 'Logistic regression').

**Used elsewhere.** LinkedIn's login data gives the closest example. With learnt weights, Freeman et al. (2016, pp. 11-12) caught 95% of a real botnet attack (many hijacked computers acting together) and 77% of confirmed stolen accounts, at 10% false alarms. Zhang et al. (2012, p. 6) used it to find stolen university accounts. It can also fail: with only 27 frauds in 19,964 simulated transactions, it reached 99.82% accuracy but caught no test fraud (Manorom et al., 2024, pp. 3-4).

**Input and output.** The input is the 16 clues of one login, plus a label during training. My labels are honest logins and simulated thieves. The output is a score, which can be turned into a probability. I use it only to rank logins.

**Strengths and advantages.** It trains in a fraction of a second. The score is a sum, so I can list how many points each clue added. The score is also smooth, so few logins tie at the alarm line.

**Weaknesses and disadvantages.** It needs examples of theft. LinkedIn's came from a team that checked reports by hand (Freeman et al., 2016, p. 8), but I had to simulate mine. It can "sharply underestimate the probability of rare events" (King and Zeng, 2001, p. 137), so its probability should not be read as the real chance of theft. It only adds clues up, so it cannot learn by itself that two clues matter only together. Related clues also share their weight, so a single weight can mislead.

**How it did here.** It caught more simulated copycats than the network score in all five repeats of the exam, but it caught the fewest of the 34 marked thefts in the practice months. Part D gives the details.

## 2. Decision tree

**How it works.** A decision tree is also supervised. It asks yes/no questions, one after another, until a login reaches an end point, called a leaf. I use scikit-learn's tree, "an optimized version of the CART algorithm" (scikit-learn developers, no date a). At each step it picks the question that best separates honest logins from thieves. The Gini measure, which shows how mixed a group is, decides what "best" means.

**Used elsewhere.** The single tree of Manorom et al. (2024, pp. 3-4) caught none of the eight test frauds, although its accuracy was 99.86%. Groups of trees have better evidence. Boosted trees beat rules and label-free methods at finding simulated attackers in staff login records (Abd et al., 2026, pp. 21-22). That supports my one small tree only indirectly.

**Input and output.** The input is the same 16 clues and labels as for logistic regression. The output is the share of simulated thieves among the training logins in the leaf that the login reaches.

**Strengths and advantages.** It can learn that clues matter together, such as "new network *and* a rare one". A small tree can be drawn, and an alarm is explained by the questions on its path. The clues do not need to be put on one scale.

**Weaknesses and disadvantages.** It also needs theft examples. Without limits, it can grow "over-complex trees that do not generalize the data well", and a small change in the data "might result in a completely different tree being generated" (scikit-learn developers, no date a). Each step picks only the best next question, not the best whole tree. Its scores come in steps: my tree has 30 leaves, so it can give at most 30 different scores. Many logins then tie at the alarm line. It can also learn exact cut-offs that fit only the thieves it was shown.

**How it did here.** It caught more simulated copycats than logistic regression in all five repeats of the exam, but fewer home-network copycats, a kind it had never trained on (Part D).

## 3. Autoencoder

**How it works.** An autoencoder is a neural network trained to copy its input to its output (Goodfellow et al., 2016, p. 499). A narrow middle layer forces it to keep only the most important features (p. 500). If it learns mainly from normal records, it should copy odd ones badly. The size of the copying mistake is the score.

**Used elsewhere.** Fuentes et al. (2025, pp. 7-8, 11) used autoencoders on staff activity logs from a financial institution. They caught "close to 100%" of the real attacks, but these were too few to tell much, the authors say. On public card data, Nguyen and An (2026, p. 10) report that one caught 0.76 of the frauds when 1% of transactions could be checked, but only 0.074 of the flagged transactions were fraud. Their test had just 22 frauds (p. 9).

**Input and output.** The input would be the clues of one honest login, without a label. The output is a rebuilt copy of those clues. The average mistake gives one score for the login, and the mistake on each clue shows which one looked odd.

**Strengths and advantages.** Training needs no theft examples. This is its main advantage here, because real marked thefts are so few. The mistake on each clue helps to explain an alarm, although this may not be enough in harder cases (Fuentes et al., 2025, p. 14).

**Weaknesses and disadvantages.** It can copy odd records very well too, so a small mistake does not prove that a login is safe (Bouman and Heskes, 2025, p. 1). Their tests used made-up data and digit images, not logins. Honest but rare behaviour can cause false alarms (Le Borgne et al., 2022, 'Autoencoders'). It has more to set up, and some thefts are still needed to test it.

**How it did here.** I did not build it in this version. It was left out to keep time for the other two. Version 1 of this project did build one, tested on September to November at 5% false alarms. Its best form caught 41% of version 1's copycats (simulated), against 68% for that version's network score. Another form caught more of the 34 marked thefts: 16 to 25, against 8 for the network score. That score was an older form (surprise minus rare). The new form in this version catches 30 of the 34 at 5%.

## Comparison

*Table B1. The three techniques compared.*

| | Logistic regression | Decision tree | Autoencoder |
|---|---|---|---|
| **Input** | 16 clues of one login, plus a label in training | The same | Clues of one login, no label |
| **Data availability** | Weak: needs thefts, so I simulated them | Weak: the same | Good: honest logins are plentiful |
| **Time to set up** (my judgement) | Low once the clues exist, but the thieves must be made | Low, with the same extra work | Medium: layers, sizes and training length |
| **Time to train** | 0.06 s | 0.16 s | 9 to 16 s (version 1) |
| **Time to score 10,000 logins** | 0.0006 s | 0.0004 s | About 0.001 s (version 1, scaled from 55,081 logins) |
| **Output** | A smooth score | A score in steps, one for each leaf | A copying mistake, in total and for each clue |
| **Main strength** | Combines clues in a way that can be read | Finds clues that matter together | Learns without thefts |
| **Main weakness** | Only adds clues up | Can fit too closely to the thieves it was shown | Can copy odd logins well |
| **Can it explain an alarm?** | Yes: points for each clue | Yes: the questions on the path | Partly: the clues it copied worst |

The times of the first two are the middle of three runs without a graphics card. They leave out making the clues, which took 0.47 s for the training logins and 0.35 s for 10,000 logins. They come from the run in which the exam was opened. Section 12 measures them again each time, so its numbers differ a little. So the speed of the first two models is not a reason to choose between them: both are fast enough. The autoencoder's times come from version 1, with other clues and training logins, so only their rough size can be compared.

## Choice for Part C

**I chose logistic regression as my main technique**, with the decision tree as a second trained method. The choice was fixed before the exam, for three reasons:

1. **Evidence.** Of the three, it has the best evidence on real stolen logins (Part A).
2. **Explanation.** Every clue adds or removes a visible number of points, also when several clues are a little odd.
3. **A smooth score.** An alarm line at 1% can be set without many ties.

The autoencoder's advantage, learning without thefts, is real. But its evidence on logins is weaker, although one form did well on the marked thefts in version 1. And I needed simulated thieves for the test in any case.

**Was it the right choice?** The evidence is mixed:

- **Against it: ordinary copycats.** The tree caught 57.4% of simulated copycats in the exam, and logistic regression 54.7%. This was not a surprise. The tree was already ahead on the people kept aside, but I kept my choice for the reasons above.
- **For it: a thief it had not seen.** On the simulated home-network copycat, which was held back from training, logistic regression caught 68.5% and the tree 43.7%. The 68.5% cannot be set beside the 54.7% above, because this thief always uses a network that is new for the victim (Part D). My reading is that the tree partly learned which networks my simulated thieves use. A real thief need not use those.
- **Against it: marked thefts.** Of the 34 marked thefts in the practice months, logistic regression caught 20 and the tree 26 to 28. These are few, and version 1 had already seen these months, but they are the only thefts I tested that I did not simulate.

All these figures use the line that gives 1% false alarms for the main people. The tree's lead on ordinary copycats exists only near that line: at 5%, logistic regression caught 72.3% and the tree 65.2%. So I do not claim that logistic regression is the best detector of the three. I chose it because it is easy to explain and held up better against a new kind of simulated thief. A service with many real theft examples should test both again.

The points checklist and the network score in Part C are simple baselines. They show whether learning is worth the effort, and are not among the three techniques compared here.
