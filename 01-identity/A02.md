# Talk, Judge, Cooperate: Gossip-Driven Indirect Reciprocity in Self-Interested LLM Agents

[← 身份、授权与声誉](README.md) · **A02** · 声誉与间接互惠 · 智能体研究

**作者**　Shuhui Zhu · Yue Lin · Shriya Kaistha · Wenhao Li · Baoxiang Wang · Hongyuan Zha · Gillian K Hadfield · Pascal Poupart

**发表**　ICML 2026 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.mlr.press/v306/zhu26ac.html) · [在线全文](https://raw.githubusercontent.com/mlresearch/v306/main/assets/zhu26ac/zhu26ac.pdf) · [仓库 PDF](../pdf/A02.pdf) · [BibTeX](../references.bib) `zhu2026talkjudge`

## 问题背景

在大规模去中心化的智能体社会里，每个智能体都在替自己的利益最大化服务，而且很难反复遇到同一个交易对手。举个例子，在每轮随机配对的捐赠博弈中，A 帮了 B 一回，之后几乎不会再碰到 B，所以“你帮我我才帮你”的直接互惠根本行不通，理性的个体往往选择搭便车，最终导致整个群体合作崩塌。

要维持合作就需要间接互惠（帮助那些曾经帮助过别人的人），但这依赖声誉机制。经典的声誉模型（如 image score 或固定的八大社会规范）通常把规则写死在特定博弈里，并假设存在中心化监控；而近期的一些 LLM 声誉研究要么提前塞入利他智能体，要么给智能体开全局上帝视角。在完全去中心化、全员自利的条件下，LLM 智能体能否靠彼此口耳相传建立声誉并维持合作，之前并没有明确答案。

## 这篇论文的方法

论文提出 ALIGN（Agentic Linguistic Gossip Network），把人类社会中的“公开八卦”引入多智能体交互，为每个智能体配备两个模块：

- **八卦模块（Gossip Module）**：目击或亲历一次交互后，智能体用开放自然语言向社区广播评价，并从五档语气层级（hierarchical tones）中选择措辞。这些消息不仅传递“某人做了什么”，还附带目击者的价值判断——严厉的负面语气相当于一种零成本的口头惩罚，向社区发出“该成员不值得合作”的信号，推动大家对齐社会规范。
- **行动模块（Action Module）**：在决定是否与当前陌生对手合作时，智能体把公共八卦记录和自己的亲身经历记忆交叉比对，过滤掉不可信或胡乱造谣的评价，再判断对方是否值得帮助。

作者在 8 个 LLM 和三类环境（禁用直接互惠的矩阵捐赠博弈、连续动作的序贯社会困境、类电商交易市场）上做了系统评测。结果显示，ALIGN 显著提升了间接互惠与集体福利，能够识别并逐步孤立持续背叛者和串谋造谣者，且五档自然语言评价的效果明显好于简单的好/坏二元标签。一个很有意思的发现是：推理型模型并不是天生更自私，而是对激励结构更敏感——看不到长期声誉回报时就拒绝合作，有声誉机制支撑时就积极合作；反观普通对话模型，经常在策略上吃亏的情况下依然盲目过度合作。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20A02%20Talk%2C%20Judge%2C%20Cooperate%3A%20Gossip-Driven%20Indirect%20Reciprocity%20in%20Self-Interested%20LLM%20Agents) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+A02+in%3Atitle)
