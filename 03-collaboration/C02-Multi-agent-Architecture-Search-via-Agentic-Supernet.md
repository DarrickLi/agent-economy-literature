# Multi-agent Architecture Search via Agentic Supernet

[← 分工与协作](README.md) · **C02** · 工作流搜索 · 智能体研究

**作者**　Guibin Zhang · Luyang Niu · Junfeng Fang · Kun Wang · Lei Bai · Xiang Wang

**发表**　ICML 2025 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.mlr.press/v267/zhang25bi.html) · [在线全文](https://raw.githubusercontent.com/mlresearch/v267/main/assets/zhang25bi/zhang25bi.pdf) · [仓库 PDF](../pdf/C02.pdf) · [BibTeX](../references.bib) `zhang2025multiagent`

## 问题背景

手工编排多智能体工作流费时费力；而 ADAS、AFlow 等自动工作流搜索方法虽然摆脱了手工设计，但它们通常只为整个数据集搜出一个静态、庞大、“一刀切”的固定系统，在实际部署中会碰上两个明显尴尬：

- **简单题也花大价钱**：在数学测试里，一道博士级抽象代数题确实需要多轮辩论与反思，但一道“计算 10 µF 电容充到 100V 需要做多少功”的基础题，单次直接 I/O 或一步推理就能答对，走完几十次 API 调用的固定大流程纯属浪费。
- **跨领域找不到单一最优架构**：像 GAIA 这样同时包含“读本地文件总结”和“上网查 GitHub 提交记录”的综合基准，根本不存在一套固定工作流能同时最优，过去往往只能把数据集切开分别搜索。

## 这篇论文的方法

论文提出 MaAS（Multi-agent Architecture Search），放弃搜索单一固定架构，转而优化一个**智能体超网（Agentic Supernet）**——即涵盖海量候选工作流的连续概率分布：

1. **分层超网与基本算子**：超网由多层串联组成，每一层包含多种基础智能体算子（如直接 I/O、CoT、ReAct、多智能体辩论 Debate、自我反思 Reflexion、工具调用）以及早停退出出口（Exit），层间由参数化的概率分布连接。
2. **按查询动态采样架构**：推理时，控制器网络根据当前输入问题的领域和难度，从超网中逐层采样出最匹配的一条轻量或复杂流程——简单算术题走 `I/O + Exit` 直接结束，复杂网站开发任务则激活 `反思 + 辩论 + 执行器反馈` 的多步协作链。
3. **联合优化分布与算子**：训练阶段同时衡量准确率与推理成本（LLM 调用次数、工具调用和 token 消耗），用蒙特卡洛采样估计超网分布参数的梯度，同时用文本梯度（textual gradient）优化各算子自身的提示词。

在覆盖代码生成（HumanEval、MBPP）、数学推理（GSM8K、MATH、SVAMP）和综合工具使用（GAIA）的六个基准上，MaAS 仅需现有手工或自动多智能体系统 6%–45% 的推理成本，效果却反超 0.54%–16.89%（例如在 MATH 上用 AFlow 15% 的训练开销和 25% 的推理开销超过对方），并展现出良好的跨数据集、跨基座模型迁移能力。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20C02%20Multi-agent%20Architecture%20Search%20via%20Agentic%20Supernet) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+C02+in%3Atitle)
