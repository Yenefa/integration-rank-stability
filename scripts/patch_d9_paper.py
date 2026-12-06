import io
p = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/PAPER.md"
t = io.open(p, encoding="utf-8").read()
orig = t

old1 = ("The tonsil dataset contains **19,517 genes and therefore does not satisfy the protocol's "
        "whole-transcriptome threshold of more than 20,000 genes**. That threshold was retained and not "
        "relaxed. It could not be evaluated before download because the CZ CELLxGENE dataset API does "
        "not expose a feature count; the 10x assay served only as a pre-download proxy, and this dataset "
        "shows that proxy to be insufficient. The shortfall is registered as deviation D9, and the "
        "tonsil cohort is consequently reported as a **supplementary validation carrying a protocol "
        "deviation**, not as a second fully compliant validation. The brain cohort (20,110 genes) is "
        "the only independent validation cohort that satisfies the protocol in full.")
new1 = ("The tonsil dataset contains **19,517 genes and therefore does not meet this study's own "
        "inclusion criterion of more than 20,000 genes**. That criterion was retained and not relaxed. "
        "The failure is of an inclusion criterion we set, not of scientific validity: the dataset is "
        "still whole-transcriptome sequencing, because the distinction between whole-transcriptome and "
        "targeted sequencing turns on the experimental technique (10x 3' v2 and 5' v1 here, against a "
        "BD Rhapsody targeted panel of 458 genes in the primary cohort) and not on the gene count. "
        "The criterion could not be evaluated before download because the dataset metadata endpoint "
        "used in this study did not return a feature count, and the 10x assay served only as a "
        "pre-download proxy that this dataset shows to be insufficient; reading the var layer of the "
        "Census SOMA object would not necessarily have required downloading expression data, and the "
        "actual obstacle in our environment was unstable SOMA access. Both of these statements rest on "
        "our own execution log and were not independently verified. The shortfall is registered as "
        "deviation D9, and the tonsil cohort is consequently reported as a **supplementary validation "
        "carrying a protocol deviation**, not as a second fully compliant validation. The brain cohort "
        "(20,110 genes) is the only independent validation cohort that satisfies the protocol in full. "
        "All 30 tonsil runs are retained, and no further experiments were added.")

t = t.replace(old1, new1)

old2 = ("**This cohort does not fully satisfy the validation protocol, and we do not present it as if it did.** "
        "The protocol requires a whole-transcriptome dataset with more than 20,000 genes; this threshold was "
        "**retained and not relaxed**. The selected tonsil dataset contains **19,517 genes** and therefore falls "
        "below it. The threshold could not be evaluated before download because the CZ CELLxGENE dataset API "
        "does not expose a feature count, and the 10x assay was used only as a pre-download proxy — a proxy this "
        "dataset shows to be insufficient. The deviation is registered as D9.")
new2 = ("**This cohort does not fully satisfy the validation protocol, and we do not present it as if it did.** "
        "The protocol sets an inclusion criterion of more than 20,000 genes, and that criterion was **retained "
        "and not relaxed**. The selected tonsil dataset contains **19,517 genes** and therefore does not meet it. "
        "This is a failure of a criterion we set rather than a loss of scientific validity: the dataset is still "
        "whole-transcriptome sequencing, since that distinction turns on the experimental technique rather than "
        "on the gene count. The criterion could not be evaluated before download because the dataset metadata "
        "endpoint used in this study did not return a feature count; reading the var layer of the Census SOMA "
        "object would not necessarily have required downloading expression data, and the actual obstacle in our "
        "environment was unstable SOMA access. Both statements rest on our own execution log and were not "
        "independently verified. The deviation is registered as D9.")

t = t.replace(old2, new2)
io.open(p, "w", encoding="utf-8").write(t)
print("changed:", t != orig)
