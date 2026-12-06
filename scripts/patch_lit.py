import io
base = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/"
p = base + "PAPER.md"
t = io.open(p, encoding="utf-8").read()
orig = t

old = "What is specific to our setting is the target: in SMAA and robust ordinal regression the alternative one asks about is defined by the same criteria being aggregated, whereas here the question is whether a method that is best for an *external* downstream task can be selected by an evaluation system built from different criteria. To our knowledge that question has not been posed for single-cell integration benchmarks, but we have not carried out a systematic survey of the benchmark-validity literature and make no claim of priority."
parts = []
parts.append("What is specific to our setting is the target: in SMAA and robust ordinal regression the alternative one asks about is defined by the same criteria being aggregated, whereas here the question is whether a method that is best for an *external* downstream task can be selected by an evaluation system built from different criteria. The inverse weight-space question has also been posed directly in MCDA, in the form of which weight values make a given alternative rank first [43].")
parts.append("")
parts.append("The scope of our claim must be stated precisely. A full-range sweep of the batch-correction weight on the scIB composite has already been published, over 1,001 weight values, 17 methods including the unintegrated baseline and 14 metrics [9]; we do not claim that sweep. Related work has established that benchmark rankings do not transfer to downstream tasks [38, 39], that relative performance changes with benchmark task selection [40], and that conclusions about model superiority depend on implicit aggregation choices [41, 42]; we do not claim those findings either. What we add is the specific combination: taking a downstream task\u2019s best-performing method as the target and asking whether it is reachable anywhere in the weight space of a single-cell integration composite. Within the literature we searched, we did not find that formulation, but our search covered titles and abstracts only and did not include Semantic Scholar, Google Scholar, ACL Anthology full text, SSRN full text or Chinese-language sources. We therefore make no claim of priority.")
new = "\n\n".join(parts)
n1 = t.count(old)
t = t.replace(old, new)

ref_old = "37. Emmerich MTM, Deutz AH. A tutorial on multiobjective optimization: fundamentals and evolutionary methods. *Natural Computing* 2018. doi:10.1007/s11047-018-9685-y"
refs = "\n".join([
 "37. Emmerich MTM, Deutz AH. A tutorial on multiobjective optimization: fundamentals and evolutionary methods. *Natural Computing* 2018. doi:10.1007/s11047-018-9685-y",
 "38. Gevers I, Daelemans WMP. Benchmarking the Benchmarks: Testing the Predictive Validity of Commonsense Benchmarks. *arXiv* 2026. arXiv:2608.03340",
 "39. Patel D, El Maghraoui K. Beyond Static Leaderboards: Predictive Validity for the Evaluation of LLM Agents. *arXiv* 2026. arXiv:2606.19704",
 "40. Dehghani M, Tay Y, et al. The Benchmark Lottery. *arXiv* 2021. arXiv:2107.07002",
 "41. Huang W-J. What Does an LLM-Agent Leaderboard Rank Actually Compare? *arXiv* 2026. arXiv:2609.07785",
 "42. Gjorgjevikj A, Korou\u0161i\u0107 Seljak B, et al. On the Robustness of Multilingual Text Embedding Rankings Across Learning Tasks, Languages, and Benchmark Datasets. *arXiv* 2026. arXiv:2605.31142",
 "43. Mazurek J, Strza\u0142ka D. On the Monte Carlo weights in multiple criteria decision analysis. *PLOS ONE* 2022. doi:10.1371/journal.pone.0268950",
 "44. Luo Y, Germain P, von Meyenn F, Robinson MD. On metrics for subpopulation detection in single-cell and spatial omics data. *Nucleic Acids Research* 2025. doi:10.1093/nar/gkaf921",
])
n2 = t.count(ref_old)
t = t.replace(ref_old, refs)
io.open(p, "w", encoding="utf-8").write(t)
print("prior-art:", n1, "| refs:", n2)