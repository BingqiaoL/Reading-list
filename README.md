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

## 顶会论文（按引用排序）

| # | 论文 | 层级 | 年份 | 会议 | 引用 |
|---|---|---|---|---|---|
| 1 | [FinCon](https://arxiv.org/abs/2407.06567) | Memory | 2024 | NeurIPS 主会 | 476 |
| 2 | [FinMem](https://arxiv.org/abs/2311.13743) | Memory | 2023 | ICLR 2024 工作坊 | 409 |
| 3 | [SEP](https://arxiv.org/abs/2402.03659) | Model | 2024 | WWW 主会 | 165 |
| 4 | [FinRL](https://arxiv.org/abs/2011.09607) | Model（非 LLM） | 2020 | NeurIPS 工作坊 | 114 |
| 5 | [AlphaAgent](https://arxiv.org/abs/2502.16789) | Data | 2025 | KDD | 93 |
| 6 | [RD-Agent(Q)](https://arxiv.org/abs/2505.15155) | Data | 2025 | NeurIPS D&B | 73 |
| 7 | [AlphaForge](https://arxiv.org/abs/2406.18394) | Data（非 LLM） | 2025 | AAAI | 73 |
| 8 | [HedgeAgents](https://arxiv.org/abs/2502.13165) | Memory | 2025 | WWW Companion | 64 |
| 9 | [FLAG-Trader](https://aclanthology.org/2025.findings-acl.716) | Model | 2025 | ACL Findings | 47 |
| 10 | [QuantAgents](https://aclanthology.org/2025.findings-emnlp.945/) | Memory | 2025 | EMNLP Findings | 26 |
| 11 | [Alpha-R1](https://arxiv.org/abs/2512.23515) | Model | 2025 | NeurIPS 2026 工作坊 | 11 |
| 12 | [TiMi](https://arxiv.org/abs/2510.04787) | Harness | 2026 | ICLR | 11 |
| 13 | [AlphaAgentEvo](https://iclr.cc/virtual/2026/poster/10007685) | Model | 2026 | ICLR | n/a |
| 14 | [AlphaQuanter](https://aclanthology.org/2026.findings-acl.456/) | Model | 2026 | ACL Findings | n/a |
| 15 | [CogAlpha](https://aclanthology.org/2026.acl-long.538/) | Data | 2026 | ACL 主会 | n/a |
| 16 | [Alpha Jungle](https://arxiv.org/abs/2505.11122) | Data | 2026 | AAAI | n/a |
| 17 | [AlphaSAGE](https://arxiv.org/abs/2509.25055) | Data（非 LLM） | 2026 | ICLR | n/a |
| 18 | [FactorMiner](https://arxiv.org/abs/2602.14670) | Memory | 2026 | ICLR 工作坊 | n/a |
| 19 | [Structuring News](https://neurips.cc/virtual/2025/132539) | Model | 2025 | NeurIPS 工作坊 | n/a |
| 20 | [FinAgent](https://arxiv.org/abs/2402.18485) | Memory | 2024 | KDD | n/a |
| 21 | [FAMA](https://aclanthology.org/2024.findings-acl.233.pdf) | Data | 2024 | ACL Findings | n/a |

引用数来自 alphaXiv / Emergent Mind（2026-12-07），与 Google Scholar 可能有出入，只看量级。

## 维护约定

- 新增论文：先打开会议页面确认录用，再写入 `papers.csv` 和 `docs/`。
- 预印本：每季度复查 `preprints.csv`，中会的移入 `papers.csv`。
- 每次提交的 commit message 写明新增或修改了哪些论文。
