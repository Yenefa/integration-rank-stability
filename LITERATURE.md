# 先验工作证据表（文献调研结果）

检索日期：2026-12-05。来源 API：OpenAlex(OA)、PubMed E-utilities(PM)、Europe PMC(EPMC)、Crossref(CR)、NCBI BioC。
入表标准：每条至少经两个 API 交叉核实 DOI 或 PMID；无法核实的不入表。

## 一、方法学依据

| 主题 | 文献 | DOI / PMID | 核心结论 | 与本研究关系 |
|---|---|---|---|---|
| scVI | Lopez R, et al. (2018) Deep generative modeling for single-cell transcriptomics. Nature Methods | 10.1038/s41592-018-0229-2 / 30504886 | 用深度神经网络与随机优化对单细胞表达做概率建模 | scVI 臂依据；变分推断的随机性是种子敏感性检验对象 |
| scANVI | Xu C, et al. (2021) Probabilistic harmonization and annotation... Mol Syst Biol | 10.15252/msb.20209620 / 33491336 | 用细胞类型标签做半监督整合与注释 | scANVI 臂依据；依赖标签质量 |
| Harmony | Korsunsky I, et al. (2019) Fast, sensitive and accurate integration... Nature Methods | 10.1038/s41592-019-0619-0 / 31740819 | 投影到共享低维嵌入，按细胞类型而非数据集聚类 | Harmony 臂依据 |
| ComBat | Johnson WE, et al. (2007) Adjusting batch effects... Biostatistics | 10.1093/biostatistics/kxj037 / 16632515 | 经验贝叶斯批次校正；指出常需较大批次才稳定 | ComBat 基线依据 |
| ComBat-seq | Zhang Y, et al. (2020) NAR Genomics Bioinf | 10.1093/nargab/lqaa078 / 33015620 | 高斯假设不适用于计数数据，改用负二项回归 | 说明我们使用标准 ComBat 的口径差异 |

## 二、基准与排名依赖性

| 主题 | 文献 | DOI / PMID | 核心结论 |
|---|---|---|---|
| scIB 基准 | Luecken MD, et al. (2022) Benchmarking atlas-level data integration. Nature Methods | 10.1038/s41592-021-01336-8 / 34949812 | 68 种方法组合、13 个任务、14 个指标；HVG 选择提升表现，scaling 使方法偏向批次去除 |
| 早期基准 | Tran HTN, et al. (2020) Genome Biology | 10.1186/s13059-019-1850-9 / 31948481 | 14 种方法 5 种场景；推荐 Harmony、LIGER、Seurat 3，与后续基准推荐不完全一致 |
| 预注册式基准 | Liu C, et al. (2025) Nature Methods | 10.1038/s41592-025-02856-3 / 41083898 | 注册报告式多任务评测，支持取数前固定指标与决策规则 |
| 基准现状 | Cao Y, et al. (2025) Briefings in Bioinformatics | 10.1093/bib/bbaf380 / 41045508 | 评估 282 篇基准论文，指出方法稳健性等维度常被忽略 |
| 校正伪影 | Antonsson SE, Melsted P (2025) Genome Research | 10.1101/gr.279886.124 / 40623818 | 8 种方法比较：校正过程本身引入可测伪影，仅 Harmony 在全部测试中稳定 |

## 三、指标口径与失效条件

| 主题 | 文献 | DOI / PMID | 核心结论 |
|---|---|---|---|
| 混合度量比较 | Lütge A, et al. (2021) Life Science Alliance | 10.26508/lsa.202001004 / 33758076 | 批次混合度量在可扩展性、灵敏度与处理组成差异能力上不同，不可互换 |
| kBET | Büttner M, et al. (2019) Nature Methods | 10.1038/s41592-018-0254-1 / 30573817 | kNN 检验量化批次效应；低维可视化判断校正效果不精确 |
| ASW 缺陷 | Rautenstrauch P, Ohler U (2026) Nature Biotechnology | 10.1038/s41587-025-02743-4 / 40739072 | silhouette 类指标在整合场景下假设被违反，不能可靠评估批次去除或生物信号保留 |
| iLISI 定义 | Hrovatin K, et al. (2025) BMC Genomics | 10.1186/s12864-025-12126-3 / 41168710 | iLISI 按单细胞局部邻域的批次组成评估混合；增大 KL 正则不改善整合 |
| cLISI 与图依赖 | Yi C, et al. (2025) Genome Biology | 10.1186/s13059-025-03869-z / 41267095 | iLISI、cLISI、kBET 均在全体细胞构建的 kNN 图上计算 → 指标随细胞数变化 |
| 指标假设失效 | Myradov M, et al. (2026) bioRxiv 预印本 | 10.64898/2026.04.22.720135 | 现有指标依赖常被违反的假设；不平衡组成、异质密度下评估可大幅变化，基准间排名常不一致 |
| 指标盲区 | Codicè F, et al. (2025) bioRxiv 预印本 | 10.1101/2025.05.12.653389 | 校正后批次来源仍可被 probing 识别，而标准无监督指标检测不到 |

## 四、稳健性：种子、规模、权重

