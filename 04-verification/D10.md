# Overcoming the Incentive Collapse Paradox

[← 验证与结算](README.md) · **D10** · 抽查与报酬设计 · 机制基础

**作者**　Qichuan Yin · Ziwei Su · Shuangning Li

**发表**　ICML 2026 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.mlr.press/v306/yin26g.html) · [在线全文](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yin26g/yin26g.pdf) · [仓库 PDF](../pdf/D10.pdf) · [BibTeX](../references.bib) `yin2026incentivecollapse`

## 问题背景

在医疗审片、内容审核、法律文档筛查和数据标注等 AI 辅助人机协作场景里，通常先由 AI 给出预标注或建议，再由人类复核把关，专门纠正罕见但后果严重的错误。然而随着 AI 越来越准，系统反而会撞上一堵反直觉的墙——**激励崩塌悖论（Incentive Collapse Paradox）**。

举个例子：假如 AI 预标注的准确率已经达到 99%，而认真检查每一条数据既耗时又费神，平台又看不到复核员到底有没有用心看。理性的复核员只要一路无脑点“同意 AI 答案”，就能白拿 99% 的正确率；平台如果想靠按正确率发奖金逼着人去抓那 1% 的错，就必须为极罕见的纠错开出天价奖金——AI 越接近完美，维持人类付出努力所需的成本反而趋近无穷大，激励机制在 AI 最强的时候彻底失效。

## 这篇论文的方法

论文在预算受限的委托—代理框架下，先给出了严格的不可能性结论，再提出了一套可落地的破解方案：

1. **证明不可能性边界**：作者证明激励崩塌并非只是简单线性计酬的毛病——**任何仅仅依赖观测到的任务正确率来设计的付费规则**，只要 AI 准确率趋近 1，维持正的人类努力所需的成本都必然发散到无穷大。
2. **哨兵审计付费机制（Sentinel-Auditing）**：既然自然样本里 AI 出错太少，平台就在普通任务流中随机掺入一小批已知真实答案、但刻意让 AI 给出错误建议的“哨兵题（sentinel tasks）”，复核员事先分不出哪道是哨兵题，只要在哨兵题上揪出 AI 错误就能拿到明确奖金。核心巧思在于：**复核努力的边际回报从此只取决于可控的哨兵抽查率，而与 AI 自身的真实出错率彻底解耦**，从而在有限预算下稳定维持可控的人类复核投入。
3. **激励感知的主动统计推断**：把上述机制落地到预算有限的数据标注与统计推断任务中，不再像传统主动学习那样假设“只要选了样本、标注质量就恒定可靠”，而是把“哨兵抽查率”和“不同难度任务的主动采样与预算分配”放在同一个预算下联合优化，并证明了估计量的一致性与渐近正态性。

在选举调查和蛋白质属性预测数据集上的模拟实验表明，该方法在相同预算下取得了比标准主动学习和纯审计基线更优的“成本—统计误差”权衡。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20D10%20Overcoming%20the%20Incentive%20Collapse%20Paradox) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+D10+in%3Atitle)
