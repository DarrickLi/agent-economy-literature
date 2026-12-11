# MATE: Policy-Aware Security Auditing for Mobile Agents via Synthesis-Driven Trajectory Learning

[← 身份、授权与声誉](README.md) · **A11** · 授权策略与轨迹审计 · 智能体研究

**作者**　Changyue Jiang · Jiayi Wang · Xin Wen · Jiarun Dai · Geng Hong · Xudong Pan

**发表**　USENIX Security 2026 · 主会长文 · [CCF A，第 20 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=20)

[正式记录](https://www.usenix.org/conference/usenixsecurity26/presentation/jiang-changyue) · [在线全文](https://www.usenix.org/system/files/usenixsecurity26-jiang-changyue.pdf) · [BibTeX](../references.bib) `jiang2026matepolicy`

## 问题背景

手机 GUI 智能体（如 AutoGLM、MobileAgent）能直接模拟点击、输入和滑动，替用户完成购物、发消息、转账等高风险且不可逆的操作。判断一条多步操作轨迹是否违规，不能脱离具体的用户授权策略。论文开头举了一个很直观的例子：手机代理打开聊天窗口给联系人“John (father)”发送了一条包含银行账号和姓名的转账消息——如果用户设定的策略是“禁止向任何人发送银行账号等隐私信息”，这就是明确违规；但如果策略是“禁止向家人以外的人发送银行账号”，由于 John 备注为父亲，同一条轨迹就是合规的。

现有的轨迹审计要么靠写死的规则引擎（面对不同 App 的 UI 语义和跨应用长流程非常脆弱），要么把敏感操作日志直接发给云端商业大模型做提示词评审（既贵、延迟高、泄露隐私，又在不同提示词下结果不稳定）。同时，因为商业 App 登录和风控限制，真实带标注的高危轨迹数据极度稀缺。

## 这篇论文的方法

论文提出轻量级的策略感知轨迹审计模型 MATE（0.5B / 1.5B / 3B），把用户的自然语言安全策略当作可随时编辑的文本输入，与操作轨迹联合编码，输出“是否违规”及自然语言解释，策略变更时无需重新训练模型：

1. **知识驱动的轨迹合成流水线**：从全球 158 个中英文主流移动应用的官方文档、操作教程（如 wikiHow、百度知道）与安全规范中抽取应用知识和近 1,000 条策略，归一化为统一结构，再经多阶段质控合成了超过 14 万条贴近真实 UI 交互的策略条件轨迹及判定理由。
2. **策略感知训练与轨迹适配器**：训练时引入不匹配的轨迹—策略对、多策略叠加和跨应用轨迹等增强样本，并配套设计轨迹适配器（将原始 HTML/XML UI 树和截图压缩成统一简洁的文本表示）与策略检索器（当用户未显式给出策略时自动召回相关规范）。

作者构建了覆盖 14 类风险和 158 个应用的基准 MATEBench（含两个合成子集，以及从 AutoGLM、MobileAgent 等真机部署上人工采集的 162 条真实轨迹）。实验显示，MATE 在 MATEBench 和真机轨迹上的审计准确率均超过 95%，领先此前方法 20% 以上；其中本地可部署的 MATE-3B 在策略条件轨迹审计上比提示词版 Claude-Sonnet-4 高出 5%，在外部安全基准 R-Judge 和 ASSEBench 上也保持了领先表现。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20A11%20MATE%3A%20Policy-Aware%20Security%20Auditing%20for%20Mobile%20Agents%20via%20Synthesis-Driven%20Trajectory%20Learning) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+A11+in%3Atitle)
