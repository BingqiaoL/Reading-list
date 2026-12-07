# 股票市场 RSI + Trading 论文分层调研

2026-12-07

只收股票市场上带自我改进回路、且发表在 AI 顶会的论文，按 Model / Memory / Harness / Data 四层分组，每层内按引用数从高到低排列。

## 收录标准与分层口径

三条收录标准同时满足才收：

1. **股票市场**：实验在美股、A 股、港股等股票市场上做。只在 crypto 或外汇上做的不收；股票和 crypto 都做的收，并注明。
2. **有自我改进回路**：系统用市场或回测反馈自动修改自身的某个部分。只是一次性生成因子、或固定流程的多 agent 系统不收。
3. **AI 顶会**：NeurIPS、ICML、ICLR、AAAI、IJCAI、KDD、ACL、EMNLP、NAACL、WWW、SIGIR、CIKM、WSDM、ICDE、VLDB、AAMAS、COLM。会议归属以 OpenReview、会议论文集页面、DBLP 或 ACL Anthology 为准，arXiv 评论栏的自述只作参考。只有 arXiv 预印本的放到「未能收录」一节，不进主表。

分层按**反馈回路修改的对象**判定，一篇论文只给一个主层级：

| 层级 | 被修改的对象 | 底座 LLM 权重 |
|---|---|---|
| Model | LLM 权重，或随经验重训的决策模型参数 | 更新 |
| Memory | 跨轮次保留的经验库，后续决策检索或依赖它 | 冻结 |
| Harness | 提示词、工作流、工具、搜索与预算控制器、策略代码 | 冻结 |
| Data | 因子、信号、特征的集合 | 冻结 |

引用数取自 Semantic Scholar 或 Google Scholar，标注查询日期。2025 年下半年之后的论文引用数普遍很低，层内排序时引用数相同按年份倒序。引用数反映的是时间和曝光，不是质量。

论文里的数字只按原文转述，并注明是回测还是实盘。方法亮点、实验方法和发现都基于论文页面和正文，未通读全文的在条目中注明。

## Model 层：用市场反馈训练权重

股票市场上在顶会发表、用回测或收益反馈训练 LLM 权重的论文只有 5 篇，全部是单代训练，没有一篇做多代对比。另有 2 篇非 LLM 的经典方法作参照。

