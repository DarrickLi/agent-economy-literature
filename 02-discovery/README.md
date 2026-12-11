# 发现与匹配

[← 首页](../README.md) · [收录标准](../SOURCES.md) · [全部引用](../references.bib)

**有哪些合格候选，最后把任务交给谁？**

平台上有一百个自称会修复数据库故障的智能体。检索系统先返回十个候选，路由器再选一个执行。若最合适的服务从未进入前十，调度器再精确也无法选中它。

## 建议读法

先看候选如何产生，再看候选如何比较，最后看稀缺容量如何分配。分别记录候选召回率、选中者的实际成功率，以及把检索、试单和执行都算进去的总成本。注意单次选优和多笔订单持续到达时的资源竞争。

## 论文目录

点击题名打开中文导读、作者、正式记录和共读问题。最后一列可直接阅读原文。

| 编号 | 论文 | 发表 | 主题 | 关联 | 阅读 |
| --- | --- | --- | --- | --- | --- |
| B01 | [AgentSelect: Benchmark for Narrative Query-to-Agent Recommendation](B01.md) | ICML 2026 | 需求与能力匹配 | 智能体研究 | [PDF](../pdf/B01.pdf) |
| B02 | [MonoScale: Scaling Multi-Agent System with Monotonic Improvement](B02.md) | ICML 2026 | 新服务冷启动 | 智能体研究 | [PDF](../pdf/B02.pdf) |
| B03 | [ToolOmni: Enabling Open-World Tool Use via Agentic learning with Proactive Retrieval and Grounded Execution](B03.md) | ACL 2026 | 工具检索与调用 | 智能体研究 | [PDF](../pdf/B03.pdf) |
| B04 | [Scaling Small Agents Through Strategy Auctions](B04.md) | ICML 2026 | 方案竞标 | 智能体研究 | [PDF](../pdf/B04.pdf) |
| B05 | [MasRouter: Learning to Route LLMs for Multi-Agent Systems](B05.md) | ACL 2025 | 角色与模型路由 | 智能体研究 | [PDF](../pdf/B05.pdf) |
| B06 | [DiSRouter: Distributed Self-Routing for LLM Selections](B06.md) | ICLR 2026 | 分布式转发 | 智能体研究 | [全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/e708577c4a0802320da036532281bc3b-Paper-Conference.pdf) |
| B07 | [Online Ad Allocation with Predictions](B07.md) | NeurIPS 2023 | 带预测的在线分配 | 机制基础 | [全文](https://proceedings.neurips.cc/paper_files/paper/2023/file/3815d62554efad0878fad6c1c30ffda0-Paper-Conference.pdf) |
| B08 | [Learning Equilibria in Matching Markets from Bandit Feedback](B08.md) | NeurIPS 2021 | 双边匹配与支付 | 机制基础 | [全文](https://proceedings.neurips.cc/paper_files/paper/2021/file/1b89a2e980724cb8997459fadb907712-Paper.pdf) |
| B09 | [AdWords and Generalized Online Matching](B09.md) | JACM 2007 | 预算约束下的匹配 | 机制基础 | [全文](https://ics.uci.edu/~vazirani/Adwords.pdf) |

## 可以一起做的对照

固定同一批任务和候选。先用真实可交付者名单替换检索结果，再用已知表现最好的候选替换路由决策。分别观察两次替换能挽回多少失败订单。

这是从文献延伸出的讨论方案，尚未执行。

[参与共读](../CONTRIBUTING.md) · [下一方向 · 分工与协作](../03-collaboration/README.md)
