# Recorded AI Tool–Task Matches and Worker Automation Preferences

**An AI-assisted task-level replication and exploratory extension**

Project 4 · Independent research · 30 December 2026

## Abstract

We examined whether recorded matches of publicly listed agentic tools align with workers’ stated automation preferences or expert-rated technological capability. Joining Stanford WORKBank and Cohere’s Agentic Task Ecosystem (ATE) by O\*NET task ID yielded 844 shared tasks. Good-match tool counts were weakly associated with expert ratings (Spearman ρ = 0.1701) and essentially unassociated with worker ratings (ρ = −0.0029). In an occupation-adjusted model of log(1 + count), the difference between standardized expert and worker coefficients was 0.1704 (95% CI 0.0308–0.3099; nominal p = 0.0167). The analogous difference for binary good-match coverage was less conclusive (p = 0.0642). Of the 844 tasks, 259 (30.7%) had at least one good match. The findings extend a previously reported occupation-level pattern to tasks; they concern recorded match abundance, not verified automation, investment, adoption or developer motivation.

## 1. Research question and prior work

Does the abundance of recorded AI tool–task matches correspond more closely with expert-rated capability than with workers’ stated desire for automation? WORKBank [2,4] surveys domain workers and experts and compares the two perspectives, identifying a desire–capability landscape. The authors also mapped Y Combinator company descriptions and agent research papers to tasks; they found no significant differences in average company mappings across the four zones. ATE [1,3] instead catalogs publicly listed Model Context Protocol (MCP) tools and assigns each a nearest occupational task and a judge-produced match quality.

ATE already addresses the central question in Section 5.2: across 65 occupations, expert capability correlates with coverage (ρ = 0.31), whereas worker desire does not (ρ = 0.09); the dependent-correlation equality test is inconclusive (p = 0.18). The present study is therefore a conceptual replication and exploratory extension, using tasks rather than occupations, including tasks without recorded good matches, separating abundance from binary coverage, and directly contrasting regression coefficients. It is not an independent new dataset or a claim of discovery priority.

## 2. Data and integration

WORKBank's survey was conducted in early 2025; ATE records public MCP listings collected in May 2026. The specific WORKBank files accessed contain 5,731 worker ratings from 1,361 distinct IDs and 2,057 expert ratings from 53 IDs (these file-level counts differ from the original paper's participant totals). Nineteen exact duplicate expert records were removed, leaving 2,038; repeated expert–task pairs were identical. The study uses the 1–5 automation desire and capacity rating fields, averaged separately within each task. Worker desire asks whether the worker wants AI to do a task if it could perform it completely; expert ratings are assessments, not observed task performance.

ATE includes 694,411 rank-one records for distinct tools, representing 70,927 server IDs in this table, and 18,796 O\*NET 29.2 task records [5]. The full ATE registry has more servers, including those without parsed tools. In the match table, 18,058 records are labeled good, 591,826 partial, 84,522 bad and five unlabeled. All 844 shared worker/expert task IDs join to ATE task metadata with exact task descriptions. No orphan match IDs or occupation-code discrepancies were found; 13 match-table texts differ from ATE task-table text, all outside the study sample.

For each of 844 tasks, the primary outcome counts distinct tool IDs with ATE's good label; a second definition allows good or partial. Server counts replace tool IDs with distinct MCP server IDs. Binary coverage means at least one qualifying record, not actual deployment. A task without a qualifying record receives zero. The regression sample contains 843 tasks in 104 occupations after excluding one incomplete specialization score. Of the 844 tasks, 797 are marked software-performable by ATE. Each task is equally weighted.

## 3. Measurement and statistical methods

ATE retrieves a nearest task using embeddings, then uses a language-model judge to assign match quality. A good label is intended to represent a direct task action; a partial label may indicate a component, information retrieval or uncertainty [1, §3.2]. We use those recorded labels without relabeling the corpus.

Spearman correlations describe rank associations with counts, including tied zeros. The adjusted ordinary least squares models predict log(1 + count) or an indicator for any match (a linear probability model). Task-level worker and expert means and ATE's SFI specialization score are standardized in the complete sample. Models include software performability, SFI and O\*NET-SOC occupation fixed effects; uncertainty is estimated with occupation-clustered standard errors and normal-reference confidence intervals. A linear contrast directly compares the two standardized rating coefficients. The conditional abundance analysis resamples whole occupations 2,000 times (seed 20261229). Sensitivity checks vary quality definitions, similarity thresholds, minimum ratings and exclusion of the highest-count tasks. All analyses are exploratory; p-values and intervals are nominal and are not corrected for multiple comparisons. 

