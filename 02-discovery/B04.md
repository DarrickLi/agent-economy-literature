# Scaling Small Agents Through Strategy Auctions

[← 发现与匹配](README.md) · **B04** · 方案竞标 · 智能体研究

**作者**　Lisa Alazraki · William F. Shen · Yoram Bachrach · Akhil Mathur

**发表**　ICML 2026 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.mlr.press/v306/alazraki26a.html) · [在线全文](https://raw.githubusercontent.com/mlresearch/v306/main/assets/alazraki26a/alazraki26a.pdf) · [仓库 PDF](../pdf/B04.pdf) · [BibTeX](../references.bib) `alazraki2026scalingsmall`

## 问题背景

很多人寄希望于用便宜的小模型智能体取代昂贵的大模型，但小模型到底在什么难度下会撑不住？作者按人类专家解题耗时（从几秒到 1 小时）构建了 HST-Bench，在深度搜索和编程任务上实测 Qwen3 4B–32B 发现：在最简单的任务上，小模型能达到最大模型约 90% 的 pass@1；但一旦任务复杂度上升到长程规划，小模型直接跌到最大模型的 21%。

这说明模型大小应该按任务动态选择，但传统路由方法在这里都很难用：让所有候选模型都跑完完整轨迹再择优，在动辄百万 token 的长程任务里成本完全不可承受；而单独训练一个外部预测式路由器不仅开销大、绑定特定模型集合，在复杂任务上准确率也会明显下降。

## 这篇论文的方法

论文借鉴自由职业者市场的竞标机制，提出无需训练路由器的测试时协调框架 SALE（Strategy Auctions for Workload Efficiency），利用“执行计划质量与最终成功率高度相关”这一特性：

1. **用简短策略方案投标**：每来一个新任务，不同规模和单价的候选智能体不用真的动手执行，而是各自提交一份很短的解题策略计划（strategy plan）作为投标书，生成计划的 token 开销几乎可以忽略不计。
2. **成本—价值联合打分**：系统结合同行评审和启发式预测，综合评估每份方案的预期成功价值与对应模型的执行成本，选出性价比最高的中标者去真正执行任务。
3. **共享拍卖记忆驱动小模型自我进化**：每次拍卖的竞标方案与结果都会沉淀进共享拍卖记忆。后续再遇到类似任务时，小模型可以参考过往中标或落选的经验在执行前迭代优化自己的计划书——就像自由职业者通过复盘不断提升技能抢单一样，甚至能在打分阶段反超大模型拿下订单。

在深度搜索和编程基准上，SALE 不仅反超了全程使用最大模型的 pass@1（分别提升 3.5% 和 2.7%），还把对最大模型的依赖平均降低了 52%（深度搜索降 65%、编程降 40%），总花费平均下降 35%，且随着拍卖记忆积累，小模型中标承担的工作比例还会持续上升。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20B04%20Scaling%20Small%20Agents%20Through%20Strategy%20Auctions) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+B04+in%3Atitle)
