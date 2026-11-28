# Related work

Earlier attempts to measure Hall-of-Fame worthiness or to compare players
across eras. For each: what it does, what we can borrow, and where it falls
short for our question (brief: actual competitive achievement, Hall status as
validation only).

> **Status:** first pass, 2026-11-28, built from search-result summaries and
> abstracts. Details are unverified: read the source itself before citing it
> in the paper. Add entries as you find them; one or two lines each.

## Hall-of-Fame metrics in other sports

**JAWS** (Jay Jaffe, 2004; [Baseball-Reference](https://www.baseball-reference.com/about/jaws.shtml)).
A player's score is the average of career WAR and their best-7-seasons WAR,
compared with the average inductee at their position.
- *Borrow:* an explicit peak-plus-longevity blend (Brief §6 "Peak vs. longevity"); peak seasons need not be consecutive.
- *Short:* the peak is part of the career, so the two overlap. The longer the peak window, the more it repeats career totals ([FanGraphs](https://blogs.fangraphs.com/chewing-on-jaws-at-20); [SABR critique](https://sabr.org/journal/article/assessing-hall-of-fame-worthiness-flaws-in-jaws/)). That's our double-counting problem. The bar is set by inductee averages, so it uses Hall status to build the standard (conflicts with Brief §8).

**Bill James's Hall of Fame Monitor and Hall of Fame Standards** ([Baseball-Reference glossary](https://www.baseball-reference.com:443/about/leader_glossary.shtml)).
The *Monitor* predicts what voters reward (100 means a good chance, 130 a near
certainty). The *Standards* score career totals against the average inductee.
- *Borrow:* the explicit split between "will voters elect this player?" and "does the record meet a standard?". We want the second.
- *Short:* the Monitor models votes, which the brief rules out as the goal.

**Black Ink / Gray Ink** ([Black Ink](https://www.baseball-reference.com/bullpen/Black_Ink)).
Counts the seasons a player led the league (Black) or was in the top ten (Gray).
- *Borrow:* a "dominance of contemporaries" measure, like weeks at No. 1 or year-end Top 5.
- *Short:* known era bias. Leading an 8-team league is easier than a 16-team one. In tennis, field sizes, event counts and tour structure changed the same way (Brief §6 "Tournament value over time").

**Basketball-Reference Hall of Fame Probability** ([method](https://www.basketball-reference.com/about/hof_prob.html)).
Logistic regression of election on championships, All-Star selections, peak
Win Shares and similar.
- *Borrow:* a simple, transparent supervised benchmark (Brief §10).
- *Short:* trained to reproduce votes.

**Machine-learning induction models (baseball).** Lloyd & Downey (2009),
radial basis function network, *J. Quant. Anal. Sports*, [doi:10.2202/1559-0410.1157](https://ideas.repec.org/a/bpj/jqsprt/v5y2009i1n6.html).
Freiman (2010), random forests with out-of-bag validation, *JQAS*,
[doi:10.2202/1559-0410.1245](https://www.degruyterbrill.com/document/doi/10.2202/1559-0410.1245/html).
- *Borrow:* validation designs (cross-validation, out-of-bag error), and separate models per player type, which is like our men/women calibration question.
- *Short:* again, the target is past votes.

## Rating tennis players across eras

**Tennis Abstract Elo** (Jeff Sackmann; [introduction](https://www.tennisabstract.com/blog/2019/12/03/an-introduction-to-tennis-elo/)).
Match-by-match ratings built from Sackmann's data, the same source we use.
The **Tennis 128** series ranks careers by combining Elo-based peak, best five
years and overall career ([series](https://tennisabstract.com/blog/category/the-tennis-128)).
- *Borrow:* the closest existing analogue to our peak, multi-year window and career dimensions; a reproducible opponent-strength rating (Brief §6 "Era and opponent strength").
- *Short:* Elo ratings are only meaningful *relative to the same period*. Adding any function of time to everyone's ratings leaves every match prediction unchanged, so raw cross-era comparisons aren't identified. That's an **identifiability** problem, and a key thing to understand before using Elo across eras.

**Baker & McHale (2014)**, dynamic paired-comparison model for comparing
players across eras, *European J. Operational Research* 236(2)
([RePEc](https://ideas.repec.org/a/eee/ejores/v236y2014i2p677-684.html)); a later
empirical-Bayes version for women (2017).
- *Borrow:* a statistical model built for exactly the cross-era problem; it handles the identifiability issue with explicit assumptions.
- *Short:* ranks greatness, not a Hall-caliber threshold.

**Angelini, Candila & De Angelis (2022)**, weighted Elo, *EJOR* 297(1).
- *Borrow:* Elo variants that weight by match importance or margin. Possible inputs for the elite-opponent and major dimensions.
- *Short:* built for predicting matches, not evaluating careers.

**Radicchi (2011)**, "Who is the best player ever? A complex network analysis
of the history of professional tennis" ([arXiv:1101.4028](https://www.arxiv.org/abs/1101.4028)).
PageRank on the network of who beat whom.
- *Borrow:* wins are weighted by the quality of who you beat, a different take on opponent strength.
- *Short:* a single greatness ranking (Connors comes out first), with no threshold.

**Extremes and persistence in men's tennis** ([arXiv:2608.27362](https://arxiv.org/pdf/2608.27362), 2026; only a fragment seen, read before using).
How exceptional the Big Three era was.
- *Possibly relevant to:* era strength, and whether dominance concentrates in periods.

## Point systems ("GOAT" calculators)

**Ultimate Tennis Statistics GOAT Points** ([GOAT list](https://ultimatetennisstatistics.com/goatList), [glossary](https://ultimatetennisstatistics.com/glossary)).
Configurable weighted points for tournament results, rankings, Elo, big wins,
head-to-head, titles and records. Open Era only. Code under Apache 2.0.
- *Borrow:* a ready catalogue of candidate achievement variables and a working example of a transparent weighted index (Working Paper §3).
- *Short:* weights are chosen by hand, not tested. It *extrapolates* careers for active players, a counterfactual the brief rules out. It ranks greatness rather than testing a threshold.

## Gaps (where our project is new)

- No published statistical model of **tennis** Hall-of-Fame eligibility turned up in this first search.
- Most Hall-of-Fame models in other sports predict *votes*. Few test whether a natural, Hall-blind threshold exists, which is the core of our question (Brief §6 "Threshold discovery", §16).
- Cross-era tennis work ranks greatness. None that we found asks how robust a yes/no classification is across reasonable specifications (Brief §6 "Robustness").
