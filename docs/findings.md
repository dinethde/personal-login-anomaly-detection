# Which clues, together, separate thefts from honest logins?

**Answer: a country and a network that are both rare on this website.** With 1,000 groups of logins, 18 groups hold 68 of the 87 marked thefts of February to August and 0.95% of the honest logins. From September to November the same groups hold 21 of 34 thefts and 0.87% of the honest logins.

**But it finds thieves who come from far away, not careful ones.** Of 5,000 simulated copycats, who use an address in Norway and the victim's own browser, these groups catch 0.5%, or 0.6% if they also hide in a normal home network (`06_copycats_simulated.csv`).

All numbers come from `outputs/`; the file is named in brackets. The studies are in [R4](research/R4.md).

## What held and what faded
A pattern counts if its groups hold at least 1 in 4 thefts and at most 1% of the honest logins, in both periods (`05_patterns.csv`, `07_later.csv`).

| Pattern | February to August | September to November | Result |
| --- | --- | --- | --- |
| 1,000 login groups: rare country, rare network | 68 of 87 thefts, 0.95% honest | 21 of 34, 0.87% | **Held** |
| 100 network groups: networks that few honest logins use | 44 of 87, 0.85% | 19 of 34, 0.84% | **Held** |
| 10 network groups | 33 of 87, 0.93% | 16 of 34, 0.32% | **Held** |
| 30 network groups | 39 of 87, 0.82% | 22 of 34, 1.19% | Failed: too many honest logins |
| 100 login groups with region and city | 23 of 87, 0.67% | 5 of 34, 0.71% | Failed |
| Groups of people | at most 6 of 87 | at most 1 of 34 | Never passed |
| 1% oddest logins (Isolation Forest, three seeds) | 15 to 20 of 87 | 9 to 16 of 34, 1.6% to 1.9% | Never passed |
| For comparison: the known browser string alone | 61 of 87, 0.006% | 13 of 34, 0.001% | Known before; it faded |

**Without the known browser string** the 1,000 login groups still catch 12 of 26 thefts, and later 10 of 21.

## Two surprises
- **Knowing the person did not help here.** 59 of the 87 thefts could not be placed in a group of people: the victim had no login in the 90 days before, or the theft was in February (`05_counts.csv`).
- **Odd is not the same as stolen.** The ten oddest logins all came from one program that calls itself a bot (its name is written in card 6).

## What other studies say
- **Agree:** on this website 97% of the identified attacks came from another country than the victim's (Wiefling et al., 2022).
- **Disagree:** at LinkedIn 93.3% of the stolen accounts were opened from a country the member had used before (Freeman et al., 2016). Others describe thieves who copy the victim's place and browser.

## Limits
- **One country explains much of it.** 44 of the 87 thefts, and later 20 of 34, come from one country code. For thefts from elsewhere the 1,000 login groups catch 28 of 43, and later 6 of 14 (`08_one_country.csv`). The network groups catch only 4 and 2 of those 14.
- **The security team made the marks.** Thefts that nobody noticed are not in the answer key. If far-away logins were noticed more easily, our result is too kind.
- **Few thefts.** One theft more or less changes the later share by 3 points.
- **September to November was used before,** in versions 1 and 2. The browser string was found over everybody, also the people kept out here.
- **Many false alarms.** 0.87% of 2.2 million honest logins is about 19,000 logins, for 21 thefts.
- **The login groups are only partly stable:** with other seeds the likeness is 0.54 to 0.57, where 1 is the same (`03_stability.csv`). The pattern was not tried again with those other groups.
- **The commit of the pattern list came after the later months were counted,** by mistake. The list itself was made before and did not change (card 8).

## Suggestions for the next version. The owner decides
1. **Use two numbers side by side: how rare is this country and network for everybody, and how new is it for this person?** This is the idea of Freeman et al. and Wiefling et al.
2. **First try the simple rule "rare country and rare network" alone.** It was not tested here. If it does as well as 1,000 groups, it is much easier to explain.
3. **Always show the copycats and the thefts outside the main country in their own rows.** Otherwise one far-away group of thieves makes a method look better than it is.
4. **Leave out** the groups of people, region and city, and Isolation Forest as a detector.
5. **Test the final choice once on the 1 in 5 people who were kept out.**
