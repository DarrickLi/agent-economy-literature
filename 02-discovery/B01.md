# AgentSelect: Benchmark for Narrative Query-to-Agent Recommendation

[← 发现与匹配](README.md) · **B01** · 需求与能力匹配 · 智能体研究

**作者**　Yunxiao Shi · Wujiang Xu · Tingwei Chen · Haoning Shang · Ling Yang · Yunfeng Wan · Zhuo Cao · Xing Zi · Dimitris N. Metaxas · Min Xu

**发表**　ICML 2026 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.mlr.press/v306/shi26ac.html) · [在线全文](https://raw.githubusercontent.com/mlresearch/v306/main/assets/shi26ac/shi26ac.pdf) · [仓库 PDF](../pdf/B01.pdf) · [BibTeX](../references.bib) `shi2026agentselectbenchmark`

## 问题背景

无论是轻量级智能体框架（如 Agno、LangGraph、OpenClaw）按用户需求动态组装配置，还是在智能体市场（如 MuleRun）面对几百上千个专用代理挑服务，用户都面临同一个难题：给出一句自然语言需求（例如“帮我规划一场派对”或“解一道量子自旋物理题”），到底该选哪个模型、配哪组工具、或者用哪个现成代理？

现有的大模型排行榜（如 Open LLM Leaderboard）和工具评测集（如 ToolBench、Gorilla）都是孤立地评测单个模型或单个工具，而且各家指标格式不统一（有的是二元对错、有的是分数、有的是轨迹日志），只能用来事后“诊断”某个组件强不强，没法直接当成训练数据去学习“面对一条新需求时该推荐哪个端到端组合配置”。

## 这篇论文的方法

论文把智能体选择重新定义为“基于能力档案的自然语言查询到智能体推荐”任务，并构建了首个统一数据与评测基准 AgentSelect：

1. **统一配置表示与数据合成**：把每个候选代理表示成包含基座模型和外部工具的可部署能力档案 $(M, T)$（附可执行 YAML 规范），从 40 多个异构评测来源里系统清洗并整合出 111,179 条查询、107,721 个可部署代理配置和 251,103 条正向成功交互记录，覆盖纯模型、纯工具集以及“模型+工具”组合三类候选。
2. **揭示从“头部复用”到“长尾冷启动”的分布迁移**：作者在基准上全面评测了传统协同过滤、双塔检索与嵌入匹配等多类推荐模型，发现智能体推荐呈现出明显的两极状态——在高频头部代理密集复用的场景下，基于 ID 的协同过滤表现很好；但一旦进入大量长尾组合配置、冷启动查询或新上架代理的场景，ID 类方法迅速失效，必须依靠结合内容语义的双塔排序（尤其是融合显式 TF-IDF 特征的双塔模型）或领域微调的嵌入检索来做“意图—能力”对齐。

作者通过反事实能力编辑和可学习性测试验证了合成监督信号的有效性，并在真实智能体市场 MuleRun 数据以及 Agno 端到端部署实验上证实，在 AgentSelect 上训练的推荐模型能够有效迁移到真实场景并与最终执行成功率对齐。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20B01%20AgentSelect%3A%20Benchmark%20for%20Narrative%20Query-to-Agent%20Recommendation) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+B01+in%3Atitle)
