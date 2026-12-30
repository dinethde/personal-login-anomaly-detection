# Wiefling et al. (2022): Pump Up Password Security! (the paper behind our dataset)

**Full reference:** Wiefling, S., Jørgensen, P.R., Thunem, S. and Lo Iacono, L. (2022) 'Pump Up Password Security! Evaluating and Enhancing Risk-Based Authentication on a Real-World Large-Scale Online Service', *ACM Transactions on Privacy and Security*, 26(1), Article 6. doi: 10.1145/3546069. Open copy: https://arxiv.org/abs/2206.15139
**Opened:** 30 December 2026, the arXiv PDF (version 2, 35 pages). Also the dataset's own `README.md`, stored beside the raw file.
**Read:** PDF pages 1-28 (all of the text) and 32-35 (appendices), as text. Not read: the reference list (pp. 28-31). Curves in the figures were not measured; only numbers printed in the text and tables are used.
**Used by card:** R1, R5, R2, R4, R6, R3, R7

## In short
The authors studied "risk-based authentication" (RBA): ask for a second proof only when a login looks unusual. They used 12.5 million successful logins of a Norwegian telecom's sign-in service and the scoring formula of [Freeman et al. (2016)](freeman-2016.md). The score rarely disturbs people once they have a few earlier logins. People with few logins, or who log in seldom, are asked much more often. A limit that changes with the number of earlier logins worked better than one fixed limit. They then published a made-up copy of the data: this is the file we use.

## What they did
- **Data:** 3.3 million users, 31.3 million login attempts, February 2020 to February 2021, from the sign-in service of Telenor: 12.5 million successful, 18.8 million failed (pp. 6, 7). Real logins. People logged in 1 to 5,972 times: mean 3.8, median 2 (p. 7). The public file is synthesized from them (p. 32).
- **Thefts:** 87 successful logins, marked as account takeover by the company's security team (p. 7). The other three attackers were simulated, mostly from failed logins on known attack addresses (p. 9).
- **Method:** Freeman's score. For each clue (address, network, country, browser, system, device): how common is this value among everybody, divided by how common it is for this person. The clue scores are multiplied, and then adjusted for how often the person logs in (p. 6). Weights: address 0.6, network 0.3, country 0.1; full browser string 0.53, browser 0.27, system 0.19, device type 0.01 (p. 8).
- **Attackers, all with the right password** (p. 9): *naive* (an address from anywhere in the world), *VPN* (an address in the victim's country), *targeted* (popular addresses and browsers of the victim's country), *very targeted* (the 87 real thefts, replayed).
- **Test:** logins were replayed in time order. The limit was first set so that a chosen share of an attacker type is caught (TPR, "true positive rate"); then they counted how often honest people were asked for a second proof (p. 10). For three attackers they used 10% of users, chosen to include those with the most failed logins (p. 10). Compared with a "simple" rule that only looks for exact matches with the past (p. 35).

## What the source says

| Finding | Number | Page |
|---|---|---|
| How little history people have | An average user has four data points per clue. The authors call this too little for most outlier models: "almost every login risk is high unless all feature values are the same" | 5 |
| At four earlier logins, catching 99.5% of *naive* attackers | The average honest user is asked at every second login; at every fourth login for 95% to 99% caught; not at all below 95% | 10 |
| At four earlier logins, catching at least 82.76% of the *real* thefts | Honest users are asked at **every** login | 10 |
| At 12 earlier logins, catching 78.16% of the real thefts | A median of 6 logins until the next question (about one login in six; our reading). For 82.76%: 1.71 logins. For 89.66%: every login | 11 (Table 1) |
| Earlier logins needed until the median person is asked less than every second time | 0 or 1 for most limits below 99% caught. 4 to 8 for stricter ones. **18** for catching 82.76% of the real thefts | 13 |
| Their advice on history | "storing eight entries is sufficient" when 99.5% of targeted attackers must be caught | 13 |
| People who log in seldom | Asked significantly more often than daily users. To give monthly users the same comfort, the share caught must drop from 99.5% to 97% (targeted attackers) | 12, 14 |
| **Risk scores fall as history grows,** for honest people and attackers | So "the access threshold can be set higher at the beginning" and follow the fall: a *dynamic* limit that depends on the number of earlier logins | 17 |
| How they set that limit | Regression on the scores of 100,000 honest logins in a row, after removing the highest 5% of scores. Input: only the history length | 17, 18 |
| How well it worked | The median person was never asked more than every second time, while more than 99.5% of the targeted, VPN and naive attackers were caught (trained on the first 100,000 logins; the simple straight line reached 99.27% to 99.61%) | 19 |
| The same limit on the 87 real thefts | 82.76% to 83.91% caught. Over 24 training slices: median 77% to 79%, range 65.5% to 87.4% | 19, 35 |
| Honest people's extra questions with that limit | The simple straight line asked significantly less than the curved ones, at a similar share caught. The authors recommend it | 19 |
| Attack data as an extra clue: failed logins against this user | Helped against the real thefts below 94% caught, hurt against all others | 14, 15 |
| Attack data as an extra clue: values seen in failed logins | Hurt against every attacker. "we do not recommend" it | 15 |
| Where attacks come from | 97% of the identified incidents (2.2 million) came from another country than the victim; 3% (58,000) from the same | 14 |
| Outlier models they tried and rejected | Isolation forest, one-class SVM and others: values are categories without an order, history is short, new honest values look odd, and they are slow | 5 |
| Simple exact-match rule | A tiny change of the limit dropped the share of targeted attackers caught from 95.5% to 53.0% | 35 |
| Keeping less history of everybody | 3 months is enough against naive attackers; 6 to 12 months against targeted ones | 17 |

