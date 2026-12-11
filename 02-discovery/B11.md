# Feature-Based Online Bilateral Trade

[← 发现与匹配](README.md) · **B11** · 双边交易与在线报价 · 机制基础

**作者**　Solenne Gaucher · Martino Bernasconi · Matteo Castiglioni · Andrea Celli · Vianney Perchet

**发表**　ICLR 2025 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.iclr.cc/paper_files/paper/2025/hash/746cf1bc2337700f7f0c35c7b02638cc-Abstract-Conference.html) · [在线全文](https://proceedings.iclr.cc/paper_files/paper/2025/file/746cf1bc2337700f7f0c35c7b02638cc-Paper-Conference.pdf) · [BibTeX](../references.bib) `gaucher2025featurebased`

## 问题背景

在在线双边交易市场里，每轮都有一对新买家和卖家到场，卖家心里有最低可接受价 $s_t$，买家心里有最高愿付价 $b_t$，但两边的真实估值都保密。平台作为中介分别向卖方报出收价 $p_t$、向买方报出售价 $q_t$，只有当 $s_t \le p_t$ 且 $q_t \le b_t$ 时交易才能成交，并产生净交易收益（Gain from Trade）$b_t - s_t$。

难点在于反馈极少：在 **two-bit 反馈**下，平台能分别看到卖方接不接受和买方接不接受；而在更严苛的 **one-bit 反馈**下，平台只知道这单“成没成交”——如果没成交，平台甚至不知道是卖方嫌价格太低，还是买方嫌价格太高，更算不出实际成交收益。以往的在线双边交易理论大多忽略了商品或任务本身的特征信息，而现实平台在报价前其实能看到商品属性（如任务规格、算力需求、交付时限等）。

## 这篇论文的方法

论文提出**基于特征的在线双边交易模型**：每轮报价前平台可观测到由对抗环境给出的特征向量 $x_t \in \mathbb{R}^d$，买卖双方估值是特征的未知线性函数（$x_t^\top \theta^s + \xi_t^s$ 与 $x_t^\top \theta^b + \xi_t^b$）。作者以事后最优的特征定价为基准，系统刻画了不同反馈与预算约束下的后悔边界：

1. **Two-bit 反馈 + 强预算平衡（每轮 $p_t = q_t$）**：
   - 在无噪声确定性估值下，为买方和卖方分别维护椭球不确定集（Löwner-John 椭球），借助动态定价中的切分思路实现 $O(\log T)$ 后悔。
   - 在含独立随机噪声的估值下，作者先把期望交易收益拆解成可用 two-bit 反馈分别估计的分量，先给出 $\tilde{O}(T^{3/4})$ 的 Explore-or-Commit 算法，再提出信息复用更高效的 **Scouting Bandits with Information Pooling** 算法，把后悔降到极小极大最优的 $\tilde{O}(T^{2/3})$。
2. **One-bit 反馈 + 全局预算平衡的黑盒归约**：当平台只能看到“是否成交”的 1 比特信号时，作者证明只要把预算平衡从“每笔交易都收支相抵（强预算平衡）”放宽到“整个周期总体不亏钱（全局预算平衡）”，就能通过一个通用黑盒归约，把上述 two-bit 算法直接转换成适用于 one-bit 反馈的无后悔定价算法，从而揭示了“反馈信息质量”与“预算约束严格度”之间的根本权衡。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20B11%20Feature-Based%20Online%20Bilateral%20Trade) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+B11+in%3Atitle)
