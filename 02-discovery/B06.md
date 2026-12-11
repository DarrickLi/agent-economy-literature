# DiSRouter: Distributed Self-Routing for LLM Selections

[← 发现与匹配](README.md) · **B06** · 分布式转发 · 智能体研究

**作者**　Hang Zheng · Hongshen Xu · Yongkai Lin · Shuai Fan · Lu Chen · Kai Yu

**发表**　ICLR 2026 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e708577c4a0802320da036532281bc3b-Abstract-Conference.html) · [在线全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/e708577c4a0802320da036532281bc3b-Paper-Conference.pdf) · [BibTeX](../references.bib) `zheng2026disrouterdistributed`

## 问题背景

为了在众多价格和能力悬殊的模型里挑出最划算的一个，主流做法是在最前面放一个中心化的外部路由器（通常是个小模型打分器），由它预判查询难度再分发。但中心路由器有两个很难绕开的毛病：

- **扩展僵硬**：外部路由器绑定在固定的候选模型集合上，只要模型池里新增、替换或下线一个模型，整套路由器就得重新收集数据再训练。
- **能力误判**：用一个参数量很小的外部模型去揣测一堆大模型的知识边界，本身就不靠谱，经常把小模型搞不定的题误判成简单题，或者把本来能低成本答对的题送去最贵的模型。

## 这篇论文的方法

论文把中心路由翻转成**分布式自路由（DiSRouter）**：取消外部路由器，让候选模型自己组成级联或树状网络，每个模型接到查询后根据“自我认知”独立决定是直接回答还是转交给更强（或更专业）的下一个节点。

- **级联接力流程**：查询先进入最便宜的小模型 $m_1$；如果 $m_1$ 评估自己有把握答对就直接输出，如果觉得超出能力边界就转发给更高一级的模型 $m_2$，以此类推，最后一个最强模型 $m_K$ 兜底必答。因为每个节点只管自己的局部决策，往网络里插拔新模型不需要重训整个系统。
- **两阶段自认知训练（Self-Awareness Training）**：为了让每个模型诚实且准确地认识自己的能力边界，作者先用监督微调（SFT）建立基础的“答/转”能力，再用带**局部奖励函数**的强化学习（RL）让每个模型可以完全独立、并行地训练。奖励函数里嵌入了一个全局偏好系数 $\alpha \in [0, 1]$（衡量效用 $\text{Performance} - \alpha \cdot \text{Cost}$），无需节点间通信，就能平滑切换“性能优先（$\alpha=0.2$）”“均衡（$\alpha=0.5$）”和“成本优先（$\alpha=0.8$）”三种运行模式。

实验在多个问答和推理基准上验证，DiSRouter 在不同成本偏好下的综合效用显著超过中心化路由方法，能够清晰区分简单题与难题，并且在域外任务上泛化表现更好。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20B06%20DiSRouter%3A%20Distributed%20Self-Routing%20for%20LLM%20Selections) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+B06+in%3Atitle)
