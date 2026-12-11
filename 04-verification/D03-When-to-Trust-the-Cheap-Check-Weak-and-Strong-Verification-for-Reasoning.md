# When to Trust the Cheap Check: Weak and Strong Verification for Reasoning

[← 验证与结算](README.md) · **D03** · 分级复核 · 机制基础

**作者**　Shayan Kiyani · Sima Noorani · George J. Pappas · Hamed Hassani

**发表**　ICML 2026 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.mlr.press/v306/kiyani26a.html) · [在线全文](https://raw.githubusercontent.com/mlresearch/v306/main/assets/kiyani26a/kiyani26a.pdf) · [仓库 PDF](../pdf/D03.pdf) · [BibTeX](../references.bib) `kiyani2026whento`

## 问题背景

在智能体推理和任务验收中，验证手段天然分成两档：一档是**弱验证（Weak Verification）**，比如自一致性投票、轻量代理奖励模型或局部脚本检查，速度快、成本低，但充满噪声，没法单靠它兜底；另一档是**强验证（Strong Verification）**，比如人类专家逐行审阅或在真实生产环境里做端到端测试，最可信但代价极高，不可能每条输出或每个推理步骤都调用。

核心矛盾在于：能不能只在一小部分精心挑选的样本上调用强验证，却在整体上拿到接近“全程强验证”的可靠度？

## 这篇论文的方法

论文把弱验证与强验证的协同调度形式化为**弱—强验证策略（Weak–Strong Verification Policies）**，不改动底层大模型也不改动弱验证器，而是在上层统筹“什么时候信便宜检查、什么时候叫昂贵复核”：

1. **三决策框架与双阈值结构**：给定弱验证器输出的置信度分数 $w_t \in [0, 1]$，策略在三个动作中选一个——直接接受（A）、直接拒绝（R）或转交强验证（SV）。作者围绕误收率（Type-I，接受了强验证会判错的结果）、误拒率（Type-II，拒绝了强验证会判对的结果）和强验证调用频率三个指标做理论分析，证明总体最优策略具有简洁的**双阈值结构**：分数高于上阈值直接放行，低于下阈值直接拒收，只有落在中间不确定区间的样本才送去强验证；而弱验证器的实用价值由它的校准度（calibration）与锐度（sharpness）共同决定。
2. **无分布假设的在线校准算法 SSV**：为了在真实动态流上落地，作者提出选择性强验证算法 **SSV（Selective Strong Verification）**。它不需要对查询流分布、语言模型行为或弱验证器质量做任何统计假设，通过在线动态调整双阈值，在有限样本下从理论上严格把控误收与误拒率不超过预设目标。

在结果级数学推理和过程级序贯解谜任务上的实验表明，SSV 能在严格守住目标错误率的前提下大幅削减强验证调用次数，以低得多的验证成本逼近全程强验证的准确率。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20D03%20When%20to%20Trust%20the%20Cheap%20Check%3A%20Weak%20and%20Strong%20Verification%20for%20Reasoning) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+D03+in%3Atitle)
