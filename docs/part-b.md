# Part B: Compare and evaluate AI techniques

## Goal and basis for comparison

The goal of this project is to **detect a thief who logs in with a stolen password, while stopping at most 1% of honest logins**. This goal sets the requirements for the technique. It must rank logins from normal to suspicious, work with very few confirmed thefts, and give a result quickly enough to be used at every login. It should also be able to explain an alarm, because a person who is stopped deserves a reason.

From the techniques reviewed in Part A, three were selected: k-means clustering, which needs no known thefts, and logistic regression and gradient boosting, which learn from examples. All three receive the same kind of input. Each login is described by numbers called clues (known as features in machine learning), such as how rare its network is. Two groups of thieves are used to compare them. *Marked thefts* are logins that the company behind the data confirmed as account takeover. *Simulated thieves* were created for this project, because marked thefts are too few to learn from.

The results below come from September to November 2020, called the practice months. Earlier versions of this project had already used these months, so they help to compare the techniques but are not a fresh final test. That test is reported in Part D.

## Development of the approach

These three techniques were not the first to be tried. The design grew out of two earlier versions of this project and a separate study of patterns in the data, and each of them changed what was tested next.

Version 1 began with an autoencoder, a neural network that learns to copy its input. It was trained on normal logins only, so it should copy such logins well. When it copies a login badly, that login is probably unusual. Three forms of it were built, one of which used k-means to group similar people. All three caught fewer simulated thieves than a simple score of how unusual the network is for the person. One form did catch more marked thefts than this score, but its result changed considerably between runs. Logistic regression, included only for comparison, caught more simulated thieves of every type than the autoencoders.

Version 2 therefore made logistic regression the main technique and tested it against a decision tree. A decision tree asks a series of yes-or-no questions, such as whether the network is new for the person. Each answer leads to the next question, until the tree reaches a result, which makes its decisions easy to follow.

The pattern study then grouped logins without using the theft marks, to see where the marked thefts would fall. It also tested Isolation Forest, which splits the data again and again at random. An unusual login is separated from the others after only a few splits, while a normal login needs many. Like k-means, it needs no examples of theft. Table B1 summarises what each stage found.

*Table B1. How the earlier work led to the present design.*

| Stage | Techniques tested | Main finding | Effect on the design |
|---|---|---|---|
| **Version 1** | Autoencoder, with k-means for groups of people | A simple network score caught more simulated thieves than all three autoencoders | Begin with simpler methods |
| **Version 2** | Logistic regression and a decision tree | Of the simulated thieves who copy the victim, regression caught 54.7%, the network score 51.1% and the tree 57.4%. Of a kind left out of training, regression caught 68.5% and the tree 43.7% | Keep logistic regression, and test a stronger model made of trees |
| **Pattern study** | K-means groups and Isolation Forest | Groups with a rare country and a rare network held many marked thefts, also in later months, but only 0.5% of simulated thieves who copy the victim. Isolation Forest did not meet the standard set for a useful pattern | Use rarity for thieves from far away, and another method for careful ones |

*The stages used different thieves, clues and months, so their numbers should not be compared with each other or with the results below. The code and full results are in the project's public repository, in the branches `dev`, `dev-v2` and `feat/find-patterns`.*

Two lessons follow from this work. Simple methods must be included in every comparison, because they can outperform complex ones. In addition, thieves who behave differently may need different detectors. The present version builds on both lessons. It compares k-means, logistic regression and gradient boosting, which is a stronger model made of many trees.

## 1. K-means clustering

With so few marked thefts, it is sensible to begin with a technique that needs none. K-means is a clustering technique taught in Week 7 of the module. It is unsupervised, which means that it learns from data without being told which logins are thefts. The user chooses a number of groups, *k*, and the method places *k* centres among the logins. It assigns each login to the nearest centre, moves each centre to the middle of its group, and repeats this until little changes. A login that remains far from every centre is considered unusual.

This idea has been applied to similar problems. Yen et al. (2013, pp. 6-7) used a method close to k-means to find suspicious computers in a company, and Carcillo et al. (2021, pp. 8, 18) used k-means to group payment cards for fraud detection. In this project, its input is two clues for each login: how rare the country is and how rare the network is among all users. Its output is the distance to the nearest centre, where a larger distance means a more unusual login.

