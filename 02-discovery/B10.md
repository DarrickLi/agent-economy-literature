# Adaptive Bandit Algorithms for Contextual Matching Markets

[← 发现与匹配](README.md) · **B10** · 动态任务与稳定匹配 · 机制基础

**作者**　Shiyun Lin · Simon Mauras · Vianney Perchet · Nadav Merlis

**发表**　ICML 2026 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.mlr.press/v306/lin26ad.html) · [在线全文](https://raw.githubusercontent.com/mlresearch/v306/main/assets/lin26ad/lin26ad.pdf) · [仓库 PDF](../pdf/B10.pdf) · [BibTeX](../references.bib) `lin2026adaptivebandit`

## 问题背景

在零工平台、众包市场或智能体派单市场里，平台每天都在做双边匹配：任务方通常能通过资质或历史表现给执行者排好序，但执行者对不同任务的偏好却往往未知，只能靠一次次实际匹配后的带噪反馈去学习。

已有“匹配市场中的赌博机学习”大多假设执行者的偏好排序是静态不变的。但现实中，哪怕一个自由职业者对“报酬”和“难度”的权重偏好长期稳定，每天新到达的具体订单特征（预算、截止时间、技能要求）都在变——在竞争激烈的采购平台上，客户甚至可能策略性地调整订单描述。更麻烦的是，双边匹配存在强烈的连锁效应：某一份订单的特征稍微变了一点，可能只让一位执行者的效用微调，却会把整张稳定匹配表重新洗牌，导致其他所有人的匹配基准瞬间大变、产生剧烈的后悔尖峰。

## 这篇论文的方法

论文把这类动态市场建模为**上下文匹配市场中的赌博机学习**：每轮新到达的任务（arm）带有可观测特征向量 $x_j(t)$，执行者（player）的效用是其未知偏好向量与任务特征的内积加上随机噪声；平台在只看到已配对组合反馈的条件下，力求让每位执行者相对“玩家最优稳定匹配（Gale-Shapley 延迟接受算法结果）”的累积后悔最小。

- **随机特征场景（Stochastic Contexts）**：假设各类别任务的特征从未知分布独立采样。作者提出了更贴近实际的“最小偏好间隙（minimum preference gap）”来刻画学习难度，并设计了无需事先知道分布或间隙大小的自适应分批算法——在探索阶段估计偏好向量、同时逐步收紧候选间隙，一旦排序置信度足够明确，就切换用延迟接受算法输出稳定匹配。理论上给出了依赖实例的多对数后悔上界，以及在温和分布假设下紧致的实例无关界 $\tilde{\Theta}(T^{2/3})$。
- **对抗特征场景（Adversarial Contexts）**：针对特征序列任意变化甚至被策略性操纵的情况，作者定义了分段可处理的后悔度量（大间隙用精确稳定匹配基准，小间隙用近似稳定匹配基准），并用交替进行参数精炼与近似稳定匹配的自适应算法，证明了实例无关的次线性后悔上界。

模拟市场实验验证了算法在两类环境下均能稳定收敛，无需依赖先验环境参数即可动态适应特征分布变化。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20B10%20Adaptive%20Bandit%20Algorithms%20for%20Contextual%20Matching%20Markets) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+B10+in%3Atitle)
