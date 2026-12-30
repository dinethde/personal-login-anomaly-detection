# Freeman et al. (2016): Who Are You? Scoring logins at LinkedIn

**Full reference:** Freeman, D.M., Jain, S., Dürmuth, M., Biggio, B. and Giacinto, G. (2016) 'Who Are You? A Statistical Approach to Measuring User Authenticity', *Network and Distributed System Security Symposium (NDSS '16)*. doi: 10.14722/ndss.2016.23240. Open copy: https://www.ndss-symposium.org/wp-content/uploads/2017/09/who-are-you-statistical-approach-measuring-user-authenticity.pdf
**Opened:** 30 December 2026, the PDF on the NDSS site (15 pages)
**Read:** PDF pages 1-13 and the first half of 14, as text. Not read: the rest of the future work and the reference list (pp. 14-15). Curves in the figures were not measured.
**Used by card:** R1, R5, R4, R6, R2, R3

## In short
A password alone does not prove who is logging in. The authors score how unusual a login is by comparing "how common is this value for everybody" with "how common is it for this person". The hard part is a value the person never used: they fill that gap step by step from the larger group (address, then network, then country, then the world). On real LinkedIn logins this caught 75% of thefts at 10% false alarms without any theft marks, and 89% when a small logistic regression, trained on marked thefts, weighted the parts.

## What they did
- **Data:** LinkedIn, real. History: all successful logins of July to December 2014. Test: about 300,000 honest logins of January to June 2015 (pp. 8, 9).
- **Thefts:** real. One botnet attack of January 2015, plus accounts that LinkedIn's security team confirmed as compromised (p. 9). How many is not said in the source. Four more attack types were simulated (p. 11).
- **Method:**
  1. For each clue, divide how common the value is for everybody by how common it is for this person; multiply the results. Two more terms can be added: how risky the value is (from a "reputation" list) and how likely this person is to be attacked (p. 3).
  2. **Smoothing:** set aside a little probability for values never seen, so nothing gets exactly zero (p. 4).
  3. **Levels:** a new address from a network the person knows is less odd than one from a new network, and that is less odd than one from a new country. Two ways to join the levels: *backoff* (use the finest level that has data) or *interpolation* (a weighted sum of all levels, with weights learned on held-out logins) (pp. 4, 5).
  4. **Weights:** a logistic regression on the logarithms of the parts, trained on marked thefts (pp. 5, 6).
- **Test:** 40% of the training set was kept to learn the level weights; the regression trained on 60% of the rest and was tested on 40% of it (pp. 9, 10). So train and test come from the same six months. Compared: one clue, two clues, two clues with learned weights, and three kinds of smoothing.

## What the source says

"Caught" means the share of attack logins above the limit, when the limit stops 10% of honest logins.

| Finding | Number | Page |
|---|---|---|
| Address alone / browser string alone | 44% / 47% caught | 11 (Table II) |
| Both, multiplied with **equal** weights, no theft marks used | 75% caught; AUC 0.913 | 11 (Tables I, II) |
| Both, with weights **learned** by logistic regression | 89% caught; AUC 0.955 | 11 |
| The learned version, split by attack | 95% of the botnet, 77% of the confirmed compromised accounts | 11 |
| Bad joining can be worse than one clue | With the poorest smoothing, both clues together caught 14% to 15%; one clue alone 19% to 32% | 11 (Table II) |
| How much is set aside for unseen values matters most | "One unseen value per group" gave AUC 0.70; "as many unseen as seen" gave 0.912. The first did not punish a new country enough: only 2 times less likely than a common address | 9, 11 |
| Backoff or interpolation | "essentially equivalent" | 11 |
| Finer levels | Address, organisation, network, country, world was slightly better than address, network, world | 10, 11 |
| Simple rule "new country for this person" | Honest logins from a known country: 96.3%. Confirmed compromised accounts: 93.3%. Botnet: 1.0%, so the rule alone stops 99% of this botnet. The authors link the gap between 93.3% and 1.0% to LinkedIn's own defence, which already used the country | 9 |
| **Little history:** fewer than 8 earlier logins (73% of the data) against 8 or more (27%) | Compromised accounts: 75% against 77% caught. Botnet: 97% against 94% | 12 |
| **No history** | Left out: "our model is not designed to protect accounts that have no login history" | 9 |
| Without the reputation list | Compromised accounts: from 77% to 60% caught. Simulated copycat: from 74% to 19%. The real botnet: from 95% *up* to 99% | 12 |
| Simulated copycat (same browser string, same country) | 74% caught: the hardest of the four | 11, 12 |
| Acceptable false alarms | "entirely a business decision"; they chose 10% as "arbitrary yet reasonable" | 9 |

## How far can we trust it?
**The authors say:**
- LinkedIn's own defence had already blocked some attacks, so the marked thefts may not be representative (p. 9).
- Address and browser are treated as independent, although they are related (p. 8).
- The simulated simple attackers were easier than the real attacks (p. 12).

**We see:**
- 10% false alarms is ten times our limit. No table gives the marked thefts at 1%.
- The split by history gives both results at 10% false alarms. It does not say clearly whether that is 10% inside each group.
- Training and test logins come from the same months, so part of the regression's gain may not last over time.
- The number of thefts used for training is missing, so we cannot say "it works with 100".
- LinkedIn's data and its reputation list are not public.

## What we learn for version 3
- **Use (specialist 3):** compare person with everybody, by level: address, network, country. When a level has no data for this person, use the next larger one. This is a ready answer to "how to blend everyone with the person" (decision 7).
- **Use (decision 6):** a logistic regression with very few inputs is the published way to weight login clues, and it beat equal weights here.
- **Use (specialist 2):** network risk was important against careful thieves (74% falls to 19% without it).
- **Avoid:** setting aside too little for unseen values. And adding a weak part with equal weight: it can make the whole worse.
- **Against our plan:** one score of a few multiplied parts reached this without three specialists. And the authors did not try to score a first login at all, while 8 of our 34 later victims had none.
- **Still open:** results at 1% false alarms, first logins, and how many marked thefts the regression needs.

## Added for cards R4 and R6 (careful thief, simulated thieves)
Pages 11 and 12 were read again for this part (NDSS PDF, 30 December 2026). All shares are at 10% false alarms, unless another number is given.

| Finding | Number | Page |
|---|---|---|
| *Password-only* attacker: hosting company addresses, a program as browser text | 99% caught at only 1% false alarms | 11 |
| *Botnet* attacker: risky addresses, random browser texts. The browser clue alone was useless | 99%; browser alone under 0.2% | 11 |
| *Researching* attacker: addresses from the victim's country, one common browser text | 99% | 11 |
| *Phishing* attacker: the victim's exact browser text, an address from the same country | 74%, the hardest | 11, 12 |
| All simulated addresses were drawn from risky addresses, by LinkedIn's risk score | not a number | 11 |
| Real attacks were "more sophisticated" than the simple simulated ones | 95% (real botnet) and 77% (compromised accounts) | 12 |
| Without the network risk list, the phishing attacker is hardly caught any more | from 74% to 19% | 12 |
| People with more history were better protected against the phishing attacker | no number | 12 |
| Time between logins, a rough look only: "low accuracy", honest and attack logins look very similar | no number | 13 |

- **Use (R6):** their four attackers are a ladder from easy to hard. Our far-away, same-country and copycat thieves are the same ladder, so they have a published example.
- **Use (R4):** for a copycat the risk of the network did most of the work. Personal clues alone caught 19%, at ten times our false alarms.
- **Avoid (R6):** drawing every simulated address from risky networks. Then the network clue wins because of how the thief was made. This is why our home-network thief matters.
- **Against our plan (R4):** a specialist that looks only at personal habits may be weak against copycats at 1%.