| 主题 | 文献 | DOI / PMID | 核心结论 |
|---|---|---|---|
| 权重→排名（最接近） | Chen L (2026) Research Square 预印本 | 10.21203/rs.3.rs-10462090/v1 | 重分析 scIB：权重 0.641 起赢家由 scANVI 变 Scanorama，0.645 起变 Harmony；最不一致权重下 τb=0.494，25.2% 方法对反转；任务重抽样下 scANVI 仅 56.0% 获胜 |
| 组成不平衡 | Maan H, et al. (2024) Nature Biotechnology | 10.1038/s41587-023-02097-9 / 38429430 | 2600 次整合实验显示不平衡显著影响聚类、分类、差异表达、映射与轨迹推断 |
| 种子（表示层） | Jain A (2026) Research Square 预印本 | 10.21203/rs.3.rs-11109782/v1 | 仅改种子时表示稳定性：PCA 1.000，scVI 0.258–0.526 |
| 种子（聚类层） | Zagaria N, et al. (2026) bioRxiv 预印本 | 10.64898/2026.06.16.732539 | 100 个种子下 Scanpy 平均 40.46% 细胞分配不稳定 → ARI 类指标自带种子噪声 |
| 超参敏感性 | Kassab M, et al. (2026) bioRxiv 预印本 | 10.64898/2026.02.10.705093 | 960 次训练：scVI 潜空间维度敏感，HVG 训练普遍更好 |
| 半监督稳健性 | Shen X, et al. (2026) PLoS Comput Biol | 10.1371/journal.pcbi.1014008 / 41838767 | 既往半监督收益与稳健性结论多来自理想化设定 |
| 降采样与整合 | Ren J, et al. (2022) J Biomed Inform | 10.1016/j.jbi.2022.104093 / 35537690 | 细胞数规模本身会改变整合表现 |
| 预处理口径 | Park Y, Hauschild AC (2024) BMC Bioinformatics | 10.1186/s12859-024-05788-5 / 38689234 | 16 种数据变换显著影响低维表示与整合结果 |

## 五、数据来源

| 主题 | 文献 | DOI / PMID |
|---|---|---|
| CZ CELLxGENE Discover | CZI Cell Science Program, et al. (2025) Nucleic Acids Research | 10.1093/nar/gkae1142 / 39607691 |

## 六、缺口结论

当前检索范围内，未发现同时以**随机种子**、**子抽样规模**和**指标口径**为因子、在预注册指标下检验方法排名稳定性并给出不确定性区间的研究。最接近的三项各自只覆盖其中一维：Chen 2026（权重）、Jain 2026 与 Zagaria 2026（种子，但对象是表示/聚类而非整合指标排名）、Maan 2024（组成不平衡而非细胞数规模）。

本研究的新增点：把这条「配置 → 指标 → 排名」链路在预注册口径下端到端量化，并报告方法主效应在方差中的占比。

## 六之二、2026-12-06 补充（来自 SciSpace 检索表）

| 主题 | 文献 | DOI | 状态 |
|---|---|---|---|
| 单细胞基础模型在真实数据整合上的基准 | Han S (2026) Benchmarking single-cell foundation models for real-world RNA-seq data integration | 10.64898/2026.04.17.719314 | 预印本，未入原表 |
| 无监督评估的扰动稳健性 | Sallam A (2026) Robustness to nuisance perturbations enables unsupervised evaluation of single-cell foundation models | 10.64898/2026.08.22.746357 | 预印本，未入原表 |
| 跨评估协议轴的排名不稳定性（GRN 领域） | Kendiukhov I (2026) Quantifying Ranking Instability Across Evaluation Protocol Axes in Gene Regulatory Network Benchmarking | 10.48550/arxiv.2603.03493 | arXiv 预印本，方法学近邻工作 |
| Silhouette 批评（预印本版） | Rautenstrauch P, Ohler U (2025) Metrics Matter: Why We Need to Stop Using Silhouette in Single-Cell Benchmarking | 10.1101/2025.01.21.634098 | 与已入表的 Nature Biotechnology 版（10.1038/s41587-025-02743-4）为同一工作 |

说明：Kendiukhov（2026）虽在基因调控网络基准领域，但已系统量化「跨评估协议轴的排名不稳定性」，因此本研究的定位应是「把该思路带入单细胞整合并给出解析预测规则」，而非声称首次提出排名不稳定性分析。

## 七、未能核实条目（不入表）

1. iLISI/cLISI 归属 Korsunsky 2019：摘要与可访问全文均未能确认该归属。
2. Luecken MD, et al. (2025) Defining and benchmarking open problems in single-cell analysis. Nature Biotechnology，DOI 10.1038/s41587-025-02694-w / PMID 40595413：DOI 已核实，但各 API 均取不到摘要，无法给出可核查结论。
3. CZ CELLxGENE Census 专门论文：未检索到；版本号以官方文档为准（本次使用 2025-11-17）。
4. Luecken 2022 是否报告多个随机种子：摘要未说明，不作为种子稳健性证据。
5. Li J, et al. (2020) Cell Regeneration，DOI 10.1186/s13619-020-00041-9：摘要未列出所比较方法，未入表。
6. 预印本状态：Chen 2026、Jain 2026、Myradov 2026、Kassab 2026、Zagaria 2026、Codicè 2025 均未经同行评议，结论强度按预印本对待。
