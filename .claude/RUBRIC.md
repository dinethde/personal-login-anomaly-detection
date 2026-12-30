# Rubric

The marks in the brief, as checks. Page numbers are those of the brief.

## 1. Marking criteria from the brief

### Part A: application area review (10 marks) (pp.2, 4)

| # | Check |
|---|---|
| A1 | 500-1000 words, not counting the table, references and LLM statement |
| A2 | Shows **how AI has been applied** in the chosen domain (data mining for fraud and login security) |
| A3 | Lists relevant techniques and describes **notable results** with numbers, each cited |
| A4 | References for all work that is not my own, in one consistent style (Harvard) |
| A5 | States **clearly if and how any LLM was used** (p.2) |
| A6 | Grouped by idea with comparison, not a list of paper summaries |
| A7 | Names all three Part B techniques, because Part B must choose them "from part A" (p.4) |

### Part B: three techniques (12 marks, 4 each) (pp.2-3, 4)

| # | Check |
|---|---|
| B1 | Exactly three techniques, each 200-400 words |
| B2 | At least the implemented one is a **module technique** |
| B3 | Each covers strengths, weaknesses, advantages and disadvantages |
| B4 | Each gives examples of how it has been applied to fraud or login security, cited |
| B5 | Each states its **input data** and **expected output** |
| B6 | Each is compared on **data availability, time to set up, time to produce results, output** (p.4) |
| B7 | The goal is stated clearly |
| B8 | Ends by choosing the technique for Part C, with reasons. Any non-module technique is justified as an addition |

### Part C: implementation, drafted parts (pp.3, 4)

| # | Check |
|---|---|
| C1 | (a) A high-level diagram shows how all parts work together: architecture, data flow, transformations, outputs (5 marks) |
| C2 | (b) Describes the input: what kind of data, where it comes from, the format (4 marks) |
| C3 | (b) Describes the preprocessing needed (4 marks) |
| C4 | States that the data has more than 1,000 data points and how it is included with the notebook |
| C5 | (c) The prototype in the notebook covers input data and preprocessing, the technique, and output and visualisation (rows N1-N5) |
| C6 | Domain and technique are noted as different from the FYP (p.3), or flagged for the user to confirm |

### Part C: prototype (35 marks) (pp.3, 4)

| # | Check |
|---|---|
| N1 | One `.ipynb` holds the data and runs from top to bottom without changes (pp.1, 4) |
| N2 | Data handling: loading, cleaning, split and clues are right, with no leakage (5 marks) |
| N3 | Code quality: clear names, small functions, short comments, no dead code (5 marks) |
| N4 | Technique works, and each choice is explained (20 marks) |
| N5 | Output: every chart and table is labelled and has one line on what it shows (5 marks) |

### Part D: testing and evaluation (20 marks) (pp.3, 4)

| # | Check |
|---|---|
| P1 | Test methods are described, with expected against actual results (5 marks) |
| P2 | Results are discussed for this domain: how good, for which attackers and which users |
| P3 | Insights, and how they can improve login security (P2 and P3: 10 marks) |
| P4 | Strengths and limitations (5 marks). Failed tests and weak results are shown |

### Part E: fairness and sustainability (10 marks) (pp.3, 4)

| # | Check |
|---|---|
| E1 | Bias and fairness (with measured numbers), accessibility and inclusion, ethics (5 marks) |
| E2 | Computing cost, data storage, and ways to cut the impact in real use (5 marks) |

## 2. The 80-100 band (p.5)

| # | Check |
|---|---|
| H1 | Shows independent thought |
| H2 | Critically analyses sources: weaknesses named (made-up frauds, random splits, simulated users) |
| H3 | Research across a range of sources, not only one paper |
| H4 | Clear, confident writing in an appropriate format with good presentation |

## 3. Accuracy checks

| # | Check |
|---|---|
| F1 | Every number, quote and claim about a paper traces to a file in `research/sources/` or `research/notes/` with a page or URL |
| F2 | No invented results. Anything that needs the real data is written `[TO FILL: ...]` |
| F3 | Hedges kept: "probably", "about", "may" are not turned into certainties |
| F4 | Synthetic data is named as synthetic; simulated attackers are named as simulated |
| F5 | Every in-text citation has a reference entry, and every entry is cited |

## 4. Writing checks

| # | Check |
|---|---|
| W1 | Plain, clear English; short sentences; terms explained on first use |
| W2 | No filler, hype or empty phrases ("crucial", "delve", "plays a vital role") |
| W3 | Headings match the brief's part names |
| W4 | Tables and the diagram are readable in the notebook |
