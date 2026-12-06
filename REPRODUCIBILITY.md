# 复现指南（REPRODUCIBILITY）

本仓库包含从原始公开数据到全部结果表的完整流水线。所有实验在单台机器上完成，无需付费算力。

## 1. 环境

| 组件 | 版本 |
|---|---|
| 操作系统 | Windows 11 + WSL2 Ubuntu 24.04.5 |
| Python | 3.12.3 |
| scanpy | 1.12.6 |
| anndata | 0.13.5 |
| scvi-tools | 1.5.2 |
| scib | 1.1.7 |
| harmonypy | （随 scib 安装） |
| numpy / pandas / scipy / scikit-learn | 2.5.5 / 2.3.3 / 1.18.1 / 1.9.1 |
| PyTorch | 2.4.0+cu121（CUDA 12.1） |
| GPU | NVIDIA RTX 4060 Laptop，8188 MiB，驱动 531.97 |
| CPU / 内存 | 16 核 / 约 9.9 GB（WSL 默认配置） |

**驱动约束**：驱动 531.97 最高只支持 CUDA 12.1，因此 PyTorch 必须是 **cu121** 构建。安装方式：

```bash
pip install torch==2.4.0 --index-url https://mirrors.aliyun.com/pytorch-wheels/cu121
```

（该镜像提供 `torch-2.4.0+cu121-cp312-cp312-linux_x86_64.whl`；其余包用清华 PyPI 镜像安装。）

## 2. 数据

全部数据来自 CZ CELLxGENE Discover，census 镜像 **2025-11-17**。

下载前缀：`https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads/<dataset_id>.h5ad`

| dataset_id | 队列 | 字节数 | SHA-256 前 16 位 |
|---|---|---|---|
| b3a5a10f-b1cb-4e8e-abce-bf345448625b | 骨髓（白血病） | 27,467,534 | cd6e5e5a988b769d |
| cd4c96bb-ad66-4e83-ba9e-a7df8790eb12 | 骨髓（健康） | 59,445,406 | e8d71bb6bec9276d |
| 5b25a46f-f1cf-4caa-9e10-6ab81dfe9174 | 血液（纵向） | 110,976,580 | 3de93aeca208b0a3 |
| 3241c34f-581a-4de3-81fe-28e3de182680 | 血液（横断面） | 150,017,321 | c103d029a06ed352 |
| 9df60c57-fdf3-4e93-828e-fe9303f20438 | 肾脏 A | 161,053,171 | 09b6a2fbeb4d8904 |
| 9ea768a2-87ab-46b6-a73d-c4e915f25af3 | 肾脏 B | 191,551,038 | 101871e864820e10 |
| dc30c3ec-46d6-4cd8-8ec1-b544a3d0f503 | 脑白质（验证 A） | 45,331,995 | ce63028ca3670868 |
| 44882825-0da1-4547-b721-2c6105d4a9d1 | 扁桃体（验证 B） | 259,095,940 | 见 `DATA_MANIFEST` |

原始 H5AD 不入库（单文件 26–259 MB）。下载后请用上表 SHA-256 校验。

## 3. 流水线

### 3.1 单元测试（先跑）

```bash
python tests/test_rank_inversion.py      # 11 项，全部应通过
```

### 3.2 预处理

```bash
# 主分析：骨髓靶向 panel
BPLUS_TAGS=b3a5a10f,cd4c96bb python 01_prep_local.py

# 血液全转录组
BPLUS_TAGS=5b25a46f,3241c34f BPLUS_SUFFIX=blood_ python 01_prep_local.py

# 肾脏压力测试
BPLUS_TAGS=9df60c57,9ea768a2 BPLUS_SUFFIX=kidney_ python 01_prep_local.py

# 独立验证 A：脑白质（单一数据集，保留全部细胞）
BPLUS_TAGS=dc30c3ec BPLUS_SUFFIX=brain_ BPLUS_MAX_PER_DS=0 python 01_prep_local.py

# 独立验证 B：扁桃体（单一数据集，抽样上限 16,000）
BPLUS_TAGS=44882825 BPLUS_SUFFIX=tonsil_ BPLUS_MAX_PER_DS=16000 python 01_prep_local.py
```

