# MonoScale: Scaling Multi-Agent System with Monotonic Improvement

[← 发现与匹配](README.md) · **B02** · 新服务冷启动 · 智能体研究

**作者**　Shuai Shao · Yixiang Liu · Bingwei Lu · Weinan Zhang

**发表**　ICML 2026 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.mlr.press/v306/shao26e.html) · [在线全文](https://raw.githubusercontent.com/mlresearch/v306/main/assets/shao26e/shao26e.pdf) · [仓库 PDF](../pdf/B02.pdf) · [BibTeX](../references.bib) `shao2026monoscalescaling`

## 问题背景

直觉上，往多智能体系统的候选池里不断加入新的专用代理或工具插件，系统的能力上限应该越来越高。但论文在 GAIA 上实测发现，直接扩容反而经常触发性能下滑甚至崩塌——例如使用 DeepSeek-V3.2 作为冷启动路由器时，代理池从 5 个扩到 10 个，得分反而从 0.558 掉到 0.491；Qwen3 在 7 个代理时达到 0.461，扩到 10 个掉到 0.424。

根本原因在于路由器的冷启动盲区：新代理刚接入时，路由器并不知道它真正擅长什么、接口格式有什么坑、在哪些边界条件下会出错。如果贸然把高精度检索请求派给一个不稳定的新检索代理，或者把复杂工具调用交给不熟悉接口的成员，只要多步工作流里引入一个脆弱环节，整条任务链就会跟着崩掉。现有路由研究大多假设代理池是静态不变的，缺少面向持续扩容的受控更新机制。

## 这篇论文的方法

论文提出扩容感知的更新框架 MonoScale，通过“先摸底、再稳步更新记忆”防止冷启动崩塌，包含两个核心阶段：

1. **按新代理定制的熟悉任务（Active Familiarization）**：每当有新代理加入，不等真实用户流量踩坑，系统先主动针对该代理声明的能力和工具接口合成一小批“摸底试单”，刻意探测它的强项、接口约束和典型失败模式，从而让路由器提前弄清“什么时候该用它、什么时候绝不能用它”。
2. **可审计、可回滚的自然语言路由记忆与置信域更新**：系统同时收集成功编排和失败调用的经验，提炼成紧凑、可读的自然语言路由原则（记录能力边界、安全/危险语境、常见接口报错等）写入路由器记忆。在理论上，作者把持续扩容建模为上下文赌博机问题，并对路由记忆施加置信域（trust-region）步长约束，在非干扰扩容假设下证明了跨扩容轮次的性能单调不降保证。

在 GAIA 和 Humanity's Last Exam 上的实验表明，随着代理池从 3 个逐步扩到 10 个，MonoScale 取得了稳定单调的提升；即便是较小的 Qwen3-30B-A3B 路由器配上 MonoScale，在扩容后也能反超“强模型路由器 + 固定代理池”的基线；即使池子里混入故障代理，最强单模型路由器也会崩，而 MonoScale 依然保持稳健。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20B02%20MonoScale%3A%20Scaling%20Multi-Agent%20System%20with%20Monotonic%20Improvement) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+B02+in%3Atitle)
