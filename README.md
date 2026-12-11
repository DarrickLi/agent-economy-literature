# Agent Economy 文献库

围绕 **Agent Economy（智能体经济）** 整理的论文库，收录 **2024–2026 年**发表的 **32 篇 CCF A 类论文**，每个方向 8 篇。其中 22 篇直接研究智能体，10 篇研究可迁移的基础机制。

[全部引用 · BibTeX](references.bib)　·　[收录说明](SOURCES.md)　·　[仓库 PDF](pdf/README.md)　·　[贡献与共读](CONTRIBUTING.md)

## 四个主攻方向

| 方向 | 篇数 | 核心关注 | 推荐先读 |
| --- | ---: | --- | --- |
| [身份、授权与声誉](01-identity/README.md) | 8 | 身份凭证、权限控制、多级转委托与声誉建立 | [SAGA](01-identity/A01-SAGA-A-Security-Architecture-for-Governing-AI-Agentic-Systems.md) · [Talk, Judge, Cooperate](01-identity/A02-Talk-Judge-Cooperate-Gossip-Driven-Indirect-Reciprocity-in-Self-Interested-LLM-Agents.md) |
| [发现与匹配](02-discovery/README.md) | 8 | 能力检索、冷启动、路由调度与双边匹配 | [AgentSelect](02-discovery/B01-AgentSelect-Benchmark-for-Narrative-Query-to-Agent-Recommendation.md) · [Strategy Auctions](02-discovery/B04-Scaling-Small-Agents-Through-Strategy-Auctions.md) |
| [分工与协作](03-collaboration/README.md) | 8 | 任务拆解、组织编排、动态调度与协作激励 | [MetaGPT](03-collaboration/C01-MetaGPT-Meta-Programming-for-A-Multi-Agent-Collaborative-Framework.md) · [AgentNet](03-collaboration/C03-AgentNet-Decentralized-Evolutionary-Coordination-for-LLM-based-Multi-Agent-Systems.md) |
| [验证与结算](04-verification/README.md) | 8 | 交付验收、过程核验、分级复核、推理证明与公平结算 | [Agent-as-a-Judge](04-verification/D01-Agent-as-a-Judge-Evaluate-Agents-with-Agents.md) · [x402 支付研究](04-verification/D09-When-HTTP-402-Meets-the-Blockchain-Risks-on-Emerging-x402-Payments.md) |

每篇论文卡片都包含正式出处、全文链接、**问题背景**和**这篇论文的方法**。论文编号保持不变，移出目录的编号留空，方便查找历史讨论。

## 使用方式

- **在线阅读**：进入上方四个方向目录，点击论文标题看笔记，点击「阅读」列直接看 PDF 或原文。仓库内自带 17 篇 CC BY 4.0 许可的 PDF，其余 15 篇链接到官方论文集或作者主页。
- **批量下载**：克隆仓库后，在根目录运行 `python3 tools/fetch.py`（需要 Python 3.9+）可将全文拉取到 `local-pdfs/`；也可以指定编号，例如 `python3 tools/fetch.py A01 B01 C01 D01`。
- **引用与讨论**：[references.bib](references.bib) 可直接导入 Zotero。补充新论文或记笔记见 [贡献与共读](CONTRIBUTING.md)，讨论直接提 [Issue](https://github.com/DarrickLi/agent-economy-literature/issues)。
