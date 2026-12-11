# Stochastically Dominant Peer Prediction

[← 验证与结算](README.md) · **D05** · 互评激励 · 机制基础

**作者**　Yichi Zhang · Shengwei Xu · Grant Schoenebeck · David Pennock

**发表**　NeurIPS 2025 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.neurips.cc/paper_files/paper/2025/hash/dec884800bd9b7143fde9ee5cfcb8142-Abstract-Conference.html) · [DOI](https://doi.org/10.52202/085713-5071) · [在线全文](https://proceedings.neurips.cc/paper_files/paper/2025/file/dec884800bd9b7143fde9ee5cfcb8142-Paper-Conference.pdf) · [BibTeX](../references.bib) `yichi2025stochasticallydominant`

## 问题背景

在 RLHF 偏好标注、大规模课程互评或主观交付验收中，平台往往拿不到客观标准答案（或者核查太贵）。同行预测（Peer Prediction）机制通过比较多名评审者报告之间的统计相关性来打分，只要保证“说真话能最大化期望得分”，就能激励大家诚实评估。

但传统同行预测隐含了一个很脆的假设：参与者的效用与机制得分呈线性关系。现实里这经常不成立——比如平台更喜欢设“达标才发奖金”的阈值激励，或者参与互评的学生只在乎最终拿 A/B/C 等级而非精确小数分，又或者参与者本身是风险厌恶的。一旦效用变成非线性函数，“期望得分最高”就不再保证说真话是均衡策略，评审者可能通过冒险作弊去博更高的达标概率。

## 这篇论文的方法

论文提出更强的激励标准——**随机占优诚实性（SD-truthfulness）**：要求当所有人都说真话时，任意参与者拿到的得分分布在一阶随机占优意义下压过任何单方面撒谎策略，从而对**所有单调递增的效用函数**（不管阈值奖金还是风险厌恶）都能保住诚实均衡。

1. **揭示现有机制的不足与分桶舍入改进**：作者首先证明，在不加严苛前提时，Output Agreement（OA）、Peer Truth Serum（PTS）、Correlated Agreement（CA）等主流同行预测机制都不是天然 SD-truthful 的。虽然把连续得分直接舍入成一次 0/1 二元抽签可以强行凑出 SD-truthfulness，但方差暴增、严重破坏机制区分诚实与偷懒的**灵敏度（sensitivity）**。为此作者提出**分桶舍入（Partition Rounding）**：把题目分成 $K$ 个互不相交的子集，在每个子集里独立算分并二元舍入后再取平均，通过方差缩减大幅挽回灵敏度。
2. **强制一致机制（Enforced Agreement, EA）**：为了在二元信号场景下把灵敏度做到极致，作者提出新机制 EA。普通输出一致（OA）容易被人用“全报多数类”来刷分；EA 预先规定一个经验分布配额——例如若 Alice 在题目中报了超过配额 $n_0$ 个 0，机制就随机把多出来的 0 翻转成 1——彻底堵死盲目跟风报多数类的漏洞，在保留 OA 高灵敏度的同时严格保证了二元信号下的 SD-truthfulness。

实验表明，在二元信号场景下，即便不需要先验分布、只强制均匀分布的 EA 机制，灵敏度也领先所有已知的 SD-truthful 机制；而在多值非二元信号场景下，经分桶舍入改造的 PTS 表现最好。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20D05%20Stochastically%20Dominant%20Peer%20Prediction) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+D05+in%3Atitle)
