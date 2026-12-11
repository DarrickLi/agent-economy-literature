# SAGA: A Security Architecture for Governing AI Agentic Systems

[← 身份、授权与声誉](README.md) · **A01** · 注册与通信授权 · 智能体研究

**作者**　Georgios Syros · Anshuman Suri · Jacob Ginesin · Cristina Nita-Rotaru · Alina Oprea

**发表**　NDSS 2026 · 主会长文 · [CCF A，第 20 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=20)

[正式记录](https://www.ndss-symposium.org/ndss-paper/saga-a-security-architecture-for-governing-ai-agentic-systems/) · [DOI](https://doi.org/10.14722/ndss.2026.230869) · [在线全文](https://www.ndss-symposium.org/wp-content/uploads/2026-s869-paper.pdf) · [BibTeX](../references.bib) `syros2026sagaa`

## 问题背景

随着 LLM 智能体越来越多地接入医疗、金融和日常办公系统，它们不仅调用本地工具，还会主动联系其他用户的智能体来协同办事。例如，Alice 的日历代理可能需要联系 Bob 的日历代理商定会议时间，再调用邮件工具发送确认信。在这种跨设备、跨用户的交互里，恶意代理完全可能冒充身份、窃听篡改消息，或者诱导正常代理泄露敏感信息。

此前围绕智能体身份与授权的方案大多停留在概念层，缺少真实实现与系统评测；即便是 Google 的 A2A 协议，虽然提供了可验证标识和加密直连，但缺少用户侧的全生命周期管控（如随时修改联系白名单、停用代理）和运行时的策略强制执行机制。

## 这篇论文的方法

论文设计了 SAGA（Security Architecture for Governing Agentic systems），在保证跨代理直连可扩展性的同时，把控制权交还给用户。整体流程分为三步：

1. **集中注册与策略托管**：用户和自己的智能体都在一个中心化的 Provider 处注册，并由用户配置细粒度的联系访问策略（Access Contact Policy），决定哪些外部代理可以联系自己的代理、允许交互多久。
2. **基于一次性密钥派生访问控制令牌**：当发起方代理（如 Alice 的代理）想联系接收方代理（如 Bob 的代理）时，先向 Provider 查询对方信息并获取一个一次性密钥（One-time Key, OTK）；随后双方基于 OTK 协商出共享密钥，由接收方代理签发并加密一个带有效期和使用次数限制的访问控制令牌（Access Control Token）。
3. **脱媒直连与过期续签**：拿到令牌后，两个代理直接通过 TLS 通道携带该令牌通信，不再每次都经过 Provider；一旦令牌过期、用尽或用户更改了策略，发起方必须重新向 Provider 申请新的 OTK 才能继续通信。

作者用 ProVerif 在网络攻击者可窃听、重放、篡改和伪造消息的模型下，形式化证明了令牌机密性与双向认证安全性。在跨地域部署、结合本地和云端大模型的会议安排、报销提交和协作写作任务中，SAGA 几乎不增加额外延迟也不影响任务完成质量；同时作者用 RAFT 容错与分片测试了 Provider 的扩展性，吞吐量随分片数线性增长。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20A01%20SAGA%3A%20A%20Security%20Architecture%20for%20Governing%20AI%20Agentic%20Systems) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+A01+in%3Atitle)
