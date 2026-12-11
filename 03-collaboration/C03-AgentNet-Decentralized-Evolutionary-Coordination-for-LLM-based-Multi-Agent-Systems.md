# AgentNet: Decentralized Evolutionary Coordination for LLM-based Multi-Agent Systems

[← 分工与协作](README.md) · **C03** · 去中心化委派 · 智能体研究

**作者**　Yingxuan Yang · Huacan Chai · Shuai Shao · Yuanyi Song · Siyuan Qi · Renting Rui · Weinan Zhang

**发表**　NeurIPS 2025 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.neurips.cc/paper_files/paper/2025/hash/9a379c1b05793d1c42dc832269834515-Abstract-Conference.html) · [DOI](https://doi.org/10.52202/085713-3578) · [在线全文](https://proceedings.neurips.cc/paper_files/paper/2025/file/9a379c1b05793d1c42dc832269834515-Paper-Conference.pdf) · [BibTeX](../references.bib) `yang2025agentnetdecentralized`

## 问题背景

大多数多智能体框架（如 AutoGen、MetaGPT）依赖一个中心控制器和预先写死的角色流水线。这种中心化设计在规模扩大和真实跨机构协作时很快遇到瓶颈：一方面中心节点一旦过载或失效就会引发单点故障，僵硬的角色分配也没法应对实时变化的需求；另一方面，企业、实验室或政府部门各自掌握着敏感数据和专有工具，出于隐私与数据所有权限制，不可能把所有知识都汇总给一个中心调度器，导致不同机构的智能体沦为孤岛。

## 这篇论文的方法

论文提出完全去中心化的自演化协作框架 AgentNet，让智能体在没有中心调度器的情况下自发分工、演化和协作，核心包含三部分设计：

1. **去中心化局部路由与动态 DAG 拓扑**：系统初始时各智能体全连接，每个智能体内部都配有一套本地路由器和执行器。任务到达某个节点后，节点根据当前任务上下文与自身专长，独立决定是直接执行，还是拆解/转交给邻居节点，整体沿有向无环图（DAG）推进以防止循环死锁。随着任务推进，节点间的连接权重和拓扑结构实时自适应调整，弱化低效连接。
2. **基于检索增强记忆（RAG）的专长演化**：每个智能体本地维护一个容量有限的成功轨迹记忆池。遇到新任务时，通过检索最相关的历史成功轨迹做 few-shot 辅助决策；当记忆池快满时自动修剪低价值或过时轨迹。经过多轮任务洗礼，原本同质的智能体会自然分化出不同领域的专长。
3. **最小暴露的隐私保护**：因为没有中心协调器，每个智能体的私有数据和记忆池都留在本地，对外只交换完成任务所必需的最小元数据，天然适配跨机构协作。

实验表明，在动态变化的任务环境中，AgentNet 的任务准确率优于单智能体和传统中心化多智能体基线，同时在分工稳定性、容错性和自适应学习速度上表现更强。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20C03%20AgentNet%3A%20Decentralized%20Evolutionary%20Coordination%20for%20LLM-based%20Multi-Agent%20Systems) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+C03+in%3Atitle)