### Extraction and match-quality audit

The five original files passed archived SHA-256 checks. A standard PyArrow reader agreed with all ten selected columns of the earlier custom extraction (694,411 match rows and 18,796 task rows, with exact identifier/text agreement and zero observed numeric differences). The integrated frame and six historical analysis outputs agreed across extraction methods. This tests technical integrity, not whether the source labels are correct.

ATE's own blind human assessment of 120 good pairs reported 76.7% precision, with more errors for sparsely matched tasks [1, §3.2]. To screen whether that concern also appears in our overlap, we drew 20 good, 10 partial and five bad records from that overlap, shuffled them, and had ChatGPT review only the task statement, tool name and up to 500 characters of description before comparing its judgments with source labels. Nine of 20 good records looked plausibly complete, ten looked component-level or ambiguous, and one did not appear relevant. The 20 good records represented only 11 tasks; 201 of 5,001 good records in the full overlap lacked descriptions. This stricter screen cannot estimate precision or human agreement. Rank-one pairs alone cannot reveal missed matches. We therefore interpret the labels as recorded matches only.

## 4. Results

### 4.1 Coverage and abundance

259 of 844 tasks (30.7%) have at least one good match; 671 (79.5%) have a good or partial match. Among tasks with good matches, the median count is three and the maximum is 990. Tasks with good matches average 3.025 in worker desire and 3.674 in expert capability, compared with 3.015 and 3.365 for tasks without good matches.

**Table 1. Task coverage and rank correlations with match counts**

| Outcome definition | Tasks covered | ρ worker | ρ expert |
|:--|--:|--:|--:|
| Good tools | 259 | −0.0029 | 0.1701 |
| Good servers | 259 | −0.0025 | 0.1695 |
| Good or partial tools | 671 | 0.0301 | 0.2513 |
| Good tools, software-performable only (n = 797) | 259 | −0.0127 | 0.1568 |

![Figure 1. Spearman correlations with good-match tool counts (844 tasks).](../figures/01_correlations.png)

![Figure 2. Recorded task coverage under alternative match-quality definitions.](../figures/03_coverage.png)

### 4.2 Occupation-adjusted comparisons

Table 2 reports the focal good-tool models. The adjusted log-count contrast is positive, but the corresponding binary contrast includes zero. A one-standard-deviation increase in expert ratings corresponded to a 4.6 percentage point increase in estimated coverage, holding other predictors fixed. The expert–worker difference was 5.65 percentage points (95% CI −0.33 to 11.64). The two models use different scales, so their p-values alone cannot establish that the associations differ across outcomes.

| Outcome / term | Estimate | 95% CI | p |
|:--|--:|:--|--:|
| Log count: worker | 0.0081 | [−0.0796, 0.0959] | 0.8559 |
| Log count: expert | 0.1785 | [0.0757, 0.2813] | 0.0007 |
| Log count: expert − worker | 0.1704 | [0.0308, 0.3099] | 0.0167 |
| Presence: worker | −0.0105 | [−0.0474, 0.0263] | 0.5755 |
| Presence: expert | 0.0460 | [0.0083, 0.0837] | 0.0167 |
| Presence: expert − worker | 0.0565 | [−0.0033, 0.1164] | 0.0642 |

Table 2. 843 tasks, 104 occupation clusters. Each predictor effect is per one sample SD, holding other covariates fixed; presence coefficients are probability differences. Full-model R² = 0.309 (log count) and 0.281 (presence), not the independent predictive contribution of the two ratings.

![Figure 3. Adjusted good-tool log-count coefficients and 95% confidence intervals.](../figures/02_adjusted.png)

With server counts, the adjusted log-count contrast is 0.1651 (95% CI 0.0280–0.3023); with good or partial tool counts it is 0.3437 (0.1464–0.5410). Broader binary coverage has a nominally positive contrast of 0.0525 (0.0072–0.0979), but measures a less specific construct. Among the 259 good-covered tasks, the worker and expert rank correlations with counts are −0.0787 and 0.1557, respectively. The occupation-block bootstrap interval for the conditional correlation difference is 0.0474–0.4018. This is a selected sample, not a causal decomposition of coverage and abundance.

