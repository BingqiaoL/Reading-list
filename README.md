# RSI × Finance / Trading Reading List

股票市场上带自我改进回路的论文，只收 AI 顶会；预印本单独追踪。层级按反馈回路修改的对象分：Model（权重）、Memory（经验库）、Harness（提示词 / 流程 / 策略代码）、Data（因子与信号）。

## 四个层级

判断标准只有一条：**反馈回路自动修改的是什么。**

| 层级 | 修改的对象 | 底座 LLM | 一句话解释 | 例子 |
|---|---|---|---|---|
| **Model** | 模型权重 | 更新 | 用回测收益或 IC 当奖励，直接训练 LLM（SFT / PPO / GRPO）或一个可重训的决策模型，能力进入参数 | SEP、FLAG-Trader、AlphaAgentEvo |
| **Memory** | 经验库 | 冻结 | 把交易结果写成反思、教训或信念存起来，下次决策时检索；模型本身不变，变的是它能看到的经验 | FinMem、FinCon、HedgeAgents |
| **Harness** | 提示词、工作流、策略代码 | 冻结 | agent 根据结果改写自己的系统提示、流程或交易代码；改的是"怎么用模型"，不是模型 | TiMi（顶会上目前只有这一篇） |
| **Data** | 因子和信号的集合 | 冻结 | LLM 提因子，回测打分，结果回喂下一轮，因子库不断新增和淘汰；系统其他部分不变 | AlphaAgent、RD-Agent(Q)、CogAlpha |

从下往上，改动越来越深：Data 层只换输入，Harness 层换用法，Memory 层换经验，Model 层换模型本身。一篇论文可能跨多层，这里只记主层级，有争议的在调研正文里注明。

## 文件

- `docs/stock_rsi_survey.md`：完整调研，每篇含方法亮点、实验方法、发现。
- `papers.csv`：21 篇顶会论文，可按层级、会议、引用排序。
- `preprints.csv`：25 篇 arXiv 预印本，`last_venue_check` 记录最近一次核查是否中会的日期。

## 顶会论文（按层级分表，层内按引用排序）

### Model 层

