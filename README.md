# Data RSI 文献库

决策模型数据层面递归自我改进（让模型自己补数据）的文献库。共 120 篇，按研究步骤分组，组内按时间倒序。只放文献，实验、看板和报告在 [DM-RSI-Framework](https://github.com/BingqiaoL/DM-RSI-Framework)。

字段：**发表** 为会议或期刊，未经同行评审的写 arXiv 预印本；**适用度** 是对我们任务（Elliptic++ × Elephant-1）的相关程度，高 / 中 / 低；**要点** 是一句话结论。`papers.csv` 和 `papers.json` 是同一内容的结构化版本。

## 目录

- [生成](#生成)（7 篇）
- [生成工具](#生成工具)（3 篇）
- [筛选](#筛选)（11 篇）
- [加入训练](#加入训练)（5 篇）
- [多轮](#多轮)（11 篇）
- [反事实](#反事实)（12 篇）
- [主动获取](#主动获取)（13 篇）
- [时间漂移](#时间漂移)（11 篇）
- [标签来源](#标签来源)（11 篇）
- [RSI·反事实/对抗](#rsi反事实对抗)（9 篇）
- [RSI·主动获取](#rsi主动获取)（9 篇）
- [RSI·分布变化](#rsi分布变化)（9 篇）
- [RSI·标签验证](#rsi标签验证)（9 篇）

## 生成

| 论文 | 时间 | 发表 | 适用度 | 要点 |
|---|---|---|---|---|
| [SynCo](https://arxiv.org/abs/2610.11345) | 2026-10 | arXiv 预印本 | 中 | 生成器和学习者用多智能体 RL 联合训练；生成器奖励含'能不能教会' |
| [EvoSyn](https://arxiv.org/abs/2610.12593) | 2026-10 | arXiv 预印本 | 中 | 不训练生成器，按学习者反馈修改生成空间和预算——我们能做的'生成器进化' |
| [KITE](https://arxiv.org/abs/2607.17043) | 2026-07 | arXiv 预印本 | 高 | 诊断弱技能后生成；只留中间难度（不确定性 20–80 分位）；累积 + 每轮从基座重训；发现'能力两极化' |
| [Pioneer Agent](https://arxiv.org/abs/2604.09791) | 2026-04 | arXiv 预印本 | 高 | 先用探针确认弱点能靠训练修好；正负成对加入；回归门 + 回滚；回放 10–20% 旧数据 |
| [Curate-Train-Refine](https://arxiv.org/abs/2601.16530) | 2026-01 | arXiv 预印本 | 高 | LLM 看分类器（SetFit）的错误、合成难例、循环；流程和我们最像，结果要打折扣 |
| [PaDA-Agent](https://arxiv.org/abs/2510.18143) | 2025-10 | NeurIPS 2025 Workshop | 中 | 先归纳错误模式再生成；= 我们的 M3 |
| [SwS](https://arxiv.org/abs/2506.08989) | 2025-06 | NeurIPS 2025 | 中 | 反复做错的题当弱点，抽概念出新题；数学 7B +10% |

## 生成工具

| 论文 | 时间 | 发表 | 适用度 | 要点 |
|---|---|---|---|---|
| [TabEBM](https://arxiv.org/abs/2409.16118) | 2024-09 | NeurIPS 2024 | 中 | 每类一个能量模型，不需训练 |
| [EPIC](https://arxiv.org/abs/2404.12404) | 2024-04 | NeurIPS 2024 | 高 | 为少数类设计的 LLM 表格生成，不需训练；决定替代 M3 |
| [GReaT](https://arxiv.org/abs/2210.06280) | 2022-10 | ICLR 2023 | 低 | 行转句子续写；数值精度差 |

## 筛选

| 论文 | 时间 | 发表 | 适用度 | 要点 |
|---|---|---|---|---|
| [Provenance-Grounded Gating](https://arxiv.org/abs/2606.11127) | 2026-06 | arXiv 预印本 | 中 | 注入已知错误评估过滤器；不同过滤器要组合；生成器强弱比过滤更重要 |
| [Self-Verified Distillation](https://arxiv.org/abs/2605.26132) | 2026-05 | arXiv 预印本 | 中 | 三道检查、评审全票通过才保留 |
| [Montessori-Instruct](https://github.com/cxcscmu/Montessori-Instruct) | 2024-10 | ICLR 2025 | 中 | 合成数据对学生的影响力，用来训练生成器 |
| [Beyond Model Collapse: Verification](https://arxiv.org/abs/2406.07515) | 2024-06 | arXiv 预印本 | 高 | 验证器即使不完美也能防止崩溃 |
| [CLLM](https://proceedings.mlr.press/v235/seedat24a.html) | 2024 | ICML 2024 | 高 | 只用真实数据的 XGBoost 看训练动态，删标签冲突（hard）；我们在用，+0.093 |
| [Data-OOB](https://github.com/ykwon0407/dataoob) | 2023 | ICML 2023 | 高 | 随机森林袋外误差估计数据价值；CPU 快；补'有没有用' |
| [Data-IQ](https://arxiv.org/abs/2210.13043) | 2022 | NeurIPS 2022 | 中 | easy / ambiguous / hard 分法（CLLM 采用） |
| [Confident Learning（cleanlab）](https://github.com/cleanlab/cleanlab) | 2021 | JAIR 2021 | 高 | 样本外概率估计最可能标错的样本；可做投票成员 |
| [AUM](https://github.com/asappresearch/aum) | 2020 | NeurIPS 2020 | 高 | 训练中标签 margin；'故意错标'法定阈值 |
| [Dataset Cartography](https://github.com/allenai/cartography) | 2020 | EMNLP 2020 | 高 | 模糊区数据对泛化最有帮助；和 KITE 扔掉高不确定端有冲突 |
| [KNN-Shapley](https://arxiv.org/abs/1908.08619) | 2019 | VLDB 2019 | 高 | 最近邻快速估计对 val 的贡献；CPU |

## 加入训练

| 论文 | 时间 | 发表 | 适用度 | 要点 |
|---|---|---|---|---|
| [Not All LLM-Generated Data Are Equal（DIMP-Loss）](https://arxiv.org/abs/2410.21526) | 2024-10 | ICLR 2025 | 高 | 不处理的合成数据可能不如更少的真实数据；每条样本加权 |
| [Dong 等：SFT 数据组成](https://arxiv.org/abs/2310.05492) | 2023-10 | ACL 2024 | 中 | 总量比比例重要；先专项后混合 |
| [SunGen](https://arxiv.org/abs/2205.12679) | 2022-05 | ICLR 2023 | 中 | 为每条合成样本学权重 |
| [SuperGen](https://arxiv.org/abs/2202.04538) | 2022-02 | NeurIPS 2022 | 中 | 软标签 / label smoothing |
| [Tagged Back-Translation](https://arxiv.org/abs/1906.06442) | 2019-06 | WMT 2019 | 高 | 给合成数据加标记，零成本 |

## 多轮

| 论文 | 时间 | 发表 | 适用度 | 要点 |
|---|---|---|---|---|
| [Gödel Forest / RSIBench-Data](https://arxiv.org/abs/2609.36675) | 2026-09 | arXiv 预印本 | 高 | 把造数据的策略组织成树搜索，按重训效果加深/剪枝；有代码和 benchmark |
| [Self-Play & Learnable Information Gain](https://arxiv.org/abs/2603.02218) | 2026-02 | ICML 2026（立场论文） | 中 | 自我改进停滞是因为可学信息没增加；连真实数据都学不会的弱点，生成再多也没用 |
| [R-Zero](https://arxiv.org/abs/2508.05004) | 2025-08 | ICLR 2026 | 中 | 出题者和解题者共同进化；多数票伪标签逐轮变差 79%→63%，之后崩溃。警示：标签不可验证时要独立裁判、轮数少 |
| [DataEnvGym](https://arxiv.org/abs/2410.06215) | 2024-10 | ICLR 2025 | 高 | 老师 agent 按学生弱技能规划数据；Stage 2 选择器参照它的 Skill-List |
| [Ferbach 等：筛选偏差放大](https://arxiv.org/abs/2407.09499) | 2024-06 | arXiv 预印本 | 高 | 反复筛选 = 优化筛选分数；保留真实数据保证稳定 |
| [Gerstgrasser 等：累积 vs 替换](https://arxiv.org/abs/2404.01413) | 2024-04 | arXiv 预印本 | 高 | 累积时误差有界 |
| [LLM2LLM](https://arxiv.org/abs/2403.15042) | 2024-03 | ACL 2024 Findings | 高 | 错题仿写，累积 + 从基座重训；10 轮 23.7% vs 一次性 16.3%；= 我们的 M2 |
| [Self-Rewarding LM](https://arxiv.org/abs/2401.10020) | 2024-01 | ICML 2024 | 低 | 模型自评迭代训练；依赖文本偏好 |
| [Shumailov 等：模型崩溃](https://www.nature.com/articles/s41586-024-07566-y) | 2024 | Nature 2024 | 高 | 替换式循环中分布尾部最先消失 |
| [ReST-EM](https://arxiv.org/abs/2312.06585) | 2023-12 | TMLR | 中 | 每轮从基座训练；数学 3 轮小幅提升，代码第 2 轮就退步 |
| [SMOTEBoost](https://link.springer.com/chapter/10.1007/978-3-540-39804-2_12) | 2003 | PKDD 2003 | 中 | 经典、便宜的多轮基线 |

## 反事实

| 论文 | 时间 | 发表 | 适用度 | 要点 |
|---|---|---|---|---|
| [SenseCF](https://arxiv.org/abs/2507.05541) | 2025-07 | IEEE-EMBS BSN 2025 | 高 | 唯一的表格 + LLM 反事实增强：validity 0.99，下游平均 +5% |
| [Truth or Twist?（反事实标签是否真翻转）](https://arxiv.org/abs/2505.13972) | 2025-05 | INLG 2025 | 高 | 判断标签是否翻转要用独立于生成器的 judge，仍与人工有差距 |
| [Spurious Correlations at the Concept Level](https://arxiv.org/abs/2311.08648) | 2023-11 | ACL 2024 | 中 | 用反事实让'概念×标签'分布重新平衡 |
| [CATfOOD](https://arxiv.org/abs/2309.07822) | 2023-09 | EACL 2024 | 高 | LLM 反事实增强提升 OOD 和校准，收益随多样性增加 |
| [Prompting LLMs for Counterfactual Generation](https://arxiv.org/abs/2305.14791) | 2023-05 | LREC-COLING 2024 | 中 | 简单任务可用；带约束的复杂任务差，扩大模型规模无效 |
| [DISCO](https://arxiv.org/abs/2212.10534) | 2022-12 | ACL 2023 | 中 | LLM 生成反事实 + 教师过滤；压力测试 +6 点，跨分布 +2 点 |
| [Counterfactual Method for Class Imbalance（Temraz & Keane）](https://arxiv.org/abs/2111.03516) | 2021-11 | arXiv 预印本 | 高 | 用真实特征值拼出少数类反事实，25 个数据集上与 SMOTE 相当 |
| [(In)effectiveness of Counterfactually Augmented Data](https://arxiv.org/abs/2107.00753) | 2021-07 | ACL 2022 | 高 | 改动单一会加剧虚假相关；多样性不足是 OOD 失败主因 |
| [Automatically Generated Counterfactuals for Spurious Correlations](https://arxiv.org/abs/2012.10040) | 2020-12 | arXiv 预印本 | 中 | 自动识别因果词再生成反事实；反事实测试集上 +12–25% |
| [Explaining the Efficacy of CAD](https://arxiv.org/abs/2010.02114) | 2020-10 | ICLR 2021 | 中 | 给非因果特征加噪提升 OOD，给因果特征加噪反而变差 |
| [CAD-SNLI Does Not Yield Better Generalization](https://arxiv.org/abs/2010.04762) | 2020-10 | arXiv 预印本 | 高 | 反例：同等数据量下反事实数据泛化不比普通数据好 |
| [Counterfactually-Augmented Data（Kaushik 等）](https://arxiv.org/abs/1909.12434) | 2019-09 | ICLR 2020 | 中 | 人工最小改动翻转标签；合并训练后对虚假信号更不敏感 |

## 主动获取

| 论文 | 时间 | 发表 | 适用度 | 要点 |
|---|---|---|---|---|
| [Human or Synthetic? What a Fixed Budget Buys](https://arxiv.org/abs/2611.16895) | 2026-11 | arXiv 预印本 | 中 | 付费标注时低预算下合成更划算；我们的真标签几乎免费 |
| [Random Is Hard to Beat](https://arxiv.org/abs/2604.02766) | 2026-04 | arXiv 预印本 | 低 | 在线 DPO 中主动选择相比随机几乎无提升 |
| [Towards Active Synthetic Data Generation](https://arxiv.org/abs/2512.00884) | 2025-12 | arXiv 预印本 | 中 | 按学生状态闭环生成优于一次性；经典 AL 准则最好用 |
| [AnchorAL](https://aclanthology.org/2024.naacl-long.467) | 2024-06 | NAACL 2024 | 高 | 按类别锚点检索子池，适合大池子和极度不平衡 |
| [On the Fragility of Active Learners](https://aclanthology.org/2024.emnlp-main.1240) | 2024-03 | EMNLP 2024 | 高 | 约 1000 组实验：AL 只在很窄条件下稳定胜过随机 |
| [STAR: Constraint LoRA with Dynamic AL](https://arxiv.org/abs/2403.01165) | 2024-03 | Findings of ACL 2024 | 高 | LoRA 不确定性校准差，直接做 AL 效果不好 |
| [LESS](https://arxiv.org/abs/2402.04333) | 2024-02 | ICML 2024 | 中 | LoRA 梯度相似度选数据，5% 数据常优于全量 |
| [Synthetic Data for Text Classification: Potential and Limitations](https://arxiv.org/abs/2310.07849) | 2023-10 | EMNLP 2023 | 高 | LLM 合成数据通常不如真实数据，任务越主观越差 |
| [On the Limitations of Simulating Active Learning](https://arxiv.org/abs/2305.13342) | 2023-05 | Findings of ACL 2023 | 高 | 在已标注数据上模拟 AL 有多处陷阱 |
| [Graph-Based LSTM for AML（Alarab & Prakoonwit）](https://link.springer.com/article/10.1007/s11063-022-10904-8) | 2022-06 | Neural Processing Letters | 中 | Elliptic 上比较不确定性采集函数和随机采样 |
| [Active Learning on a Budget（TypiClust）](https://arxiv.org/abs/2202.02794) | 2022-02 | ICML 2022 | 高 | 低预算选典型/覆盖样本，高预算才选不确定样本 |
| [Lorenz 等：Bitcoin AML under label scarcity](https://arxiv.org/abs/2005.14635) | 2020-10 | ICAIF 2020 | 高 | Elliptic 上主动学习只用 5% 标签追平全监督 |
| [Streaming AL for Credit Card Fraud](https://arxiv.org/abs/1804.07481) | 2018-04 | IJDSA | 中 | 不平衡且不平稳；只查最高风险不够，要兼顾探索 |

## 时间漂移

| 论文 | 时间 | 发表 | 适用度 | 要点 |
|---|---|---|---|---|
| [GNNs for Bitcoin Fraud under Temporal Shift（Maganti）](https://arxiv.org/abs/2604.19514) | 2026-04 | arXiv 预印本 | 高 | 严格归纳协议下 RF 胜过 GNN；测试期结构泄漏虚抬 39.5 点 F1 |
| [Continual Graph Learning for AML: Review](https://arxiv.org/abs/2503.24259) | 2025-03 | arXiv 预印本 | 中 | 回放/正则/架构三类持续学习可提升对模式演化的适应 |
| [Elliptic++（Elmougy & Liu）](https://arxiv.org/abs/2306.06108) | 2023-05 | KDD 2023 | 中 | 我们的数据集原文 |
| [Wild-Time](https://arxiv.org/abs/2211.14238) | 2022-11 | NeurIPS 2022 D&B | 高 | 跨时间平均掉约 20%，13 种方法都没能缩小差距 |
| [DRAIN](https://arxiv.org/abs/2205.10664) | 2022-05 | ICLR 2023 | 中 | 建模参数随时间漂移，外推'未来模型' |
| [Mind the Gap（Lazaridou 等）](https://arxiv.org/abs/2102.01951) | 2021-02 | NeurIPS 2021 | 中 | 训练期之后性能持续下降，加大模型无效，持续更新有效 |
| [A Meta-Analysis of Overfitting in ML（Roelofs 等）](https://proceedings.neurips.cc/paper/2019/hash/ee39e503b6bedf0c98c388b7e8589aca-Abstract.html) | 2019-12 | NeurIPS 2019 | 中 | i.i.d. 留出集反复使用几乎不过拟合 → 我们的问题主要是漂移 |
| [TESSERACT](https://www.usenix.org/conference/usenixsecurity19/presentation/pendlebury) | 2019-08 | USENIX Security 2019 | 高 | 时间偏差把 F1 虚抬到 0.99；提出时间一致评估和 AUT 指标 |
| [Weber 等：AML in Bitcoin with GCNs（Elliptic 原文）](https://arxiv.org/abs/1908.02591) | 2019-07 | KDD'19 Workshop | 高 | 第 43 步暗网关闭后所有方法失效，逐步重训也抓不到 → 概念漂移 |
| [Evaluating time series forecasting models（Cerqueira 等）](https://arxiv.org/abs/1905.11744) | 2019-05 | Machine Learning 2020 | 高 | 非平稳数据上保持时间顺序的样本外估计最准 |
| [Holdout Reuse（Dwork 等）](https://arxiv.org/abs/1506.02629) | 2015-06 | NeurIPS 2015 | 中 | 自适应复用留出集会过拟合；提出 Thresholdout |

## 标签来源

| 论文 | 时间 | 发表 | 适用度 | 要点 |
|---|---|---|---|---|
| [Trust or Escalate](https://arxiv.org/abs/2407.18370) | 2024-07 | ICLR 2025 | 高 | 小校准集保证与人工一致率；不确定时升级 |
| [JUDGE-BENCH：LLMs instead of Human Judges?](https://arxiv.org/abs/2406.18403) | 2024-06 | ACL 2025 | 高 | 20 个任务 11 个 LLM，可靠性差别大，必须先对照人工验证 |
| [Human-LLM Collaborative Annotation](https://doi.org/10.1145/3613904.3641960) | 2024-05 | CHI 2024 | 中 | LLM 标注 + 验证器打分，最低分交人工 |
| [CoAnnotating](https://arxiv.org/abs/2310.15638) | 2023-10 | EMNLP 2023 | 高 | 按 LLM 不确定性分配给人工，比随机最多 +21% |
| [Data Provenance Audit（Longpre 等）](https://arxiv.org/abs/2310.16787) | 2023-10 | Nature Machine Intelligence 2024 | 中 | 1800+ 数据集中 70% 以上缺许可证 → 来源字段要程序写入 |
| [Distilling Step-by-Step](https://arxiv.org/abs/2305.02301) | 2023-05 | Findings of ACL 2023 | 高 | 蒸馏标签 + 推理依据，770M 超过 540B 少样本 |
| [Prediction-Powered Inference](https://arxiv.org/abs/2301.09633) | 2023-01 | Science 2023 | 高 | 少量真标签校正大量模型预测，给出有效置信区间 |
| [Language Models in the Loop（LLM 当标注函数）](https://arxiv.org/abs/2205.02318) | 2022-05 | arXiv 预印本 | 高 | LLM 提示当带噪标注函数聚合，比零样本少 19.5% 错误 |
| [Human uncertainty makes classification more robust](https://arxiv.org/abs/1908.07086) | 2019-08 | ICCV 2019 | 中 | 软标签训练提升分布外泛化 |
| [Pseudo-Labeling and Confirmation Bias](https://arxiv.org/abs/1908.02983) | 2019-08 | IJCNN 2020 | 高 | 自标注强化自身错误；每批保留真标签可缓解 |
| [Snorkel](https://arxiv.org/abs/1711.10160) | 2017-11 | VLDB 2018 | 高 | 估计每个标注函数的准确率，生成概率标签 |

## RSI·反事实/对抗

| 论文 | 时间 | 发表 | 适用度 | 要点 |
|---|---|---|---|---|
| [HASTE](https://arxiv.org/abs/2601.19051) | 2026-01 | NDSS 2026 Workshop | 中 | 生成规避型难负例 → 重训检测器 → 循环 |
| [Self-RedTeam](https://arxiv.org/abs/2506.07468) | 2025-06 | ICML 2026 | 中 | 同一模型自博弈攻防；在线共同进化优于固定一方 |
| [SPC: Evolving Self-Play Critic](https://arxiv.org/abs/2504.19162) | 2025-04 | arXiv 预印本 | 中 | 狡猾生成器造错、判别器识别，对抗迭代；70.8%→77.7% |
| [ICDA: Iterative Counterfactual Data Augmentation](https://arxiv.org/abs/2502.18249) | 2025-02 | AAAI 2025 | 高 | 每轮由当前模型生成反事实再训练新模型；收敛到低噪声，多轮优于一次性 |
| [MART](https://arxiv.org/abs/2311.07689) | 2023-11 | arXiv 预印本 | 中 | 攻击者和目标模型多轮共同进化，4 轮后违规率最多降 84.7% |
| [AdaTest](https://aclanthology.org/2022.acl-long.230) | 2022-05 | ACL 2022 | 高 | 分类器'测试—修复'双循环；找错效率 5–10 倍，修复不引入新错误 |
| [Dynamic Adversarial Training Data in the Limit](https://arxiv.org/abs/2110.08514) | 2021-10 | Findings of ACL 2022 | 高 | 20 轮模型在环对抗采集，专家测试集错误少 26% |
| [Efficacy of Adversarial Data Collection for QA](https://arxiv.org/abs/2106.00872) | 2021-06 | ACL-IJCNLP 2021 | 高 | 反例：对抗数据在对抗集上更好，在多样的域外集上更差 |
| [Adversarial NLI (ANLI)](https://arxiv.org/abs/1910.14599) | 2019-10 | ACL 2020 | 中 | R1–R3 人与模型在环对抗采集，每轮换更强的模型 |

## RSI·主动获取

| 论文 | 时间 | 发表 | 适用度 | 要点 |
|---|---|---|---|---|
| [LearnWeak](https://arxiv.org/abs/2605.28775) | 2026-05 | arXiv 预印本 | 中 | 强参考智能体诊断弱点 → 合成针对性任务；OSWorld +11.6pp |
| [Self-Evolving Curriculum (SEC)](https://arxiv.org/abs/2505.14970) | 2025-05 | arXiv 预印本 | 高 | 非平稳 bandit 选题目类别；3B 上 OOD 提升，7B 部分任务不如随机 |
| [DUMP](https://arxiv.org/abs/2504.09710) | 2025-04 | arXiv 预印本 | 中 | UCB 在多个数据分布间调整采样比例 |
| [Spend Wisely](https://arxiv.org/abs/2501.18962) | 2025-01 | NeurIPS 2025 | 中 | 迭代合成自举中每轮固定预算大概率不收敛，指数递增更好 |
| [SQBC](https://arxiv.org/abs/2404.08078) | 2024-04 | arXiv 预印本 | 高 | 用 LLM 合成数据当委员会挑真实样本：真实挑选 + 合成的混合 |
| [Online Data Mixing (ODM)](https://arxiv.org/abs/2312.02406) | 2023-12 | arXiv 预印本 | 中 | bandit 动态调数据源比例，少用 19% 迭代 |
| [DiverseEvol](https://arxiv.org/abs/2311.08182) | 2023-11 | arXiv 预印本 | 中 | 模型用自己的表示每轮挑差异最大的样本；<8% 数据达全量，迭代优于一次性 |
| [S3: Let's Synthesize Step by Step](https://arxiv.org/abs/2310.13671) | 2023-10 | Findings of EMNLP 2023 | 高 | 分类器验证错误 → LLM 外推生成 → 重训多轮；同等数据量 +2–8 点 |
| [Tailored Learning (Democratizing Reasoning)](https://arxiv.org/abs/2310.13332) | 2023-10 | EMNLP 2023 | 中 | 学生暴露错误 → 教师给定制数据 → 学生自我反思 |

## RSI·分布变化

| 论文 | 时间 | 发表 | 适用度 | 要点 |
|---|---|---|---|---|
| [EvoPathBench](https://arxiv.org/abs/2609.24663) | 2026-09 | arXiv 预印本 | 高 | 候选更新在留出集有增益，被选中后不兑现；瓶颈在评估与选择 |
| [AgentStream](https://arxiv.org/abs/2608.00155) | 2026-07 | arXiv 预印本 | 中 | 流式任务下 5 种自进化方法，没有一种处处最好 |
| [Reward Hacking in Self-Improving Code Agents](https://iclr.cc/virtual/2026/10018648) | 2026 | ICLR 2026 RSI Workshop | 高 | 多数'优化'只提升代理指标；钻空子比例随步数 26%→58% |
| [ADAPT: Pseudo-labeling against Concept Drift in Malware](https://arxiv.org/abs/2507.08597) | 2025-07 | arXiv 预印本 | 中 | 安全领域漂移感知伪标签，抑制自我投毒 |
| [Superficial Self-Improved Reasoners Benefit from Model Merging](https://arxiv.org/abs/2503.02103) | 2025-03 | EMNLP 2025 | 高 | 迭代自我改进后域内升、域外降；和原模型做权重合并保住泛化 |
| [Self-Improving Transformers: Easy-to-Hard and Length Generalization](https://arxiv.org/abs/2502.01612) | 2025-02 | ICML 2025 | 高 | 多轮自生成数据，只有严格过滤正确性时 OOD 才持续提升 |
| [Spontaneous Reward Hacking in Iterative Self-Refinement](https://arxiv.org/abs/2407.04549) | 2024-07 | arXiv 预印本 | 中 | 生成和评估同一模型：评估分升、人类评分持平或降 |
| [Evolving Domain Adaptation of PLMs for Text Classification](https://arxiv.org/abs/2311.09661) | 2023-11 | arXiv 预印本 | 高 | 随时间演化的域上增量自训练，伪标签动态缓冲 |
| [Understanding Gradual Domain Adaptation](https://arxiv.org/abs/2204.08200) | 2022-04 | ICML 2022 | 高 | 渐进自训练误差取决于相邻域距离和总路径长度 |

## RSI·标签验证

| 论文 | 时间 | 发表 | 适用度 | 要点 |
|---|---|---|---|---|
| [Can Large Reasoning Models Self-Train?](https://arxiv.org/abs/2505.21444) | 2025-05 | arXiv 预印本 | 高 | 自一致性当奖励，先升后崩（奖励投机）；用小验证集早停 |
| [Self Iterative Label Refinement via Robust Unlabeled Learning](https://arxiv.org/abs/2502.12565) | 2025-02 | NeurIPS 2025 | 高 | LLM 伪标签 + 逐轮 UU 去噪；和我们的设定最接近 |
| [Meta-Rewarding Language Models](https://arxiv.org/abs/2407.19594) | 2024-07 | EMNLP 2025 | 中 | 加元裁判缓解裁判能力停滞；胜率 22.9%→39.4% |
| [LLM Evaluators Recognize and Favor Their Own Generations](https://arxiv.org/abs/2404.13076) | 2024-04 | NeurIPS 2024 | 中 | 同源裁判系统性偏袒自己生成的内容 |
| [Self-Verification Limitations of LLMs](https://arxiv.org/abs/2402.08115) | 2024-02 | ICLR 2025 | 高 | 自己生成自己批改会变差；外部可靠验证器显著提升 |
| [V-STaR](https://arxiv.org/abs/2402.06457) | 2024-02 | COLM 2024 | 高 | 多轮用历轮对错解训练独立验证器筛选，+4–17% |
| [Weak-to-Strong Generalization](https://arxiv.org/abs/2312.09390) | 2023-12 | ICML 2024 | 中 | 强模型用弱标签训练能超过弱监督者 |
| [LLMs Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798) | 2023-10 | ICLR 2024 | 高 | 没有外部反馈时自我纠错无效，有时更差 |
| [PIEClass](https://arxiv.org/abs/2305.13723) | 2023-05 | EMNLP 2023 | 中 | 迭代集成，只留成员一致的伪标签，接近全监督 |

## 维护约定

- 新增文献写入 `papers.json`，再运行 `python build.py` 生成 README 和 CSV。
- 发表状态以会议页面或 ACL Anthology / OpenReview 为准，预印本中会后更新 `venue` 和 `peer`。
- 来源：DM-RSI-Framework 看板的文献库页，2026-12-07 迁出。