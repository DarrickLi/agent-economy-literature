# CoopEval: Benchmarking Cooperation-Sustaining Mechanisms and LLM Agents in Social Dilemmas

[← 身份、授权与声誉](README.md) · **A10** · 声誉与合作机制比较 · 智能体研究

**作者**　Emanuel Tewolde · Xiao Zhang · David Guzman Piedrahita · Vincent Conitzer · Zhijing Jin

**发表**　ICML 2026 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.mlr.press/v306/tewolde26a.html) · [在线全文](https://raw.githubusercontent.com/mlresearch/v306/main/assets/tewolde26a/tewolde26a.pdf) · [仓库 PDF](../pdf/A10.pdf) · [BibTeX](../references.bib) `tewolde2026coopevalbenchmarking`

## 问题背景

在混合动机场景（如囚徒困境、公共品博弈）里，个体如果只追求自身收益最大化，往往会选择背叛或搭便车，哪怕全员合作能带来更高的总收益。近期不少研究发现，推理能力越强的 LLM 在单次社会困境里反而越倾向于自利背叛。此前靠“提示词引导道德感”或微调利他倾向的做法，很难扛住真实经济激励的压力；而现有的实证评测通常只盯着某一种机制（比如只看重复博弈），缺少横向比较不同博弈论合作机制在 LLM 群体里到底谁更管用。

## 这篇论文的方法

论文不依赖道德对齐假设，直接从博弈论机制入手，构建了首个跨机制对比基准 CoopEval。作者选取了四类经典社会困境（囚徒困境、旅行者困境、信任博弈和三人公共品博弈），在不改变基础博弈收益总量、也不限制玩家行动自由的前提下，系统评测了四类维持合作的机制：

1. **重复互动（Repetition）**：与同一对手连续博弈多轮，依靠直接互惠维持合作。
2. **声誉系统（Reputation）**：每轮随机更换新搭档，但向玩家展示新搭档过去的历史交互记录，检验间接互惠的效果。
3. **第三方调解（Mediation）**：玩家可自愿把决策权委托给一个可信调解者，调解者根据有多少人愿意委托来决定是否执行合作，从而实现有条件合作。
4. **合约机制（Contract）**：玩家事前约定基于行动结果的零和转移支付（例如谁背叛谁赔付补偿金），把外部性内部化。

作者让多种现代 LLM（含推理模型与非推理模型、不同规模）两两交叉对弈，并结合复制者动态（replicator dynamics）模拟长期演化压力。实验发现：在无机制保护的单次博弈中，所有受测现代模型几乎一致选择背叛；加入机制后，不同机制的效果差距极大——对于高能力模型，**合约和第三方调解最能稳定促成合作**，而单靠重复博弈形成的合作在频繁更换对手时会急剧瓦解；此外，在有机制约束的环境中，追求个人收益最大化的演化压力反而会进一步推高合作频率与群体福利。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20A10%20CoopEval%3A%20Benchmarking%20Cooperation-Sustaining%20Mechanisms%20and%20LLM%20Agents%20in%20Social%20Dilemmas) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+A10+in%3Atitle)
