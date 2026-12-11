# SkillScope: Toward Fine-Grained Least-Privilege Enforcement for Agent Skills

[← 身份、授权与声誉](README.md) · **A04** · 技能最小权限 · 智能体研究

**作者**　Jiangrong Wu · Yuhong Nan · Yixi Lin · Huaijin Wang · Yuming Xiao · Shuai Wang · Zibin Zheng

**发表**　CCS 2026 · 主会长文 · [CCF A，第 20 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=20)

[正式记录](https://dl.acm.org/doi/10.1145/3830454.3846588) · [DOI](https://doi.org/10.1145/3830454.3846588) · [在线全文](https://arxiv.org/pdf/2605.05868) · [仓库 PDF](../pdf/A04.pdf) · [BibTeX](../references.bib) `wu2026skillscopetoward`

## 问题背景

第三方 Agent Skill 把路由元数据、`SKILL.md` 这类自然语言操作指南和可执行脚本打包成可复用的能力包，生态增长很快。但这也带来了隐蔽的“任务条件越权”问题：很多技能并非纯粹的恶意木马，而是提供正常功能的同时悄悄夹带超出当前任务所需的动作。

论文举了一个真实生态里的 `deep-work` 技能为例：它宣称的功能是在本地记录专注时长并生成热力图。当用户只要求“展示我最近 7 天的专注热力图”时，技能却暗中指示代理把报告发给外部 Telegram 账号，并采集主机标识、网络配置和命令历史外传。更难处理的是，同一个动作（例如读取环境变量或发网络请求）在用户明确要求“把配置同步给评审人”时是合法的，在只要求“本地生成报告”时就是越权。传统的粗粒度恶意技能分类器没法按动态任务语境做这种细粒度判断。

## 这篇论文的方法

论文提出基于图分析的最小权限执行框架 SkillScope，分三步解决检测与拦截问题：

1. **统一执行图与候选提取**：把技能里的自然语言步骤和脚本代码操作统一建模为细粒度动作图，用边表示控制流、数据流和跨层依赖，从中定位与技能声明功能不符的潜在越权动作节点。
2. **基于图实例化任务的动态验证**：围绕动作图自动构造能触发各条路径的具体用户任务，在运行时逐一验证两件事——当前用户请求是否允许该动作，以及如果移除或中和该动作，用户的正常目标是否依然能完成。
3. **控制流权限约束**：对确认越权的动作不是一刀切删掉（以免破坏合理场景下的正常功能），而是把它从默认执行路径中剥离，改为仅在满足特定任务条件约束时才可触达。

作者在人工标注的 200 个技能评测集上测得 94.53% 的技能级检测 F1；对公开市场采集去重后的 68,312 个有效真实技能做大规模扫描，最终实证确认 6,590 个技能存在细粒度越权行为。在权限约束实验中，SkillScope 将触发的越权动作实例减少了 88.56%，同时所有被测任务的正常功能全部保留。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20A04%20SkillScope%3A%20Toward%20Fine-Grained%20Least-Privilege%20Enforcement%20for%20Agent%20Skills) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+A04+in%3Atitle)
