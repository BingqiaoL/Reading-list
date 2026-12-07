"""从 papers.json 生成 README.md 和 papers.csv。用法：python build.py"""
import json, csv
P = json.load(open('papers.json', encoding='utf-8'))
order = ['生成','生成工具','筛选','加入训练','多轮','反事实','主动获取','时间漂移','标签来源','RSI·反事实/对抗','RSI·主动获取','RSI·分布变化','RSI·标签验证']
steps = [s for s in order if any(p['step'] == s for p in P)] + sorted({p['step'] for p in P} - set(order))
def venue(p): return p['venue'] if p.get('peer') or p['venue'] != 'arXiv' else 'arXiv 预印本'
out = ["# Data RSI 文献库", "",
       "决策模型数据层面递归自我改进（让模型自己补数据）的文献库。共 %d 篇，按研究步骤分组，组内按时间倒序。只放文献，实验、看板和报告在 [DM-RSI-Framework](https://github.com/BingqiaoL/DM-RSI-Framework)。" % len(P), "",
       "字段：**发表** 为会议或期刊，未经同行评审的写 arXiv 预印本；**适用度** 是对我们任务（Elliptic++ × Elephant-1）的相关程度，高 / 中 / 低；**要点** 是一句话结论。`papers.csv` 和 `papers.json` 是同一内容的结构化版本。", "",
       "## 目录", ""]
for s in steps: out.append("- [%s](#%s)（%d 篇）" % (s, s.replace('·', '').replace('/', '').lower(), sum(p['step'] == s for p in P)))
out.append("")
for s in steps:
    out += ["## " + s, "", "| 论文 | 时间 | 发表 | 适用度 | 要点 |", "|---|---|---|---|---|"]
    for p in sorted([p for p in P if p['step'] == s], key=lambda p: p['date'], reverse=True):
        name = "[%s](%s)" % (p['name'], p['url']) if p.get('url') else p['name']
        out.append("| %s | %s | %s | %s | %s |" % (name, p['date'], venue(p), p.get('rel', ''), p.get('point', '').replace('|', '／')))
    out.append("")
out += ["## 维护约定", "", "- 新增文献写入 `papers.json`，再运行 `python build.py` 生成 README 和 CSV。", "- 发表状态以会议页面或 ACL Anthology / OpenReview 为准，预印本中会后更新 `venue` 和 `peer`。", "- 来源：DM-RSI-Framework 看板的文献库页，2026-12-07 迁出。"]
open('README.md', 'w', encoding='utf-8').write("\n".join(out))
with open('papers.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['name','date','venue','peer','step','rel','point','url']); w.writeheader()
    for p in P: w.writerow({k: p.get(k, '') for k in w.fieldnames})
