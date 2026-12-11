# Governing AI Agent with Capability and Delegation Chain

[← 身份、授权与声誉](README.md) · **A03** · 多级转授权 · 智能体研究

**作者**　Jiaqin Yan · Guoxing Chen · Yan Meng · Haojin Zhu

**发表**　CCS 2026 · 主会长文 · [CCF A，第 20 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=20)

[正式记录](https://dl.acm.org/doi/10.1145/3830454.3846604) · [DOI](https://doi.org/10.1145/3830454.3846604) · [在线全文](https://donnod.github.io/assets/papers/ccs26_yan.pdf) · [仓库 PDF](../pdf/A03.pdf) · [BibTeX](../references.bib) `yan2026governingai`

## 问题背景

当 LLM 智能体进入企业真实业务流（例如操作 FTP、发邮件、查询和修改数据库）时，安全风险不再局限于生成不当文本，而是会对外部资产产生持久副作用。更棘手的是多跳委派场景：比如用户授权主代理处理一份客户工单，主代理又把其中查日志的子任务转包给子代理。

现有的防御大多停留在输出层（防提示词注入）或单点网关拦截，而底层授权依旧沿用静态复用的 API Key 或粗粒度的 OAuth 2.0 令牌。结果在多级转授权中很容易出现权限膨胀（子代理拿到了主代理的全套读写权限），或者中间代理用自然语言重新转述策略时发生语义漂移，最终工具服务端也无法在调用瞬间追溯“这笔操作到底是谁授权、经过了几跳转交”。

## 这篇论文的方法

论文提出 CapAgent 框架，把密码学能力凭证与委托链语义结合起来，让多跳授权满足“离线单调衰减（offline attenuation）”——每一跳派生的权限只能等于或窄于上一跳，绝不能扩大。

- **可派生能力凭证与委托链**：每个凭证都包含显式的 API 列表、参数级约束（如只允许查询指定目录或特定收件人）、有效期规则以及完整的祖先策略链。中间代理转包任务时，不需要联网请求原始签发者，直接用 HKDF（HMAC 密钥派生函数）把父凭证密钥与新的更窄策略上下文绑定，派生出子凭证和子密钥。
- **调用时本地重放验证与双向审计**：当末端执行代理通过 MCP 或 REST 接口调用工具时，服务端无需回查中心策略库，直接在本地重放委托链，校验签名派生、生命周期、权限单调收缩以及当前请求参数是否合规，并留下可双边审计的溯源记录。
- **治理代理到执行代理的意图编译**：作者用三层架构实现了带 CLI 和 MCP 集成的 SDK，并搭建了多智能体治理原型，由专门的治理代理把用户的自然语言意图编译为机器可读的能力凭证再交给执行代理，避免自然语言指令歧义带来的越权。

作者在 Cursor Agent 和 OpenClaw 上部署了 FTP、Email 和数据库工作流原型，结合符号验证、越权拦截案例以及 ASB、AgentDojo 公开安全基准进行了评估。结果表明，CapAgent 能以接近本地计算的极低密码学开销实现多跳最小权限控制。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20A03%20Governing%20AI%20Agent%20with%20Capability%20and%20Delegation%20Chain) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+A03+in%3Atitle)