环境变量：`BPLUS_TAGS`（数据集前缀）、`BPLUS_SUFFIX`（输出文件后缀）、`BPLUS_RES`（结果目录）、`BPLUS_BATCH_AXIS`（强制批次轴）、`BPLUS_MAX_PER_DS`（每数据集细胞上限，0 表示不限制）。

### 3.3 整合运行（每队列 30 次）

```bash
BPLUS_SUFFIX=<后缀> BPLUS_RES=~/research/bplus/results_<队列> python 02_integrate.py
```

- 支持断点续跑：已完成的 (tier, method, seed) 组合会跳过；
- 结果逐次追加写入 `runs.csv`；
- 实测耗时（RTX 4060）：t50 档每队列约 15–25 分钟，t100 档约 45–70 分钟；完整 30 次运行约 1–1.5 小时。

### 3.4 统计分析与审计

```bash
export BPLUS_RES=~/research/bplus/results_<队列>
export BPLUS_FIG=~/research/bplus/figures_<队列>
python 03_analyze.py          # 归一化、方差分解、图 2–4
python 05_upgrade_analysis.py # 临界权重、冠军/全排名余量、帕累托、图 5
python 07_kendall_audit.py    # Kendall W（并列修正 + 四类不确定性分解）
python 08_cilisi_diagnostic.py # 细胞类型分层 iLISI + 置换对照 + 邻域敏感性
python 09_scanvi_fairness.py  # scANVI 标签使用公平性
python 10_validation_verdict.py # 验证队列的 C1/C2/C3 判定
```

### 3.5 跨队列图

```bash
python 06_cross_cohort_figure.py   # 图 6
```

## 4. 随机性

- 种子固定为 `0, 1, 2`（`sc.settings.seed` 与 `scvi.settings.seed`）；
- Leiden 聚类使用固定 `random_state = 0`（见 `CODE_AUDIT.md` 第 7 项）；
- ComBat、Harmony、未整合基线在本实现下是确定性的，其种子间差异恒为 0；
- 所有 bootstrap 使用 `numpy.random.default_rng(0)`。

## 5. 产出文件

| 文件 | 内容 |
|---|---|
| `runs.csv` | 每次运行的原始五项指标 |
| `runs_normalised.csv` | min–max 归一化后的指标与综合分 |
| `variance_decomposition.csv` | 方法 / 种子 / 规模 / 残差 方差占比 |
| `kendall_audit.json` | W（并列修正）与四类不确定性 |
| `rank_inversion_audit.json` | 逐对临界权重、冠军轨迹、两类余量、帕累托集 |
| `cilisi_diagnostic.csv/json` | 细胞类型分层 iLISI、置换零分布、邻域敏感性 |
| `scanvi_fairness.json` | 指标分类与含/不含 scANVI 的排名 |
| `validation_verdict.json` | 验证队列 C1/C2/C3 判定 |
| `figures/fig2–fig6` | 全部图表（PNG + 矢量 PDF） |

## 6. 已知复现注意事项

1. **iLISI 的实现**：本研究的分层诊断与全局指标使用同一套中位数 Simpson 指数实现，k 默认 90；scikit-learn 版本变化可能影响近邻搜索的边界情形。
2. **Harmony 的随机状态**：`run_harmony` 使用默认固定随机状态，因此该方法在本实现中完全确定；其他实现若传入随机种子，结论中的种子方差会不同。
3. **Census SOMA 读取**：在部分网络环境下 `mirrors.json` 拉取会失败，可改用 `open_soma(census_version="latest")` 加重试，或直接用 S3 URI。
4. **带宽**：本机国际出口带宽波动较大（实测 15–290 KB/s），大文件建议使用分块并行下载。
