# MasRouter: Learning to Route LLMs for Multi-Agent Systems

[← 发现与匹配](README.md) · **B05** · 角色与模型路由 · 智能体研究

**作者**　Yanwei Yue · Guibin Zhang · Boyang Liu · Guancheng Wan · Kun Wang · Dawei Cheng · Yiyan Qi

**发表**　ACL 2025 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://aclanthology.org/2025.acl-long.757/) · [DOI](https://doi.org/10.18653/v1/2025.acl-long.757) · [在线全文](https://aclanthology.org/2025.acl-long.757.pdf) · [仓库 PDF](../pdf/B05.pdf) · [BibTeX](../references.bib) `yue2025masrouterlearning`

## 问题背景

多智能体系统（MAS）虽然通过分工协作提升了复杂任务的表现，但所有角色清一色用最贵的闭源大模型会导致 token 费用暴涨；而且大模型并非在每个子环节都比小模型强。举个例子，做一个软件开发任务，需要拆成需求分析、算法设计、编码和测试几个角色，其中核心算法设计可能需要强推理模型，而写样板测试或格式检查用便宜的小模型就够了。

现有的路由方法（如 RouteLLM、FrugalGPT、RouterDC）大多只针对单智能体问答做“选一个模型”，完全不涉及多智能体场景里相互耦合的四个决策：该用哪种协作拓扑、要几个智能体、分别扮演什么角色，以及每个角色各配什么底层模型。

## 这篇论文的方法

论文首次形式化定义了多智能体系统路由问题（MASR），并提出可归纳、即插即用的级联控制网络 MasRouter，面对每条查询分三步逐步搭出性价比最优的多智能体系统：

1. **协作模式决策器（Collaboration Determiner）**：使用变分隐变量模型，根据输入查询的复杂度将其路由到最合适的协作拓扑（如链式、树状、图结构、讨论或反思等）。
2. **角色分配器（Role Allocator）**：基于选定的协作模式，通过结构化概率级联动态决定需要多少名成员以及各自的角色定位（例如程序员、物理学家、管理者等）。
3. **模型路由器（LLM Router）**：把每个角色背后的基座模型选择建模为多项分布问题，结合当前协作拓扑与角色职责从模型池中分配最匹配的 LLM。

在五个基准上的实验表明，MasRouter 在平均表现上超过当时最强的单模型路由方法 RouterDC 3.51%，在 MBPP 上比 SOTA 提升 1.8%–8.2%，在 HumanEval 上将开销从 \$0.363 压到 \$0.185（最高节省 52.07%）；此外它能泛化到未见过的新模型和协作模式，直接接入主流 MAS 框架后可额外节省 17.21%–28.17% 的推理成本。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20B05%20MasRouter%3A%20Learning%20to%20Route%20LLMs%20for%20Multi-Agent%20Systems) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+B05+in%3Atitle)
