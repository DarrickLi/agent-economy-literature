# Agent-as-a-Judge: Evaluate Agents with Agents

[← 验证与结算](README.md) · **D01** · 交付验收 · 智能体研究

**作者**　Mingchen Zhuge · Changsheng Zhao · Dylan R. Ashley · Wenyi Wang · Dmitrii Khizbullin · Yunyang Xiong · Zechun Liu · Ernie Chang · Raghuraman Krishnamoorthi · Yuandong Tian · Yangyang Shi · Vikas Chandra · Jürgen Schmidhuber

**发表**　ICML 2025 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.mlr.press/v267/zhuge25a.html) · [在线全文](https://raw.githubusercontent.com/mlresearch/v267/main/assets/zhuge25a/zhuge25a.pdf) · [仓库 PDF](../pdf/D01.pdf) · [BibTeX](../references.bib) `zhuge2025agentas`

## 问题背景

评估多步执行的智能体（尤其是代码开发代理）时，现有方法卡在两头：

- **只看终态通过率太粗糙**：像 SWE-Bench 这类基准只看最终测试通没通过，好比只用一张选择题考卷给学生打分。论文图 1 举了个直观例子：要求代理照着一篇技术博客写脚本 `src/visualize.py`，生成带隐藏文字“FUTURE”的 1080p 图片存到 `results/` 并验证。Agent A 网页打不开、陷入怪循环没产出有效代码，Agent B 主动跳去 GitHub 找到参考实现并跑出了图片——只看终态分数没法定位中间哪一步卡壳、满足了哪几条子要求。
- **普通 LLM-as-a-Judge 看不见工作区，人工又太贵**：纯文本大模型裁判无法打开目录、读代码文件或运行脚本核查结果；而让人类开发者逐行检查每个代理的轨迹与产物，成本高到根本无法规模化。

## 这篇论文的方法

论文把 LLM-as-a-Judge 升级为 **Agent-as-a-Judge**：直接派一个具备工具交互能力的“评审智能体”去验收另一个智能体的全过程与交付物。

1. **交互式过程与产物审查**：评审智能体可以直接进入被测代理的工作区，浏览文件树、阅读生成的源码、检查运行日志与输出文件，逐条对照任务需求给出中间反馈和细粒度得分，同时保留自动化评测的低成本优势。
2. **DevAI 分层需求基准**：为了验证这种评审方式，作者构建了包含 55 项真实 AI 开发任务的 **DevAI** 基准，并由人工把这些任务拆解成 365 条带层级依赖的具体需求清单，方便把评审智能体的逐项判定与人工评审逐条对齐比较。

作者用 Agent-as-a-Judge 评测了三个主流代码生成智能体系统。结果显示，Agent-as-a-Judge 在判断准确度上大幅领先普通 LLM-as-a-Judge，评审可靠度已经可以和人工评审基线持平，而耗时和人力开销只有人工评审的极小一部分。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20D01%20Agent-as-a-Judge%3A%20Evaluate%20Agents%20with%20Agents) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+D01+in%3Atitle)