The main advantage of k-means is that ordinary logins, which are plentiful, are all it needs. It is also simple, has one main setting, and can find unusual behaviour that nobody described in advance.

Its main weakness is that unusual does not mean stolen, since an honest traveller is unusual too. A further disadvantage is that distance has no direction. If rare logins form a group of their own, a rare login close to that centre appears normal. The choice of *k* and the random starting points can also change the groups, although five different starts gave the same number of thefts caught here.

The practice months confirmed the problem with distance. When 1% of honest logins were stopped, k-means caught 5 of 38 marked thefts, while a simple rule that adds the same two clues caught 27. In a separate check, a login was made rarer in 99 small steps. The score of the rule never fell, but the k-means score fell in 23 of them. Finding thieves therefore requires a method that knows which direction is suspicious.

## 2. Logistic regression

Logistic regression learns this direction from examples. It belongs to regression, which is also a Week 7 topic, and it is supervised, which means that it learns from logins already labelled as honest or thief. It gives each clue a weight, multiplies the clue by that weight, and adds the results to a starting value. The sum can be converted into a probability between 0 and 1. During training, the model searches for the weights that best separate the two groups, while a penalty keeps the weights small so that no clue is trusted too much.

The technique has already been used on stolen logins. Freeman et al. (2016, p. 11) used it to weight the parts of a login score at LinkedIn. At 10% false alarms, it caught 95% of a real attack by a botnet, which is a group of hijacked computers, and 77% of confirmed stolen accounts. In this project, the input is ten clues about a login, such as how unusual its network is for this person. During training, each login also carries a label, and the thieves are simulated. The output is a single score, where a higher value is more suspicious.

Its main strength is that it can be explained. The score is a sum, so the contribution of each clue to an alarm can be shown. The trained model is also small, at 1.7 kilobytes, and has one main setting.

The main disadvantage is that it needs examples of thieves. It also only adds clues, so it cannot discover by itself that two clues matter more together. Such a pair had to be built by hand, for example "a new address, for someone who rarely changes it". In addition, related clues share their weight, so a single weight should not be interpreted alone.

In the practice months, logistic regression caught 23 of 38 marked thefts and 44.6% of the simulated thieves, averaged over three kinds. It relied partly on having seen each kind before. When thieves from far-away countries were removed from the training data, its detection of them fell from 78.8% to 0.0%. It also gives no alarm at a person's first login, because there are no habits to compare with. These results are useful but limited, and they raise the question of whether a model that can combine clues would do better.

## 3. Gradient boosting

Gradient boosting is such a model. It is supervised, like logistic regression, but it builds many small decision trees instead of one weighted sum. Each tree asks yes-or-no questions about the clues, and each new tree corrects errors made by the trees before it. The answers of all trees are added into one score. The module slides of Week 7 name the technique but do not explain it, so it is included here as an additional technique and a rival to logistic regression.

Its results in related work are mixed. On real account takeovers at an online car marketplace, most of its alarms were correct (a precision of 0.86, later 0.85), but it found only 0.67 and later 0.59 of the thefts (Kawase et al., 2019, p. 7). On real card fraud, one boosting model ranked payments slightly better than logistic regression, and another was about equal (Hashemi et al., 2023, p. 8). To make the comparison fair, this project gives it the same input as logistic regression: the same ten clues, honest logins and simulated thieves. Its output is also a single score.

The main advantage of boosting is that it finds combinations of clues by itself, such as a new address together with a rare network. It does not need the clues to be on a common scale. It can also be told that a value which is stranger for this person must never lower the score.

These strengths have a cost. Boosting also needs examples of thieves, and it has more settings to choose, such as the number and size of the trees. A score produced by 200 trees, as in this project, is hard to explain to a person who was stopped. A flexible model can also learn details of the training data that do not last.

This last weakness appeared in the results. On the learning months, with some people kept aside for testing, boosting caught 57.6% of the simulated thieves on average, far ahead of the 38.2% for logistic regression. In the later practice months the lead disappeared, with 41.9% against 44.6%. It also caught fewer marked thefts, 18 of 38 against 23. A likely reason is that it had learned details of the earlier months and of the few networks used by the simulated thieves.

