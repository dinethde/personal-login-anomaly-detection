# Detecting Account Takeover with Three Specialist Detectors

**A data mining approach to finding stolen accounts from login records**

6COSC020W Applied AI, Coursework 1 (2026/27)

[TO FILL: student number and full name]

## Abstract

Account takeover happens when a thief logs in to another person's account with a stolen password. Because the password is correct, the online service must judge the login by other signs, such as the country, the network and the device it comes from. This is difficult for two reasons. Confirmed thefts are very rare, and honest people also travel and change devices. A useful detector must therefore find thieves without repeatedly stopping the people it protects.

This project develops and tests a prototype for that task on a public set of login records, which has artificial values modelled on the real logins of a Norwegian service. Thieves do not all behave alike, so the prototype joins three small detectors, called specialists. The first looks for logins from rare countries and networks. The second looks for networks where thefts have happened before. The third uses logistic regression to find logins that do not fit a person's own habits. An alarm is raised when at least one specialist is very sure, and the alarm level is set so that about 1% of honest logins are stopped.

The prototype was tested on months that were not used to build it. In December 2020 and January 2021, it caught many more simulated thieves from the victim's own country than the best method of an earlier version of this project, and about as many from far away. In earlier months, which were already known, it caught 37 of 38 confirmed thefts, against 31 for that method. This difference may still be due to chance.

The prototype narrowly missed one of the four conditions that were fixed before the test. It stopped 1.06% to 1.08% of honest logins, while the condition allowed 1.05%. An attempt to improve it did not succeed in a last test on February 2021, so the original design was kept. In that month it met all four conditions and stopped 0.71% to 0.72% of honest logins. Its main limits are that it still misses most simulated thieves who imitate the victim well, and that it stops honest people from small countries too often.

## Contents

| Part | Content |
|---|---|
| A | Application area review: how AI has been used against account takeover and fraud |
| B | Comparison and evaluation of three AI techniques, and the choice of one |
| C | Implementation: the system, the data and the working prototype |
| D | Testing and evaluation: results, their meaning, strengths and limitations |
| E | Equity, diversity, inclusion and sustainability |

**Running the notebook.** The report, the code and the data are all in this file, so no other file or internet connection is needed. The notebook runs from top to bottom in about eight minutes on Python 3.14, with numpy 2.6.0, pandas 3.1.2, scikit-learn 1.10.0 and matplotlib 3.11.2.
