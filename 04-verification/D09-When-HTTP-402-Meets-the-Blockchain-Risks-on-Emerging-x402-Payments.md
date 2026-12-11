# When HTTP 402 Meets the Blockchain: Risks on Emerging x402 Payments

[← 验证与结算](README.md) · **D09** · 智能体支付与链上结算 · 机制基础

**作者**　Qinying Wang · Yong Yang · Yuan Chen · Shouling Ji · Mathias Payer

**发表**　USENIX Security 2026 · 主会长文 · [CCF A，第 20 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=20)

[正式记录](https://www.usenix.org/conference/usenixsecurity26/presentation/wang-qinying) · [在线全文](https://www.usenix.org/system/files/usenixsecurity26-wang-qinying.pdf) · [BibTeX](../references.bib) `wang2026x402`

## 问题背景

为了支持自主 AI 智能体按次付费调用 Web API，扩展自 HTTP 402（Payment Required）的 **x402** 支付协议迅速走红，已获 Coinbase、Cloudflare、AWS、Circle 和 Google 等厂商支持，在 Base 和 Solana 主网上累计处理超过 1.5 亿笔交易、4,000 万美元成交额。

x402 的典型流程涉及三方：买方代理在 HTTP 请求里附上支付凭证，商家服务端把凭证转给第三方支付中介（**Facilitator**）做验证和链上结算，收到中介的确认后再放行 API 响应。问题在于，大量独立商户共享少数几个高度定制、大多闭源的 Facilitator；中介横跨 HTTP 语义、校验逻辑和不同区块链的执行规则（如账户租金、Gas 代付），一旦中介在验证与链上结算之间出现语义偏差，一个漏洞就会波及成千上万家商户。

## 这篇论文的方法

论文首次对真实部署中的 x402 Facilitator 做了系统安全分析与链上实证测量：

1. **提炼八项统一安全规则与四类新攻击**：沿着付款授权、凭证验证到链上结算的完整链路，作者总结出 Facilitator 必须满足的 8 条安全不变量，并据此推导出四类高危攻击——**白嫖攻击（Free Shopping）**（利用校验顺序或时间窗漏洞不花钱拿到服务）、**资产盗窃（Asset Theft）**（利用校验或结算缺陷把资金转给攻击者）、**拒绝服务（Service Denial）**（让客户付了款却拿不到资源）以及**Gas 滥用（Gas Abuse）**（诱导代付 Gas 的中介替攻击者无限买单）。
2. **黑盒测试工具 `X402SCOPE`**：针对闭源且特性各异的线上中介，作者开发了半自动黑盒测试工具，先自动探测目标支持哪些链和支付凭证格式，再按 8 条规则定向变异凭证模板，结合 HTTP 返回与链上回执自动判定违规，全程无需源码或私钥。

作者用 `X402SCOPE` 测试了覆盖 99% 交易量、服务超 6 万卖家和 36 万买家的 15 家主流 Facilitator，结果触目惊心：**所有 15 家均至少违反了一条安全规则**，共检出 49 处违规和 31 个此前未知的漏洞（已负责任披露并推动包括 Coinbase 在内的维护方修复）。作者还分析了 Base 和 Solana 上 1.19 亿笔相关交易，量化了生态集中度与风险敞口——仅结算尝试就已消耗超 20.2 万美元 Gas 费（含 5,800 美元来自回滚失败交易的直接损耗），并观测到 2.29 万余笔导致中介代付账户创建费用的异常模式。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20D09%20When%20HTTP%20402%20Meets%20the%20Blockchain%3A%20Risks%20on%20Emerging%20x402%20Payments) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+D09+in%3Atitle)