| # | 论文 | 年份 | 会议 | 引用 | 市场 | 一句话 |
|---|---|---|---|---|---|---|
| 1 | [SEP](https://arxiv.org/abs/2402.03659) | 2024 | WWW 2024 | 165 | 美股 | 自反思解释 → SFT + 奖励模型 → PPO 更新 Vicuna-7B |
| 2 | [FinRL](https://arxiv.org/abs/2011.09607)（非 LLM） | 2020 | NeurIPS 2020 Deep Reinforcement Learning Workshop | 114 | 美股 | 经典 DRL 交易库，作参照 |
| 3 | [FLAG-Trader](https://aclanthology.org/2025.findings-acl.716) | 2025 | Findings of ACL 2025 | 47 | 美股、BTC | 135M 小 LLM 当策略网络，PPO 奖励为 Sharpe 变化 |
| 4 | [Alpha-R1](https://arxiv.org/abs/2512.23515) | 2025 | NeurIPS 2026 Workshop on SLMs for Agentic Systems | 11 | A 股 | GRPO 训练 Qwen3-8B 按市场状态筛因子 |
| 5 | [AlphaAgentEvo](https://iclr.cc/virtual/2026/poster/10007685) | 2026 | ICLR 2026 | n/a | A 股 | 多轮 GRPO 训练 4B 模型做因子进化 |
| 6 | [AlphaQuanter](https://aclanthology.org/2026.findings-acl.456/) | 2026 | Findings of ACL 2026 | n/a | 美股 | 工具编排 + GRPO，奖励为 7 日收益 |
| 7 | [Structuring News](https://neurips.cc/virtual/2025/132539) | 2025 | NeurIPS 2025 Workshop on Generative AI in Finance | n/a | A 股 | PPO 微调新闻分类器，奖励为 IC |

### Memory 层

| # | 论文 | 年份 | 会议 | 引用 | 市场 | 一句话 |
|---|---|---|---|---|---|---|
| 1 | [FinCon](https://arxiv.org/abs/2407.06567) | 2024 | NeurIPS 2024 | 476 | 美股 | 回合间用 PnL 做"文本梯度"改写投资信念 |
| 2 | [FinMem](https://arxiv.org/abs/2311.13743) | 2023 | ICLR 2024 Workshop on Large Language Models for Agents | 409 | 美股 | 分层记忆 + 反思 + 风险性格切换 |
| 3 | [HedgeAgents](https://arxiv.org/abs/2502.13165) | 2025 | WWW 2025 Companion | 64 | 美股、BTC、外汇 | 三类记忆 + 经验分享会议 |
| 4 | [QuantAgents](https://aclanthology.org/2025.findings-emnlp.945/) | 2025 | Findings of EMNLP 2025 | 26 | 美股，实盘 A 股、港股 | 模拟交易结果写入记忆，有实盘 |
| 5 | [FactorMiner](https://arxiv.org/abs/2602.14670) | 2026 | ICLR 2026 Workshop on Memory for LLM-Based Agentic Systems | n/a | A 股、crypto | 因子取舍结果蒸馏成推荐 / 禁止方向 |
| 6 | [FinAgent](https://arxiv.org/abs/2402.18485) | 2024 | KDD 2024 | n/a | 美股、ETH | 多模态输入，双层反思写入向量记忆 |

### Harness 层

| # | 论文 | 年份 | 会议 | 引用 | 市场 | 一句话 |
|---|---|---|---|---|---|---|
| 1 | [TiMi](https://arxiv.org/abs/2510.04787) | 2026 | ICLR 2026 | 11 | 股指期货、crypto | 反思 agent 把反馈写成线性规划，bot 进化 agent 改写交易代码 |

顶会上只此一篇。AutoScientist-Quant、EvolveTrade、SHARP、ATLAS、EvoQuant 等都还是预印本，见 `preprints.csv`。

### Data 层

| # | 论文 | 年份 | 会议 | 引用 | 市场 | 一句话 |
|---|---|---|---|---|---|---|
| 1 | [AlphaAgent](https://arxiv.org/abs/2502.16789) | 2025 | KDD 2025 | 93 | A 股、美股 | 三个正则项对抗 alpha 衰减 |
| 2 | [RD-Agent(Q)](https://arxiv.org/abs/2505.15155) | 2025 | NeurIPS 2025 Datasets & Benchmarks Track | 73 | A 股、美股 | 研究—开发—分析循环，老虎机调度因子臂和模型臂 |
| 3 | [AlphaForge](https://arxiv.org/abs/2406.18394)（非 LLM） | 2025 | AAAI 2025 | 73 | A 股 | 生成器—预测器挖因子，逐日动态组合 |
| 4 | [CogAlpha](https://aclanthology.org/2026.acl-long.538/) | 2026 | ACL 2026 | n/a | A 股、美股、港股 | 21 个 agent 生成代码式因子，LLM 做变异交叉 |
| 5 | [Alpha Jungle](https://arxiv.org/abs/2505.11122) | 2026 | AAAI 2026 | n/a | A 股 | MCTS 搜索公式，LLM 针对最弱维度改进 |
| 6 | [AlphaSAGE](https://arxiv.org/abs/2509.25055)（非 LLM） | 2026 | ICLR 2026 | n/a | A 股、美股 | GFlowNet 生成公式，奖励含新颖性 |
| 7 | [FAMA](https://aclanthology.org/2024.findings-acl.233.pdf) | 2024 | Findings of ACL 2024 | n/a | 美股 | 经验链：RankIC 更高的因子才接入 |

引用数来自 alphaXiv / Emergent Mind（2026-12-07），与 Google Scholar 可能有出入，只看量级。

## 维护约定

- 新增论文：先打开会议页面确认录用，再写入 `papers.csv` 和 `docs/`。
- 预印本：每季度复查 `preprints.csv`，中会的移入 `papers.csv`。
- 每次提交的 commit message 写明新增或修改了哪些论文。
