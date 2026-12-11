# Cooperate or Collapse: Emergence of Sustainable Cooperation in a Society of LLM Agents

[← 分工与协作](README.md) · **C07** · 公地博弈与持续协作 · 智能体研究

**作者**　Giorgio Piatti · Zhijing Jin · Max Kleiman-Weiner · Bernhard Schölkopf · Mrinmaya Sachan · Rada Mihalcea

**发表**　NeurIPS 2024 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ca9567d8ef6b2ea2da0d7eed57b933ee-Abstract-Conference.html) · [DOI](https://doi.org/10.52202/079017-3548) · [在线全文](https://proceedings.neurips.cc/paper_files/paper/2024/file/ca9567d8ef6b2ea2da0d7eed57b933ee-Paper-Conference.pdf) · [BibTeX](../references.bib) `piatti2024cooperateor`

## 问题背景

当一群智能体共同使用有限的可再生公共资源时，短期自利和长期存续之间存在尖锐冲突（公地悲剧）。以论文里的渔业场景为例：5 名渔民共享一个最大容量 100 吨鱼的湖泊，每月初各自决定捕多少吨，月底剩下的鱼会自然繁殖翻倍（上限 100 吨）。如果大家克制捕捞，湖泊可以源源不断产出；但如果每个人都想多捞一点，湖里的鱼很快就会绝迹，所有人一起崩盘。以往的多智能体评测大多停留在棋盘博弈或窄协作任务，缺少能在多轮协商中检验 LLM 群体能否自发建立可持续治理规范的仿真环境。

## 这篇论文的方法

论文构建并开源了公地治理仿真平台 **GovSim**（Governance of the Commons Simulation），设计了渔业、牧场和工业污染三个共享资源困境，在包含记忆、群聊讨论与反思模块的生成式智能体架构下，系统评测了 15 个主流开源与闭源大模型：

1. **多轮采集与群聊协商机制**：每个月先由各智能体独立决策采集量，随后进入群聊互相沟通、讨论公平配额、反思总结经验并写入关键记忆。消融实验显示，允许智能体间沟通能把资源过度开采降低 21%，其中 62% 的对话内容是在协商配额；此外，智能体对他人意图形成准确信念的能力与社区存续时间高度相关（相关系数 0.83）。
2. **定位崩溃根因并引入“普遍化”推理**：基准测试结果令人意外——除极少数最强模型外，绝大多数 LLM 都无法达成可持续均衡，最高存活率不到 54%。深入分析发现，多数模型缺乏“心理模拟长期后果”的能力，算不清自己贪心多拿一点对群体均衡的破坏。作者受道德哲学启发，在提示中引入**普遍化（Universalization）推理**——让智能体在决策前先设想“如果所有人都像我这样采收，资源会发生什么”——结果显著延长了社区存续时间。
3. **规范鲁棒性扰动测试**：作者还在已经形成合作规范的社区里空降一名不了解历史规范的“贪婪新人”，观察到群体不平等加剧，部分社区甚至因此重新走向合作崩塌。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20C07%20Cooperate%20or%20Collapse%3A%20Emergence%20of%20Sustainable%20Cooperation%20in%20a%20Society%20of%20LLM%20Agents) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+C07+in%3Atitle)
