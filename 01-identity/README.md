# 身份、授权与声誉

[← 首页](../README.md) · [收录标准](../SOURCES.md) · [全部引用](../references.bib)

**它代表谁，能做什么，过去的评分还能用吗？**

客户允许主智能体读取一个代码仓库，并委托另一名智能体定位错误。后者需要看到一段日志，却没有理由继承整个仓库的写入权限。即使它上次表现很好，这次能访问哪些资源也要单独判断。

## 建议读法

分三列记笔记。第一列记录谁发起请求、谁能代表谁。第二列记录系统在哪一步核对权限，能否限制转委托或撤销。第三列记录谁给出评价，以及新身份、换模型或换任务后，旧评分还有多少预测力。

## 论文目录

点击题名打开中文导读、作者、正式记录和共读问题。最后一列可直接阅读原文。

| 编号 | 论文 | 发表 | 主题 | 关联 | 阅读 |
| --- | --- | --- | --- | --- | --- |
| A01 | [SAGA: A Security Architecture for Governing AI Agentic Systems](A01.md) | NDSS 2026 | 注册与通信授权 | 智能体研究 | [全文](https://www.ndss-symposium.org/wp-content/uploads/2026-s869-paper.pdf) |
| A02 | [Talk, Judge, Cooperate: Gossip-Driven Indirect Reciprocity in Self-Interested LLM Agents](A02.md) | ICML 2026 | 声誉与间接互惠 | 智能体研究 | [PDF](../pdf/A02.pdf) |
| A03 | [Governing AI Agent with Capability and Delegation Chain](A03.md) | CCS 2026 | 多级转授权 | 智能体研究 | [PDF](../pdf/A03.pdf) |
| A04 | [SkillScope: Toward Fine-Grained Least-Privilege Enforcement for Agent Skills](A04.md) | CCS 2026 | 技能最小权限 | 智能体研究 | [PDF](../pdf/A04.pdf) |
| A05 | [Macaroons: Cookies with Contextual Caveats for Decentralized Authorization in the Cloud](A05.md) | NDSS 2014 | 受限委托 | 机制基础 | [全文](https://www.ndss-symposium.org/wp-content/uploads/2017/09/04_3_1.pdf) |
| A06 | [Decentralized Anonymous Credentials](A06.md) | NDSS 2014 | 匿名身份凭证 | 机制基础 | [全文](https://www.ndss-symposium.org/wp-content/uploads/2017/09/07_3_1.pdf) |
| A07 | [The EigenTrust Algorithm for Reputation Management in P2P Networks](A07.md) | WWW 2003 | 跨节点声誉聚合 | 机制基础 | [全文](https://www.cs.utexas.edu/~lam/395t/papers/eigentrust2003.pdf) |

## 可以一起做的对照

同一服务商换了底层模型，保留了账户和历史好评。比较沿用旧评分、按模型版本拆分、先做少量试单三种做法。保持访问权限不变，观察前三单的失败率和新服务的进入成本。

这是从文献延伸出的讨论方案，尚未执行。

[参与共读](../CONTRIBUTING.md) · [下一方向 · 发现与匹配](../02-discovery/README.md)
