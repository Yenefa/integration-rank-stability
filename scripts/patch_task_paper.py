import io
p = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/PAPER.md"
t = io.open(p, encoding="utf-8").read()
orig = t

old = "We propose that benchmarks report the Pareto set, both margins and the count of invertible pairs, all computable from the score table at no additional cost."
parts = []
parts.append("We propose that benchmarks report the Pareto set, both margins and the count of invertible pairs, ")
parts.append("all computable from the score table at no additional cost. A task-driven audit then asks the question ")
parts.append("that matters in practice: for a given research task, can any weight make the composite champion the ")
parts.append("best method? In two of four cohorts the answer was no. In the brain cohort the leaderboard was at its ")
parts.append("most stable - one method Pareto-optimal, only three of ten pairs invertible, the winner undisplaceable ")
parts.append("at any weight - and that same dominance prevented the composite from ever selecting the method that was ")
parts.append("actually best for cell annotation at the authors\u2019 own label resolution. Stability and task-optimality ")
parts.append("are different properties, and a stable leaderboard can be systematically wrong for a specific task.")
new = "".join(parts)
n = t.count(old)
t = t.replace(old, new)

old2 = "None of this makes a leaderboard useless. It makes its precision legible."
q = []
q.append("The task-driven audit sharpens the point. For rare-population identification and for donor-controlled ")
q.append("disease-state preservation, the choice among methods mattered little once supervision and donor effects ")
q.append("were accounted for; for annotation at a resolution different from the one used to train the ")
q.append("semi-supervised method, the composite champion was frequently not the best choice, and in one cohort no ")
q.append("weight could have selected the best method. A leaderboard therefore answers a narrower question than it ")
q.append("appears to, and the audit that exposes this costs only the computation of the task readout itself.") 
q.append("")
q.append("None of this makes a leaderboard useless. It makes its precision legible.")
new2 = "".join(q)
m = t.count(old2)
t = t.replace(old2, new2)
io.open(p, "w", encoding="utf-8").write(t)
print("abstract:", n, "| conclusion:", m)