**About the public file**
- Every original value was replaced. Counts and relations between values were kept, the order in time got random noise, and countries, networks and addresses were assigned at random (p. 32; dataset README, "Data Creation").
- The README warns that the values are "totally artificial" and should not be used in productive systems. City and region do not show the real relations. Some networks (numbers of 500,000 or more) and addresses (10.x.x.x) do not exist.
- The authors say the file reproduces their results for the address and browser clues (README, "Study Reproduction").

## How far can we trust it?
**The authors say:**
- One country and one kind of service; other cultures may log in differently (p. 26).
- The real-theft results are "very sparse" and coarse (p. 14).
- The learned limit varied with the training slice, so it is only a starting point (p. 19).

**We see:**
- Results are medians per person ("asked at every fourth login"), not a false alarm rate over all logins. They cannot be compared directly with our 1%.
- The 82.76% and the 1% never meet: at the average history, that catch rate means asking always.
- The paper counts 87 real thefts; our public file has 141 marked. The parts read do not explain the difference.
- Whether a very first login (history 0) is scored or let through is not said clearly.

## What we learn for version 3
- **Use:** a limit that depends on the number of earlier logins, set on earlier honest logins only (decision 7). A straight line or a few steps is enough. Keep the total at 1% by choosing the steps together.
- **Use:** always show results by history length. People who log in seldom are a second group to watch.
- **Use:** the short history is normal here (median 2 logins), so new users are not an edge case.
- **Avoid:** plain outlier models per person, and "how often was this value in *failed* logins" as a clue (specialist 2 must count confirmed thefts, not failed logins).
- **Against our plan:** the authors advise using attack data "with caution or not at all" (p. 28). Specialist 2 is built on attack data. The difference: they used failed logins, we use confirmed thefts; their paper does not test that. Also, a higher limit for new users lets more thieves in exactly where 29 of our 34 later victims were.
- **Still open:** what happens at a total of 1% of honest logins; how confirmed thefts on a network would work as a clue; what to do at the very first login. It joins no separate detectors (card R1): it only multiplies clue scores.

## Added for card R2 (far-away thief)
Pages 5, 14 and 26 were read again for this part.

| Finding | Number | Page |
|---|---|---|
| Isolation forest, one-class SVM and similar methods were tried on a part of the **original** of our data. Trained on everybody, without the person's own history, they "would not detect any outliers in most cases" | no table | 5 |
| Why: a login is made of categories without an order. An unknown value lands close to the known ones after the usual conversion to numbers | not a number | 5 |
| Time for one login: isolation forest 2.5 seconds, one-class SVM 270 ms, Freeman's score 0.003 ms | as given | 5 |
| Travel: very fast answer times came from Spain "only in popular travel destinations for people of the online service's home country" | not a number | 26 |

- **Use:** never give a method the raw country or network. Give it "how rare is this for everybody" as a number, as our pattern search did. The authors' failure was with raw categories, so it does not decide our competition.
- **Use:** nearly all attacks on known addresses were from another country (97%, p.14), but these are attempts on attack addresses, not confirmed thefts.
- **Against our plan:** the only published trial of such methods on this service ended with "not suitable", and k-means and autoencoders are not among the methods named.
- **Still open:** how often honest people logged in from abroad. Not said in the source.

## Added for cards R4 and R6 (careful thief, simulated thieves)
Pages 9 and 23 to 25 were read again for this part (arXiv PDF, 30 December 2026).

| Finding | Number | Page |
|---|---|---|
| How they made a *naive* attacker: addresses from failed logins that match a list of known attacks. Most attacks came from one network in one far country, so "detecting those would be trivial". They therefore took only the most frequent address of each network | 180 countries | 9 |
| *VPN* attacker: a known attack address in the main country, with the most popular browser strings of honest logins | not a number | 9 |
| *Targeted* attacker: a known attack address in the main country, with the browser strings most used in failed logins. So he copies what is popular, **not what this victim uses** | not a number | 9 |
| *Very targeted* attacker: may have the victim's device or network, for example through malware. Played by the 87 real thefts | 87 | 9 |
| Round-trip time (how long an answer takes; hard to fake) was only measured for part of the logins, on mobile devices | 17.6% of attempts | 23 |
| Tested against the 87 real thefts? | no, too few of them had this value | 24 |
| It separates simulated attackers a little worse than the address does | 68.5 against 70.3 for the targeted attacker (attacker score divided by honest score) | 25 |

- **Use (R6):** this paper is the published example for our *far-away* and *same country* thief. Our copycat is stricter than their targeted attacker, because he copies this victim's browser and device.
- **Use (R6):** spread the far-away thief over networks, as they did, or one network decides everything.
- **Avoid (R4):** round-trip time as a clue in version 3. In the original it could show a hidden proxy. In our file it is empty for nearly every login.
- **Against our plan (R6):** both home-country attackers use *known attack addresses*. A home-line thief does not, so this paper gives no numbers for him.