| 论文 | 年份 · 会议 | 作者 | 引用 | 方法亮点 | 实验方法 | 发现 |
|---|---|---|---|---|---|---|
| [SEP](https://arxiv.org/abs/2402.03659) | 2024 · WWW 2024 | Koa, Ma, Ng, Chua（NUS） | 165 | 自反思生成对历史股价变动的解释，正确与错误的解释构成 SFT 数据和奖励模型，再用 PPO 更新 Vicuna-7B | 55 只美股，推文 2020–2022；基线 GRU+Att、GPT-3.5、FinGPT；指标准确率、MCC、Sharpe | 信息充足样本上准确率 54.35、MCC 0.099，对 FinGPT 的 51.56、0.038；组合 Sharpe 1.15。只有回测，未报成本 |
| [FLAG-Trader](https://aclanthology.org/2025.findings-acl.716) | 2025 · Findings of ACL 2025 | Xiong, Deng, Wang 等 13 人 | 47 | 135M 小 LLM 当策略网络，只训练顶层，PPO 奖励是 Sharpe 的变化量 | 5 只美股加 BTC，测试 2020-10 至 2021-05；基线 Buy&Hold、GPT-4、o1-preview | MSFT 累计收益 20.1%、Sharpe 1.37，对 Buy&Hold 15.3%、1.04；主张小模型加 RL 胜过大闭源模型。成本和种子未写 |
| [AlphaAgentEvo](https://iclr.cc/virtual/2026/poster/10007685) | 2026 · ICLR 2026 | Tang, Yin, Chen 等 8 人（中山大学） | n/a | 多轮 GRPO 训练 Qwen3-4B 做因子进化：从种子因子出发多轮调用回测工具，奖励分层（工具合法、与种子一致、新颖、性能、连续改进） | 自建 AlphaEvo500，沪深 300 与中证 500；训练只用 2023 数据，在 2023 熊市、2024 牛市、2025 上半年评测；基线 GP、GEPA、GPT-5-mini、DeepSeek-R1 | 沪深 300 pass@3 0.97，对 GEPA（GPT-5-mini）0.87；多因子组合 2024-01 至 2025-11 IR 2.44。代码 TBD，成本率未写 |
| [AlphaQuanter](https://aclanthology.org/2026.findings-acl.456/) | 2026 · Findings of ACL 2026 | Deng, Yan, Yu, Wang | n/a | 单 agent 编排数据、新闻、技术工具后出买卖持有，GRPO 训练 Qwen2.5-3B/7B，奖励含平滑后 7 日收益、格式和工具调用次数约束 | 5 只美股大盘股单资产；训练 2022-09 至 2024-03，测试 2025 上半年；基线 FinMem、TradingAgents、FinRL；费率 0.1%，3 种子均值 | 7B 平均年化 34.9%、Sharpe 0.65，对 TradingAgents（GPT-4o）16.5%、0.50；作者自注只测 6 个月，滚动窗口 Sharpe 仅 0.26 |
| [Alpha-R1](https://arxiv.org/abs/2512.23515) | 2025 · NeurIPS 2026 Workshop on SLMs for Agentic Systems | Jiang, Zhao, Sun 等 9 人（FinStep） | 11 | GRPO 训练 Qwen3-8B 按市场状态筛选因子子集，奖励是选出因子组合的已实现超额收益，减去结构惩罚并按裁判一致性调整 | 82 个 Alpha101 衍生因子；训练 2024 下半年，测试 2025 上半年，沪深 300 域内、中证 1000 零样本；费率双边 0.1%，5 次运行 | 沪深 300 Sharpe 1.62，中证 1000 零样本 Sharpe 4.03。workshop 摘要与 arXiv 版实验设置不同，引用时需指明版本 |
| [Structuring News, Shaping Alpha](https://neurips.cc/virtual/2025/132539) | 2025 · NeurIPS 2025 Workshop on Generative AI in Finance | Zhang, Wang, Kong, Shang | n/a | PPO 微调新闻事件分类 LLM，奖励是分类特征对收益的 IC，不用人工标注 | A 股；细节只读到摘要，PDF 未能打开 | 作者称 RL 后的分类特征 IC 有意义，优于只用提示的旗舰模型。无具体数字 |

非 LLM 参照（生成器或策略网络由奖励训练）：[FinRL](https://arxiv.org/abs/2011.09607)（2020，NeurIPS 2020 Deep Reinforcement Learning Workshop，Liu 等，引用 114）是股票 DRL 的标准库，Dow-30 上 TD3 年化 21.4%、Sharpe 1.38；[AlphaForge](https://arxiv.org/abs/2406.18394)（AAAI 2025，Shi 等，引用 73）和 [AlphaSAGE](https://iclr.cc/virtual/2026/poster/10006456)（ICLR 2026，Chen 等）用神经生成器加回测奖励挖因子，归入 Data 层表格。

这一层的共同模式：底座都是 8B 以下的开源小模型；奖励直接来自回测收益或 IC；测试期多为 6 个月；每篇都只训练一代，然后和冻结的大模型比。

## Memory 层：经验库驱动，底座冻结

这是引用最高的一层：FinCon 和 FinMem 都在 400 以上。机制都是把交易结果写成反思或信念存起来，下次决策时检索；没有一篇把记忆蒸馏进模型参数。

| 论文 | 年份 · 会议 | 作者 | 引用 | 方法亮点 | 实验方法 | 发现 |
|---|---|---|---|---|---|---|
| [FinCon](https://proceedings.neurips.cc/paper/2024/hash/f7ae4fe91d96f50abc2211f09b6a7e49-Abstract-Conference.html) | 2024 · NeurIPS 2024 | Yu, Yao, Li 等 18 人（Stevens、The-FinAI） | 476 | 经理—分析师层级；每个训练回合后比较 PnL，风控模块从持续盈亏的交易中提炼概念，用"文本梯度"改写经理的投资信念并只推送给相关分析师；回合内 CVaR 触发风险警报 | 8 只美股加 2 个三股组合；训练 2022-01 至 2022-10，测试 2022-10 至 2023-06；基线 A2C、PPO、FinGPT、FinMem、FinAgent、Markowitz；5 次取中位数 | TSLA 累计 82.9%、Sharpe 1.97；组合 1 累计 113.8%、Sharpe 3.27，对 Markowitz 12.6%。去掉信念更新后 GOOG 变为 -11.9%。只有回测，未提成本。也可视为 Harness 层（改写提示） |
| [FinMem](https://iclr.cc/virtual/2024/22156) | 2023 · ICLR 2024 Workshop on Large Language Models for Agents | Yu, Li, Chen 等 9 人（Stevens） | 409 | 分层记忆（日新闻、季报、年报，各有衰减率）按近因、相关、重要性打分检索；训练期用价格标签写入反思；三种风险性格按近期收益切换 | TSLA、NFLX、AMZN、MSFT、COIN；训练 2021-08 至 2022-10，测试 2022-10 至 2023-04；基线 Buy&Hold、PPO、DQN、A2C、Generative Agents、FinGPT；5 次均值 | TSLA 累计 61.8%、Sharpe 2.68，对 Buy&Hold -18.6%。报告的是三种性格里在测试期表现最好的那个。workshop 论文，期刊版发在 IEEE TBD |
| [HedgeAgents](https://arxiv.org/abs/2502.13165) | 2025 · WWW 2025 Companion | Li, Zeng, Xing, Xu, Xu（华南理工） | 64 | 基金经理 agent 协调各资产类别的对冲专家；三类记忆（市场信息、投资反思、经验分享会议提炼的通用经验），检索 5 条相似案例 | 道指成分股加比特币和外汇；2015–2020 训练，2021–2023 测试；基线 DeepTrader、AlphaMix+、FinGPT、FinMem、FinAgent | 年化 71.6%、Sharpe 2.41、最大回撤 14.2%，对 FinAgent 年化 53.5%。消融表里回撤写 8.68%，前后不一致。Companion 卷，非 |
| [QuantAgents](https://aclanthology.org/2025.findings-emnlp.945/) | 2025 · Findings of EMNLP 2025 | Li, Zeng, Xing, Xu, Xu（同 HedgeAgents 团队） | 26 | 四个 agent 开周会和风险会；三个记忆库（市场、策略、报告）用反思和模拟交易结果更新；奖励混合真实收益和模拟盘结果，但没有可训练参数 | 纳斯达克 100 成分股 2010–2023，训练到 2020；另有 A 股和港股实盘 2024Q3 至 2025Q1 | 测试期年化 58.7%、Sharpe 3.11，对 HedgeAgents 49.3%、2.41；实盘 A 股 111.9%（Sharpe 2.02）、港股 97.7%。少数有实盘的论文，但实盘细节有限 |
| [FinAgent](https://personal.ntu.edu.sg/boan/papers/KDD24_FinAgent.pdf) | 2024 · KDD 2024 | Zhang, Zhao, Xia 等 13 人（NTU，Bo An） | n/a | 多模态输入（K 线图、新闻）；低层反思把信息和后续价格变动对上，高层反思复盘买卖点并写成教训入向量记忆；分类型检索 | AAPL、AMZN、GOOGL、MSFT、TSLA 加 ETH；训练 2022-06 至 2023-06，测试 2023-06 至 2024-01；12 个基线 | TSLA 年化 92.3%，摘要称平均比 12 个基线高 36% 以上；ETH 上不如 FinMem。只有回测 |
| [FactorMiner](https://iclr.cc/virtual/2026/10021261) | 2026 · ICLR 2026 Workshop on Memory for LLM-Based Agentic Systems | Wang, Xu, Zhang 等 6 人 | n/a | 检索—生成—评估—蒸馏循环；每批因子的 IC、ICIR、相关性和取舍结果写成结构化记忆（推荐方向、禁止方向、策略洞见），演化算子合并或淘汰条目 | A 股 10 分钟线（中证 500、中证 1000、沪深 300）加 64 个 Binance 币种；2024 训练，2025 测试；基线 Alpha101、GPLearn、AlphaAgent、无记忆消融 | 中证 500 因子库 IC 8.25%、ICIR 0.77，对 AlphaAgent 5.90%、0.46；有记忆时高质量候选产出率 60%，无记忆 20%。股票加 crypto |

引用来源：FinCon、FinMem、HedgeAgents、QuantAgents 取自 alphaXiv，均为 2026-12-07 查询；FinAgent 只在 RePEc 查到 10 条，明显低估，记为 n/a。

共同实验模式：5 到 10 只美股大盘股，测试期半年到一年，基线里互相引用（FinMem → FinAgent → FinCon → HedgeAgents → QuantAgents 形成一条链）。常见缺陷：测试期多在底座模型知识截止之前，没有一篇处理记忆污染；交易成本大多未说明。

## Harness 层：改提示词、流程或策略代码

这一层在顶会上几乎是空的：股票市场上只找到 1 篇，而且标的是股指期货加 crypto，不是现货股票。真正做 Harness 自我改进的工作（AutoScientist-Quant、EvolveTrade、SHARP、ATLAS、EvoQuant、The Self Driving Portfolio）截至今天全是 arXiv 预印本。

| 论文 | 年份 · 会议 | 作者 | 引用 | 方法亮点 | 实验方法 | 发现 |
|---|---|---|---|---|---|---|
| [TiMi (Trade in Minutes!)](https://iclr.cc/virtual/2026/poster/10009501) | 2026 · ICLR 2026 | Song, Song, Hu 等 8 人（微软亚研） | 11 | 分析和策略 agent 离线写交易代码，轻量 bot 分钟级执行、不在线调 LLM；反思 agent 把实盘或回测反馈写成策略参数上的线性规划，bot 进化 agent 按参数、函数、策略三层改写代码 | 2024 年回测；2025 年 1 至 4 月实盘 213 个交易对；基线 MACD、TSMOM、LSTM、DQN、PatchTST、FinGPT、FinMem、TradingAgents；建模了 maker 费和资金费率 | 实盘美股指数期货年化 6.4%、Sharpe 0.74、回撤 20.3%；山寨币年化 13.7%、Sharpe 0.86；端到端延迟 137 ms。少数有实盘的论文，但标的是 CME 股指期货和 Binance 合约，不是股票现货 |

FinCon 的"文本梯度"改写经理提示词也可以算 Harness，本文按它把信念存入记忆的做法归到 Memory 层。TradingAgents（ICML 2025 Workshop on Multi-Agent Systems in the Era of Foundation Models）常被当作 Harness 层工作，但论文正文只描述了固定的多 agent 分工，没有自动改写提示词或流程的回路，所以不收。

## Data 层：因子与信号的自动发现、验证、淘汰

这是顶会论文最多的一层，几乎全在 A 股上用 Qlib 做；回路都是 LLM 提因子—回测打分—结果回喂下一轮提示，底座冻结。末尾两篇是非 LLM 的神经生成器。

| 论文 | 年份 · 会议 | 作者 | 引用 | 方法亮点 | 实验方法 | 发现 |
|---|---|---|---|---|---|---|
| [AlphaAgent](https://arxiv.org/abs/2502.16789) | 2025 · KDD 2025 | Tang, Chen, Yang 等 8 人（中山大学） | 93 | 针对 alpha 衰减的三个正则项：AST 原创性惩罚、LLM 检查因子是否符合其市场假设、AST 复杂度上限；多轮进化，维护成功与失败因子的知识库 | 中证 500 和标普 500，只用 OHLCV；训练 2015–2019，测试 2021–2024；基线 LSTM、LightGBM、AlphaForge、RD-Agent、DeepSeek-R1；计费（买 0.05%、卖 0.15%），20 次独立试验 | 中证 500 年化超额 11.0%、IR 1.49，次佳 LSTM 4.96%；标普 500 年化 8.74%。只有回测 |
| [RD-Agent(Q)](https://papers.neurips.cc/paper_files/paper/2025/hash/ac5c2b6e423883cbcacbcccf88491b78-Abstract-Datasets_and_Benchmarks_Track.html) | 2025 · NeurIPS 2025 Datasets & Benchmarks Track | Li, Yang, Yang 等 6 人（微软亚研） | 73 | 研究—开发—分析三单元循环；因子臂和模型臂由上下文老虎机调度；打败 SOTA 才入库，IC 相关超 0.99 的因子被拒 | 沪深 300 主实验（测试 2017–2020），附录扩到中证 500 和纳指 100（测试 2024–2025）；基线 Alpha101/158/360、AutoAlpha 和 15 个预测模型；计费，每次 12 小时预算 | 沪深 300 年化 14.2%、IR 1.74，最佳基线 iTransformer 约 9.8%；老虎机调度 14.2% 对随机 9.0%；每次运行成本低于 10 美元。同时训练下游模型，有 Model 层成分 |
| [AlphaForge](https://arxiv.org/abs/2406.18394) | 2025 · AAAI（OJS 有收录，页面未能打开） | Shi, Song, Zhang 等 8 人 | 73 | 非 LLM：生成器—预测器挖公式因子；每个交易日按近期 IC 重新排序因子库，只组合前 N 个，其余相当于淘汰 | 沪深 300 和中证 500，测试 2018–2022 逐年滚动重训；基线 GP、DSO、AlphaGen、LightGBM；5 个种子 | 沪深 300 IC 4.40%，对 DSO 2.55%；因子池 10 个时表现最好。摘要称实盘也有改善但未量化 |
| [CogAlpha](https://aclanthology.org/2026.acl-long.538/) | 2026 · ACL 2026 | Liu, Huang, Luo 等 9 人 | n/a | 7 层 21 个 agent 生成代码式因子；多 agent 质量检查器查泄漏；"思考进化"用 LLM 做变异和交叉，每代最好和最差的因子带分析回喂提示 | 沪深 300 主实验（10 日收益，测试 2021–2024），另有中证 500、标普 500、恒指；21 个基线含 AlphaAgent；计费；种子未报 | 沪深 300 IC 0.059、年化超额 16.4%、IR 1.90，对 XGBoost 10.8%、1.32 和 AlphaAgent IR 1.23。回路内的反馈是预测指标，不是组合回测 |
| [Alpha Jungle](https://arxiv.org/abs/2505.11122) | 2026 · AAAI（OJS 有收录，页面未能打开） | Shi, Duan, Li（清华） | n/a | MCTS 搜索公式；每个节点回测后按有效性、稳定性、换手、多样性打分并加 LLM 过拟合判断；LLM 针对最弱维度提改进；频繁子树规避 | 沪深 300 和中证 1000；训练 2011–2020，测试 2021–2024-11；基线 DSO、GP、AlphaGen、AlphaForge、CoT、ToT、FAMA | 沪深 300 IC 0.055、年化超额 11.1%、IR 1.18，对 ToT 0.93；Gemini flash-lite 每次 7.5 美元达到 IR 1.27，GPT-4.1 74 美元只有 1.23 |
| [AlphaSAGE](https://iclr.cc/virtual/2026/poster/10006456) | 2026 · ICLR 2026 | Chen, Ding, Shen 等 7 人（北大） | n/a | 非 LLM：GFlowNet 逐 token 生成公式，关系图网络编码语法树；奖励含 IC、结构对齐和对动态因子池的新颖性 | 沪深 300/500/1000（测试 2022–2024）和标普 500（测试 2018–2020）；基线 GP、AlphaGen、AlphaQCM、AlphaForge、AlphaAgent；未提成本；5 种子 | 沪深 300 IC 0.079，对 AlphaGen 0.058；标普 500 年化 19.5%。中证 500 上 ICIR 不如 AlphaAgent |
| [FAMA](https://aclanthology.org/2024.findings-acl.233.pdf) | 2024 · Findings of ACL 2024 | Li, Song, Sun 等 6 人（人大，Ji-Rong Wen） | n/a | 跨样本选择（聚类后每类取一个范例减少同质化）加经验链：新因子的 RankIC 超过链上所有因子才接入，链作为改进路径回喂提示 | 标普 500 成分股 2015–2022，测试 2021；38 个 Alpha101 种子；基线 GP、ALSTM、FactorVAE；10 次均值加标准差；未提成本 | RankIC 0.054，对 FactorVAE 0.048；组合年化 38.4%。摘要与正文的 Sharpe 数字不一致 |

AlphaForge 的引用数取自 alphaXiv，其余两个取自 alphaXiv 作者页，均为 2026-12-07 查询。两篇 AAAI 论文的会议归属依据是 AAAI OJS 的条目和后续论文的引用，页面本身被反爬虫拦住，发表前请再核对。

还有两个基准没有自我改进回路但值得知道：[AlphaBench](https://iclr.cc/virtual/2026/poster/10008434)（ICLR 2026，测 LLM 在因子生成、评估、搜索三个环节的能力）和 [AlphaQT-Bench](https://aclanthology.org/2026.findings-acl.138.pdf)（ACL 2026 Findings，因子代码生成诊断）。

## 总览：跨层级按引用排序

共 21 篇。有引用数的排在前，n/a 的按年份倒序。

| # | 论文 | 层级 | 年份 | 会议 | 引用 | 市场 |
|---|---|---|---|---|---|---|
| 1 | FinCon | Memory | 2024 | NeurIPS 2024 | 476 | 美股 |
| 2 | FinMem | Memory | 2023 | ICLR 2024 Workshop on Large Language Models for Agents | 409 | 美股 |
| 3 | SEP | Model | 2024 | WWW 2024 | 165 | 美股 |
| 4 | FinRL | Model（非 LLM） | 2020 | NeurIPS 2020 Deep Reinforcement Learning Workshop | 114 | 美股 |
| 5 | AlphaAgent | Data | 2025 | KDD 2025 | 93 | A 股、美股 |
| 6 | RD-Agent(Q) | Data | 2025 | NeurIPS 2025 Datasets & Benchmarks Track | 73 | A 股、美股 |
| 7 | AlphaForge | Data（非 LLM） | 2025 | AAAI 2025 | 73 | A 股 |
| 8 | HedgeAgents | Memory | 2025 | WWW 2025 Companion | 64 | 美股、BTC、外汇 |
| 9 | FLAG-Trader | Model | 2025 | Findings of ACL 2025 | 47 | 美股、BTC |
| 10 | QuantAgents | Memory | 2025 | Findings of EMNLP 2025 | 26 | 美股，实盘 A 股、港股 |
| 11 | Alpha-R1 | Model | 2025 | NeurIPS 2026 Workshop on SLMs for Agentic Systems | 11 | A 股 |
| 12 | TiMi | Harness | 2026 | ICLR 2026 | 11 | 股指期货、crypto |
| 13 | AlphaAgentEvo | Model | 2026 | ICLR 2026 | n/a | A 股 |
| 14 | AlphaQuanter | Model | 2026 | Findings of ACL 2026 | n/a | 美股 |
| 15 | CogAlpha | Data | 2026 | ACL 2026 | n/a | A 股、美股、港股 |
| 16 | Alpha Jungle | Data | 2026 | AAAI 2026 | n/a | A 股 |
| 17 | AlphaSAGE | Data（非 LLM） | 2026 | ICLR 2026 | n/a | A 股、美股 |
| 18 | FactorMiner | Memory | 2026 | ICLR 2026 Workshop on Memory for LLM-Based Agentic Systems | n/a | A 股、crypto |
| 19 | Structuring News | Model | 2025 | NeurIPS 2025 Workshop on Generative AI in Finance | n/a | A 股 |
| 20 | FinAgent | Memory | 2024 | KDD 2024 | n/a | 美股、ETH |
| 21 | FAMA | Data | 2024 | Findings of ACL 2024 | n/a | 美股 |

会议类型要分开看：21 篇里正会论文 10 篇（FinCon、SEP、AlphaAgent、FinAgent、CogAlpha、AlphaAgentEvo、AlphaSAGE、TiMi、Alpha Jungle、AlphaForge），Findings 或 Companion 5 篇，Datasets & Benchmarks Track 1 篇，workshop 5 篇。

### 未能收录

**只有 arXiv 预印本**（截至 2026-12-07 未查到任何会议录用）：

- Model 层：[QuantEvolver](https://arxiv.org/abs/2605.15412)（GRPO 训练 Qwen3-14B 挖因子）、[AlphaDiverse](https://arxiv.org/abs/2609.29014)、[Trading-R1](https://arxiv.org/abs/2509.11420)、[Trade-R1](https://arxiv.org/abs/2601.03948)、[AlphaPilot](https://arxiv.org/abs/2610.15488)、[RETuning](https://arxiv.org/abs/2510.21604)、FinRL-DeepSeek。这一组以后很可能陆续中会，建议每季度复查。
- Memory 层：[QuantAgent](https://arxiv.org/abs/2402.03755)、[AlphaMemo](https://arxiv.org/abs/2606.20625)、[StockMem](https://arxiv.org/abs/2512.02720)、[AQuA](https://arxiv.org/abs/2608.12841)。
- Harness 层：[AutoScientist-Quant](https://arxiv.org/abs/2608.28632)、[EvolveTrade](https://arxiv.org/abs/2609.17632)、[SHARP](https://arxiv.org/abs/2605.06822)、[ATLAS](https://arxiv.org/abs/2510.15949)、[EvoQuant](https://arxiv.org/abs/2607.12455)、[The Self Driving Portfolio](https://arxiv.org/abs/2604.02279)、[ContestTrade](https://arxiv.org/abs/2508.00554)、[QuantEvolve](https://arxiv.org/abs/2510.18569)。
- Data 层：[QuantaAlpha](https://arxiv.org/abs/2602.07085)、[AlphaPROBE](https://arxiv.org/abs/2602.11917)、[CosmosAlpha](https://arxiv.org/abs/2611.04555)、[FaVOR](https://arxiv.org/abs/2608.30192)、[AlphaSchema](https://arxiv.org/abs/2607.26642)、[TreEvo](https://arxiv.org/abs/2508.16334)、[Auto-Alpha](https://arxiv.org/abs/2611.25732)、Alpha-GPT 2.0；Chain-of-Alpha 已被作者撤稿。

**顶会但不符合收录条件**：

- [TradingAgents](https://icml.cc/virtual/2025/49302)（ICML 2025 Workshop on Multi-Agent Systems in the Era of Foundation Models）：固定多 agent 分工，论文里没有自动改进回路。
- [Kou 等, Automate Strategy Finding](https://aclanthology.org/2025.findings-emnlp.1005/)（EMNLP 2025 Findings）：一次性管线，回测不回喂生成。
- [Alpha-GPT](https://aclanthology.org/2025.emnlp-demos.14)（EMNLP 2025 demo）：人在回路中，自动部分只是遗传规划。
- CryptoTrade（EMNLP 2024）、MadEvolve、EverMine：只在 crypto 上做。
- FinVision、FactorMAD、TradingGroup：ICAIF，不在顶会名单。
- [DeepFund](https://arxiv.org/abs/2505.11065)（NeurIPS 2025 D&B）、Agent Trading Arena（EMNLP 2025 Findings）：是评测，不是方法。
- 一篇 Findings of AACL 2026 的金融记忆论文（arXiv 2609.28771）：AACL 不在名单内，未打开。

### 引用数与核实说明

本次查询无法访问 Semantic Scholar 和 Google Scholar，引用数来自 alphaXiv 和 Emergent Mind，两者对同一篇论文的计数可相差一半以上（FinMem：409 对 244）。排序以量级为准。AlphaForge 和 Alpha Jungle 的 AAAI 归属只核到 OJS 条目和后续论文引用，发表前请再核对。
