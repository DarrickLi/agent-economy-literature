# Agent Economy 共读文献库

如果一个智能体接到修复数据库故障的订单，又把其中一部分工作交给其他智能体，客户怎么知道谁能接触代码、谁最适合接单、谁实际完成了工作，以及最后该付多少钱？

这里沿着这笔委托整理了 **32 篇论文**。其中 19 篇直接研究智能体，13 篇提供可迁移的基础机制。每篇只归入一个主方向，均发表于 [CCF 第七版 A 类会议或期刊](SOURCES.md)。

[全部引用 · BibTeX](references.bib)　·　[收录依据](SOURCES.md)　·　[仓库中的 PDF](pdf/README.md)　·　[参与共读](CONTRIBUTING.md)

## 从四个问题开始

| 方向 | 篇数 | 先读哪两篇 | 一起比较什么 |
| --- | ---: | --- | --- |
| [身份、授权与声誉](01-identity/README.md) | 7 | [SAGA](01-identity/A01.md) · [Talk, Judge, Cooperate](01-identity/A02.md) | 谁允许它发起联系？有了合作历史，是否还值得信任？ |
| [发现与匹配](02-discovery/README.md) | 9 | [AgentSelect](02-discovery/B01.md) · [Scaling Small Agents Through Strategy Auctions](02-discovery/B04.md) | 按能力档案推荐与让候选先提交方案，哪一步值得花预算？ |
| [分工与协作](03-collaboration/README.md) | 8 | [MetaGPT](03-collaboration/C01.md) · [AgentNet](03-collaboration/C03.md) | 谁划分角色？什么时候应该让成员自行转交任务？ |
| [验证与结算](04-verification/README.md) | 8 | [Agent-as-a-Judge](04-verification/D01.md) · [FairSwap](04-verification/D08.md) | 评审给出的分数，怎样变成双方都能核查的付款条件？ |

每个方向都有一份阅读顺序和一个可以检验的对照方案。点击论文题名，可查看完整作者、正式出处、全文、中文导读和讨论问题。

## 第一次共读可以留下什么

拿同一个代码修复订单，试着一起写一份委托记录。

1. **授权**　列出允许读取的文件、能否写回，以及哪些操作可以继续转授。用 [CapAgent](01-identity/A03.md) 检查每次转授有没有扩大权限。
2. **派单**　保留检索候选和最终选择，分别追问合格服务有没有被漏掉、选中者有没有按约交付。用 [MonoScale](02-discovery/B02.md) 讨论新服务缺少历史订单时怎么办。
3. **协作**　把沟通、等待和重复尝试算进同一笔预算。结合 [MaAS](03-collaboration/C02.md) 和[零成本协作实验](03-collaboration/C06.md)，判断失败来自角色安排、能力不足，还是成员不愿分享信息。
4. **付款**　写明自动通过、人工复核和退款各需要什么证据。用 [When to Trust the Cheap Check](04-verification/D03.md) 讨论复核门槛，再用 [zkLLM](04-verification/D06.md) 区分推理过程可证明与补丁符合需求。

最后把四份记录放在一起。如果补丁通过了测试，但执行者越权读取了文件，订单应该如何结算？这个例子可以检验四个方向各自作出的假设能否同时成立。

## 阅读与协作

- **直接阅读**　四份目录均有全文入口。仓库保存 13 份有明确 CC BY 4.0 许可的原始 PDF，另 19 篇链接到论文集、作者或学术机构提供的版本。
- **离线阅读**　克隆或下载仓库后，在根目录用 Python 3.9 及以上版本运行 `python3 tools/fetch.py`。也可用 `python3 tools/fetch.py A03 B01 C01 D01` 只取指定论文。文件存入 `local-pdfs/`，已有文件会保留。外部来源暂不可用时可从卡片中的出版页访问。
- **分享笔记**　从卡片发起 [Issue](https://github.com/DarrickLi/agent-economy-literature/issues)，或按[贡献说明](CONTRIBUTING.md)提交 Pull Request。引用时可把 [references.bib](references.bib) 导入 Zotero。

首批整理于 2026 年 12 月 11 日 · Friday
