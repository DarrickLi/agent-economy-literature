# Agent Economy 文献库

围绕 **Agent Economy（智能体经济）** 整理的论文库，目前收录 **32 篇** CCF 第七版 A 类会议和期刊论文，涵盖 19 篇智能体研究与 13 篇可迁移的基础机制工作。

[全部引用 · BibTeX](references.bib)　·　[收录说明](SOURCES.md)　·　[仓库 PDF](pdf/README.md)　·　[贡献与共读](CONTRIBUTING.md)

## 四个主攻方向

| 方向 | 篇数 | 核心关注 | 推荐先读 |
| --- | ---: | --- | --- |
| [身份、授权与声誉](01-identity/README.md) | 7 | 身份凭证、权限控制、多级转委托与声誉建立 | [SAGA](01-identity/A01.md) · [Talk, Judge, Cooperate](01-identity/A02.md) |
| [发现与匹配](02-discovery/README.md) | 9 | 能力检索、冷启动、路由调度与双边匹配 | [AgentSelect](02-discovery/B01.md) · [Strategy Auctions](02-discovery/B04.md) |
| [分工与协作](03-collaboration/README.md) | 8 | 任务拆解、组织编排、动态调度与协作激励 | [MetaGPT](03-collaboration/C01.md) · [AgentNet](03-collaboration/C03.md) |
| [验证与结算](04-verification/README.md) | 8 | 交付验收、过程核验、分级复核、推理证明与公平结算 | [Agent-as-a-Judge](04-verification/D01.md) · [FairSwap](04-verification/D08.md) |

每篇论文卡片都包含正式出处、全文链接、**问题背景**和**这篇论文的方法**。

## 使用方式

- **在线阅读**：进入上方四个方向目录，点击论文标题看笔记，点击「阅读」列直接看 PDF 或原文。仓库内自带 13 篇 CC BY 4.0 许可的 PDF，其余 19 篇链接到官方论文集或作者主页。
- **批量下载**：克隆仓库后，在根目录运行 `python3 tools/fetch.py`（需要 Python 3.9+）可将全文拉取到 `local-pdfs/`；也可以指定编号，例如 `python3 tools/fetch.py A01 B01 C01 D01`。
- **引用与讨论**：[references.bib](references.bib) 可直接导入 Zotero。补充新论文或记笔记见 [贡献与共读](CONTRIBUTING.md)，讨论直接提 [Issue](https://github.com/DarrickLi/agent-economy-literature/issues)。
