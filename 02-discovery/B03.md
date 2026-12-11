# ToolOmni: Enabling Open-World Tool Use via Agentic learning with Proactive Retrieval and Grounded Execution

[← 发现与匹配](README.md) · **B03** · 工具检索与调用 · 智能体研究

**作者**　Shouzheng Huang · Meishan Zhang · Baotian Hu · Min Zhang

**发表**　ACL 2026 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://aclanthology.org/2026.acl-long.1736/) · [DOI](https://doi.org/10.18653/v1/2026.acl-long.1736) · [在线全文](https://aclanthology.org/2026.acl-long.1736.pdf) · [仓库 PDF](../pdf/B03.pdf) · [BibTeX](../references.bib) `huang2026toolomnienabling`

## 问题背景

当外部工具库扩大到上万个 API 并且持续动态增删时，智能体不仅要会调用工具，更要先从海量工具里精准找对工具。当前常见做法分为两派，但各有硬伤：

- **被动向量检索流水线**：先用外部 embedding 模型按用户原话召回 top-k 工具再塞给执行模型。检索和推理完全割裂，面对复杂多步需求时，单靠字面相似度很难对齐真正需要的功能，执行模型也无法根据中间思考主动改写搜索词再找一次。
- **参数记忆微调**：把工具文档直接微调进大模型参数里让模型直接生成工具 ID。一旦工具库更新或出现没见过的新工具，就必须昂贵地重新训练，在开放世界里几乎没法泛化。

## 这篇论文的方法

论文提出端到端的智能体框架 ToolOmni，把“工具检索器本身当成智能体可主动调用的工具”，将**主动检索（Proactive Retrieval）**和**落地执行（Grounded Execution）**统一进同一个多轮推理循环：

1. **两阶段循环交互**：面对用户需求，智能体先进入主动检索阶段，边推理边自己构造搜索查询调用检索器，反复细化直到凑齐完成任务所需的工具子集 $T_{\text{sub}}$；随后进入落地执行阶段，依据召回工具的真实文档依次调用工具并结合返回结果得出最终答案。
2. **冷启动微调 + 解耦多目标 GRPO 强化学习**：先基于 ToolBench 构造覆盖检索与执行的多轮交互数据集做监督微调（SFT）完成冷启动；再用改进的在线强化学习算法 **Decoupled Multi-Objective GRPO** 做联合优化——与只给一个总分奖励的普通 GRPO 不同，作者把“检索召回准确度”和“实际执行成功率”拆成两个独立子目标，分别计算奖励与优势值再合并更新，避免两个环节的梯度互相干扰。

在 ToolBench 上的大规模实验表明，ToolOmni 在工具检索与任务执行两项指标上均达到领先，端到端执行成功率比强基线提升 10.8%（在海量候选工具的开放世界场景下提升 11.9%），并且对未见过的新指令和新工具展现出很强的泛化能力。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20B03%20ToolOmni%3A%20Enabling%20Open-World%20Tool%20Use%20via%20Agentic%20learning%20with%20Proactive%20Retrieval%20and%20Grounded%20Execution) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+B03+in%3Atitle)