### 4.3 Robustness and unfavorable results

Requiring at least two ratings from each group retains 823 tasks; good-count correlations are −0.0059 and 0.1735. In adjusted models excluding the top 1% of observed tool counts, the expert-minus-worker difference is 0.1718 (nominal p = 0.0141). Restricting to software-performable tasks likewise retains the direction. These checks do not remove uncertainty from the original judge's classifications.

With minimum good-match cosine similarities of 0.50, 0.60 and 0.70, coverage falls to 232, 137 and 30 tasks, and capability correlations to 0.161, 0.108 and 0.084. Worker correlations remain near zero. At 0.80, one task remains covered. These cutoffs are not calibrated accuracy thresholds; they disproportionately remove positive outcomes and should not be interpreted as definitive validation.

![Figure 4. Sensitivity of associations to minimum cosine similarity.](../figures/04_sensitivity.png)

An earlier mismatch analysis was not robust. Among 823 sufficiently rated tasks, inclusive absolute cutoffs (high ≥3.5, low ≤2.5) yield 36 high-desire/low-capability cases and 66 in the reverse direction; strict inequalities yield 21 and 43. Strict sample marginal quartile cutoffs reverse the imbalance (44 versus 33). We retain no directional mismatch conclusion.

## 5. Discussion and limitations

In this sample, recorded tool abundance is weakly associated with expert ratings and nearly unassociated with worker desire. The adjusted comparison is consistent with the ATE occupation-level pattern, but it does not establish that developer decisions are driven by capability rather than workers' preferences. There is no evidence here of actual tool use, success, commercial demand, investment or technological impossibility. The primary association may reflect selection into public registries, task wording, digitizability, the matching algorithm or developer and marketplace characteristics.

Three limitations are particularly consequential. First, the label audit indicates that recorded good matches can overstate end-to-end automation and rank-one matching can omit genuine matches. Errors may be correlated with task characteristics, and no gold-standard evaluation on this overlap exists. Second, worker and expert ratings capture different constructs and may differ in reliability; averaging sparse ratings and clustering by occupation does not model crossed rater–task dependence, measurement error or possible cross-occupation dependence from shared raters. No causal or out-of-sample prediction test was performed. Third, the 2025 ratings and 2026 listings describe different time periods; the 104 occupations are not representative of all work. The statistical evidence is exploratory and subject to multiplicity, not a confirmatory hypothesis test.

## 6. Conclusion

Across 844 tasks, expert ratings showed a weak positive association with the number of recorded good matches. Worker desire showed almost no rank association. In the adjusted log-count model, the expert coefficient exceeded the worker coefficient. For the simpler question of whether a task had any good match, the interval for that difference included zero. These results describe how listings map to tasks. They cannot tell us why developers built the tools or whether workers would use them.

## Data and code availability

The accompanying compendium contains the analysis code, aggregate results, figures, input checksums and reproduction instructions. Obtain the original files from WORKBank [4] and ATE [3]. The compendium excludes source data and row-level derivatives.

## References

1. Munyikwa, Z., Lund, C., Euyang, T., Peppin, A., & Fadaee, M. (2026). *The Agentic Task Ecosystem: A Supply-Side Record of Agentic Automation* (v1). arXiv:2612.17438. <https://arxiv.org/abs/2612.17438v1>
2. Shao, Y., Zope, H., Jiang, Y., Pei, J., Nguyen, D., Brynjolfsson, E., & Yang, D. (2025; revised 2026). *Future of Work with AI Agents: Auditing Automation and Augmentation Potential across the U.S. Workforce* (v3). arXiv:2506.06576. <https://arxiv.org/abs/2506.06576v3>
3. Cohere Labs. *Agentic Task Ecosystem (ATE)* [Dataset and data dictionary]. <https://huggingface.co/datasets/CohereLabs/ATE>
4. Stanford SALT-NLP. *WORKBank* [Dataset]. <https://huggingface.co/datasets/SALT-NLP/WORKBank>
5. U.S. Department of Labor, Employment and Training Administration. *O\*NET 29.2 database*. <https://www.onetcenter.org/database.html>