## Comparison

Table B2 places the three techniques side by side, using the criteria of data, time and output together with the results above.

*Table B2. Comparison of the three techniques.*

| Criterion | K-means | Logistic regression | Gradient boosting |
|---|---|---|---|
| **Input** | 2 clues, no labels | 10 clues, with labels in training | The same 10 clues and labels |
| **Data availability** | Good: ordinary logins are plentiful | Weak: marked thefts are few, so thieves are simulated | Weak: the same |
| **Time to set up** (own judgement) | Low: choose *k* and scale the clues | Medium: simulate thieves, then choose one setting | Medium to high: the same, with more settings |
| **Time to train** | about 0.07 s | about 0.05 s | about 0.65 s |
| **Time to score 10,000 logins** | about 0.001 s | about 0.001 s | about 0.04 s |
| **Output** | Distance to the nearest group | One score, a weighted sum | One score, a sum over many trees |
| **Main strength** | Learns without thefts | Easy to explain | Finds combinations of clues |
| **Main weakness** | Unusual is not the same as stolen | Only adds clues | Can learn details that do not last |
| **Explains an alarm** | Partly: distance and nearest group | Yes: contribution of each clue | Hardly: many trees share the decision |
| **Marked thefts caught at 1%** | 5 of 38 | 23 of 38 | 18 of 38 |

*The times are the median of three runs on one processor core and do not include preparing the clues.*

All three techniques are fast enough to be used at every login, so speed does not decide between them. The differences lie in the data they need, how clearly they explain a decision, and how well they detect thieves.

The last row needs care. Logistic regression and boosting used the same clues, the same training logins and four settings each, so they can be compared directly. K-means used only two clues. For this reason it was later also tested on all ten, as a check after the final tests. It then caught 19 of 38 marked thefts and 22% to 23% of the simulated thieves, which is still behind logistic regression.

## Choice of technique

**Logistic regression is chosen as the main technique for Part C.** Three reasons support this choice. First, it performed better on later months. The rule for this decision was fixed before the comparison: boosting had to catch at least 2 percentage points more simulated thieves, and no fewer marked thefts. It met neither condition. Second, logistic regression can explain each alarm. Third, it is taught in the module and has been used on real stolen logins (Freeman et al., 2016, p. 11).

Boosting was added to the comparison because logistic regression cannot find combinations of clues. Without this test, the cost of that limit would be unknown. Research does not give a clear answer. Grinsztajn et al. (2022, pp. 1, 3) found that tree models outperform neural networks on ordinary tables, but they left out datasets where logistic regression came close and data that changes over time. Hand (2006, pp. 8-9) followed real bank loans and saw the early lead of a tree over a simple model fade, which is similar to the result here.

The choice is not free of doubt, and the evidence against it should be stated. After the final tests, the comparison was repeated twice with other random seeds, which change the simulated thieves. Logistic regression caught 23 of 38 marked thefts each time and boosting 18 to 20, but in one of the three runs boosting caught more simulated thieves, 47.8% against 44.3%. Boosting was also ahead on simulated thieves when only 0.3% of honest logins were stopped, with 32.1% against 29.9%, although it then caught 9 marked thefts against 16. Finally, it coped better with two kinds of thief that were left out of its training. It caught 18.2% of thieves from the victim's own country and 14.9% of those who copy the victim's habits, against 11.5% and 7.6% for logistic regression.

These results show that logistic regression is the better choice for this data, not that it is always the better technique. They also show that no single technique finds every kind of thief. When each method was tested month by month, a simple count of earlier thefts on a network caught 34 of 38 marked thefts, more than the 23 caught by logistic regression. Logistic regression was in turn needed for simulated thieves from far away. Without it, the prototype's detection of them fell from about 71% to about 23%.

The prototype therefore does not rely on logistic regression alone. It joins it with two simple scores: the rule for rare countries and networks, which replaced k-means, and the count of earlier thefts on a network. Each of the three covers a kind of thief that the others can miss. Part C describes how they are built and how they work together.
