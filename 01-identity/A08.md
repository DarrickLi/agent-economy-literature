# SyRA: Sybil-Resilient Anonymous Signatures with Applications to Decentralized Identity

[← 身份、授权与声誉](README.md) · **A08** · 匿名身份与防重复注册 · 机制基础

**作者**　Elizabeth Crites · Aggelos Kiayias · Markulf Kohlweiss · Amirreza Sarencheh

**发表**　CCS 2025 · 主会长文 · [CCF A，第 20 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=20)

[正式记录](https://dl.acm.org/doi/10.1145/3719027.3744806) · [DOI](https://doi.org/10.1145/3719027.3744806) · [在线全文](https://www.pure.ed.ac.uk/ws/portalfiles/portal/693233991/CritesEtalCCS2025SyRASybil_VoR.pdf) · [仓库 PDF](../pdf/A08.pdf) · [BibTeX](../references.bib) `crites2025syrasybil`

## 问题背景

去中心化身份系统经常同时面对三个互相拉扯的需求：防女巫攻击（每个真实主体在同一个应用里只能有一个身份，不能开一堆小号刷票或薅空投）、匿名性（不能泄露真实身份，也不能让不同应用串通追踪同一个人），以及免交互切换场景（用户接入新应用时能自己派生假名，不用每次回头找签发机构）。

比如同一位用户分别与医院、银行和政府服务交互：她在政府应用里两次办事应该呈现同一个假名 $T_3$，方便服务方维护状态和防重复注册；但医院看到的 $T_1$、银行看到的 $T_2$ 和政府看到的 $T_3$ 之间即使三方合谋也无法关联到同一个人。已有密码学方案虽然能凑出这些性质，但几乎都要求签发机构长期保存一张“真实身份—已签发凭证”的映射表来防止重复领证——这不仅难以分布式扩展，一旦数据库泄露还会导致全员去匿名化（作者称之为“签发方状态难题”）。

## 这篇论文的方法

论文形式化定义了抗女巫匿名签名（SyRA）在通用可组合（UC）框架下的理想功能，并基于双线性配对和两层可验证随机函数（VRF）构造了具体方案 SASSI，彻底让分布式签发方做到无状态（stateless）：

1. **第一层（门限 VRF 无状态签发）**：由一组分布式签发节点验证用户的底层身份证明（如政府 ID、生物特征或既有 OAuth 断言），然后用门限 VRF 把这个可能低熵的真实标识确定性地映射为一个高伪熵的唯一签名密钥。由于映射是确定性的，同一真实身份反复来申请也只会得到同一个密钥，签发节点完全不需要记录历史发证表。
2. **第二层（按上下文派生唯一假名并签名）**：用户拿到密钥后，针对任意应用上下文字符串 `ctx` 在本地非交互地计算第二层 VRF，生成该应用下唯一、跨应用不可关联的假名标签 $T$，并附带零知识证明完成消息签名。验证方只需用签发方公钥和 `ctx` 即可验证签名合法性，且同一用户在同应用内的多次签名会自动携带相同的 $T$。

作者给出了完整的 UC 安全性证明，展示了 SASSI 在空投防刷、去中心化电子投票、隐私合规（AML/CFT）等场景的应用，并通过原型实现测量了签发、签名与验证开销，证明方案具备实用效率。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20A08%20SyRA%3A%20Sybil-Resilient%20Anonymous%20Signatures%20with%20Applications%20to%20Decentralized%20Identity) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+A08+in%3Atitle)
