# MAS-ProVe: Understanding the Process Verification of Multi-Agent Systems

[← 验证与结算](README.md) · **D02** · 过程核验 · 智能体研究

**作者**　Vishal Venkataramani · Haizhou Shi · Zixuan Ke · Austin Xu · Xiaoxiao He · Yingbo Zhou · Semih Yavuz · Hao Wang · Shafiq Joty

**发表**　ICML 2026 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.mlr.press/v306/venkataramani26a.html) · [在线全文](https://raw.githubusercontent.com/mlresearch/v306/main/assets/venkataramani26a/venkataramani26a.pdf) · [仓库 PDF](../pdf/D02.pdf) · [BibTeX](../references.bib) `venkataramani2026masprove`

## 问题背景

多智能体系统（MAS）的推理轨迹包含大量子代理调用，中间只要有一个环节算错或搜偏，下游就会跟着跑偏。因此很多框架在中间步骤挂上自动验证器（比如并行生成多个候选步骤，让过程奖励模型或裁判模型挑一个最好的继续往下走），希望能提前纠错并做测试时扩展。

但一个关键问题一直没人系统测过：现有验证器大多是在单智能体数学题上训练的，直接搬到多智能体轨迹上属于典型的分布外场景——给 MAS 加过程级验证，到底能不能稳定提分？不同验证器、不同检查粒度之间差别有多大？

## 这篇论文的方法

论文提出即插即用的统一评测协议 **MAS-ProVe**，能够套在任意现成多智能体框架外面，沿着四个维度开展大规模受控实证研究（覆盖 6 种典型 MAS 框架，如 Debate、DyLAN、AFlow、MaAS、ADAS、MAS-Zero，跨数学推理和智能体搜索两大领域、5 类验证器）：

1. **三类验证范式对比**：横向比较生成式裁判（通用大模型与微调专用裁判的 LLM-as-a-Judge）、结果奖励模型（RM）和过程奖励模型（PRM）。
2. **两种验证粒度**：比较“单智能体调用级（每次原子调用都并行采样并筛选）”与“整轮迭代级（跑完一整轮多智能体协作后再筛选）”。
3. **四种上下文管理策略**：因为多智能体轨迹很长，作者对比了“只看当前步”“上下文摘要 + 当前步”“上下文与当前步一起摘要”“全量原始上下文 + 当前步”四种喂给验证器的方式。
4. **逐题可解性分析**：拆分验证器到底是帮系统做对了原本解不出的题，还是只是降低了波动。

核心实证结论很值得警醒：现有过程验证在 MAS 上**并不能稳定带来收益且方差极大**，可靠评估“只走了一半的多智能体轨迹”依然非常困难；横向来看，生成式 LLM-as-a-Judge 整体优于打分式 RM/PRM，其中专门训练的裁判模型好于通用大模型；长上下文 MAS 中对历史做摘要比直接塞原始长文本更有效；而且逐题分析显示，调优后的过程验证能提高稳定性，但几乎无法救回 MAS 本身根本解不出来的难题。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20D02%20MAS-ProVe%3A%20Understanding%20the%20Process%20Verification%20of%20Multi-Agent%20Systems) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+D02+in%3Atitle)
