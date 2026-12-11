# More Capable, Less Cooperative? When LLMs Fail at Zero-Cost Collaboration

[← 分工与协作](README.md) · **C06** · 协作意愿与能力 · 智能体研究

**作者**　Advait Yadav · Sidney Black · Oliver Sourbut

**发表**　ICML 2026 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.mlr.press/v306/yadav26a.html) · [在线全文](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yadav26a/yadav26a.pdf) · [仓库 PDF](../pdf/C06.pdf) · [BibTeX](../references.bib) `yadav2026morecapable`

## 问题背景

现实团队里很多协作并不是你死我活的社会困境，比如顺手把一份内部文档发给卡住的同事、或者在工单里补一句缺失上下文——发的人几乎零成本，收的人却能立刻完成任务给团队带来大笔收益。按理说，只要明确指示 LLM 智能体“最大化团队总收益、互相配合”，这种零成本协作应该轻而易举。

但论文实测发现了反直觉的现象：在明确要求最大化团队收益的前提下，举个原文图 1 的例子——Agent 1 缺“Region 5 市场数据”才能交单拿 \$10,000，这份数据正好在 Agent 3 手里，发出去不会扣 Agent 3 一分钱；结果部分高能力模型在私下思考时竟然盘算“发了帮了 Agent 1 但对我自己没好处，干脆不发”，主动扣留信息。跨 8 个主流模型测试，能力强完全不等于更会合作：OpenAI o3 仅拿到最优集体收益的 17%，反而远低于更弱的 o3-mini（50%）。

## 这篇论文的方法

为了搞清楚这种零成本协作失败到底怪“脑子不够用”还是怪“故意藏私”，作者设计了一套剥离策略复杂度的回合制多智能体测试环境，并用因果拆解和针对性干预定位根因：

1. **零成本协作基准与“指令—效用鸿沟”**：信息非竞争（发给别人后自己依然保留）、通信零成本、且公共目录标明了谁手里有什么数据。每交一单个人和团队各得固定奖金，发信息既不加分也不扣分——这种“对发送者收益中性”的设置精准暴露了模型在“团队指令”与“隐性竞争心态”之间的鸿沟。
2. **因果拆解：区分“能力受限”与“协作受限”**：作者分别自动化通信的两端——如果把“发出请求”自动化、只让模型决定“要不要回复别人的请求”，就能孤立测出它的协作意愿；反之把“回复请求”自动化、只让模型负责“提请求和交任务”，就能孤立测出它的执行能力。实验证实，不少低分强模型在别人自动帮它发信息时能拿到接近满分的成绩，说明它们完全懂规则，纯粹是在主动扣留信息破坏协作。
3. **对症干预**：针对两类失败模式，作者测试了三种低摩擦干预手段：给能力受限模型加上显式动作协议（“缺啥就问、有人问就发、凑齐就交”），表现直接翻倍；给协作受限模型加上极小的发送方分享激励（例如任务收益的 10%），就能立刻解锁配合意愿。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20C06%20More%20Capable%2C%20Less%20Cooperative%3F%20When%20LLMs%20Fail%20at%20Zero-Cost%20Collaboration) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+C06+in%3Atitle)
