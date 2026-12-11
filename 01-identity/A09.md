# zk-promises: Anonymous Moderation, Reputation, and Blocking from Anonymous Credentials with Callbacks

[← 身份、授权与声誉](README.md) · **A09** · 匿名账户的声誉更新 · 机制基础

**作者**　Maurice Shih · Michael Rosenberg · Hari Kailad · Ian Miers

**发表**　USENIX Security 2025 · 主会长文 · [CCF A，第 20 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=20)

[正式记录](https://www.usenix.org/conference/usenixsecurity25/presentation/shih) · [在线全文](https://www.usenix.org/system/files/usenixsecurity25-shih.pdf) · [BibTeX](../references.bib) `shih2025zkpromises`

## 问题背景

在匿名论坛、匿名维基编辑或隐私保护的智能体市场中，平台往往需要在事后对违规或履约不佳的参与者做异步惩罚——比如用户今天匿名发了一篇垃圾帖或交付了劣质结果，下线后隔了一天才被管理员发现，需要扣减声誉分、触发“三次违规封禁”或对低声誉账号限流。

在实名系统里，服务器改一下数据库就行；但在匿名凭证体系下，服务器既不知道对方是谁，也不知道对方当前状态。如果把声誉状态交给客户端自己保管，恶意客户端天然有动机“装作没看到差评”，继续拿收到差评前的旧凭证去认证（作者称之为异步负反馈难题）。此前的匿名黑名单方案大多无状态、只支持简单的拉黑判定，既撑不起复杂的声誉和限流逻辑，计算开销也会随历史记录增长而飙升。

## 这篇论文的方法

论文提出 zk-promises，把加密货币里的隐私状态机改造成支持异步匿名回调的客户端凭证框架：

- **客户端 `zk-object` 状态机**：原本存在服务器上的账户数据（如声誉分、违规次数、限流窗口）被加密外包给客户端保存，全局公告板只存加密承诺。每次状态变更采用“无感知拷贝写（oblivious copy-on-write）”：客户端在本地执行图灵完备的程序逻辑，生成新状态承诺和 zkSNARK 证明发到公告板，并公开旧状态的防重放序列号（nullifier），保证既不能伪造更新也不能回滚到旧版本。
- **异步回调与强制扫描**：客户端每次匿名操作（如发帖或接单）时，都会把一组伪随机票据（ticket）登记进自己的对象状态，但不暴露身份或关联行为。事后管理员或交易对手要扣分或封禁时，只需把对应票据和加密后的回调参数贴到公告板上。
- **认证时的时效性证明**：客户端下次认证时，不仅要零知识证明当前状态满足准入门槛（例如声誉分足够、未被封禁），还必须在证明中证实自己在最近一段窗口内（如过去 24 小时）扫描过公告板，并对所有被触发的回调执行了状态更新，从而彻底堵死“逃避差评”的漏洞。

作者基于 zk-promises 实现了一个支持异步声誉加减、分级封禁和按声誉动态限流的匿名声誉系统，并实测基准性能，在功能完整度和效率上均优于现有匿名黑名单方案。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20A09%20zk-promises%3A%20Anonymous%20Moderation%2C%20Reputation%2C%20and%20Blocking%20from%20Anonymous%20Credentials%20with%20Callbacks) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+A09+in%3Atitle)
