# Ensign et al. (2018): looking where you already looked

**Full reference:** Ensign, D., Friedler, S.A., Neville, S., Scheidegger, C. and Venkatasubramanian, S. (2018) 'Runaway Feedback Loops in Predictive Policing', *Conference on Fairness, Accountability, and Transparency, Proceedings of Machine Learning Research*, 81, pp. 1-12. Open copy: https://arxiv.org/abs/1706.09847
**Opened:** 30 December 2026, the arXiv PDF, version 3 (12 pages)
**Read:** pages 1 to 12 as text, without the references. The mathematics was followed only in outline. Curves in the figures were not measured
**Used by card:** R3

## In short
A computer sends police to the area with the most recorded crime. Police find crime only where they are, so that area gets still more records, and still more police. This is a **feedback loop**: the system learns from what it caused itself. The authors show it with mathematics and simulation, even when two areas are almost the same. Crimes reported by residents make it weaker, but do not remove it.

## What they did
- **Data:** a simulation built on historical crime records of Oakland and estimated drug use per area (p.8, 9). The daily events are simulated.
- **Thefts:** none; this is about crime in city areas, not logins.
- **Method:** a simple model with coloured balls in a pot. Finding a crime adds a ball of that area, which makes the area more likely to be visited again (p.3, 4).
- **Test:** 1,000 simulated days, 1,000 runs; also one year of a copy of a real product, PredPol, 300 runs (p.9, 10).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Two areas with true rates 10% and 11%, only self-found crime counted | in the end all visits go to the 11% area | p.6 |
| Correct share of police for the busiest area against the second | 56.7%; without a repair the model moves to 100% | p.9, Fig. 1 |
| Making old records fade (each record disappears with a chance of 1% per round) | does **not** stop the loop; similar results with and without | p.8, 9 |
| Adding crimes reported by residents, with equal weight | smaller error, still not the right share | p.9, 10 |
| Repair | the more likely an area was to be checked, the less its self-found crimes count | p.7, 8, 10 |

## How far can we trust it?
- **Limits the authors name:** it assumes reports follow true crime, which is doubtful in real life; then the repair may not work (p.11, 12). Only two areas at a time (p.11).
- **Limits we see:** another field. A network is not a city area. In our data thefts may also be found without looking at the network. So this shows that a loop **can** arise, not that ours has one.

## What we learn for version 3
- **Use:** name this risk for specialist 2: if the security team looked harder at networks with known thefts, those networks collect more marks, and our result looks too good.
- **Use:** count thefts as a share, never as a plain number, and keep the other two specialists, which do not use old marks.
- **Avoid:** saying that fading solves the loop. Here it did not.
- **Against our plan:** we cannot repair it. The repair needs to know how each theft was found. The makers of our dataset say that each theft was "identified as account takeover by incident response team of the online service" (https://github.com/das-group/rba-dataset, opened 30 December 2026; the same in Wiefling et al. 2022, p.7). How the team found each one, and whether it looked at networks, is not said.
- **Still open:** the size of this effect in our data.

This part is our own thinking, not the source's.
