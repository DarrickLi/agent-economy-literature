# Multi-Agent Collaboration via Evolving Orchestration

[← 分工与协作](README.md) · **C04** · 执行时动态调度 · 智能体研究

**作者**　Yufan Dang · Chen Qian · Xueheng Luo · Jingru Fan · Zihao Xie · Ruijie Shi · Weize Chen · Cheng Yang · Xiaoyin Che · Ye Tian · Xuantang Xiong · Lei Han · Zhiyuan Liu · Maosong Sun

**发表**　NeurIPS 2025 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.neurips.cc/paper_files/paper/2025/hash/f1320d2e2842169c6fc89dcbd80e94d0-Abstract-Conference.html) · [DOI](https://doi.org/10.52202/085713-5502) · [在线全文](https://proceedings.neurips.cc/paper_files/paper/2025/file/f1320d2e2842169c6fc89dcbd80e94d0-Paper-Conference.pdf) · [BibTeX](../references.bib) `dang2025multiagent`

## 问题背景

当多智能体系统的成员数量和任务复杂度不断上升时，预先写死或静态生成的协作拓扑（如固定链式、树状或全连接网状图）会带来惊人的协调浪费。论文举了一个很扎眼的例子：一个 50 节点的网状多智能体系统，为了写出几百行代码，竟然要跑长达 10 个小时——大量算力都耗在了无效沟通和重复推理上。问题在于，静态拓扑无法根据执行中途冒出来的新状态，动态决定“下一步到底该叫谁出来干活、谁该直接跳过”。

## 这篇论文的方法

论文借用木偶戏的比喻，提出“提线木偶师（Puppeteer）”式的动态演化编排框架：把每个原子智能体抽象为三元组 $a=(m, r, t)$（基座模型、推理策略、外部工具），由一个中心调度策略（Puppeteer）在执行过程中实时拉动或剪断连线：

1. **图展开为序贯决策（Serialized Orchestration）**：直接搜索所有可能的多智能体图拓扑会导致组合爆炸。作者把动态推理图按时间步展开成满足马尔可夫性质的序贯决策过程：每一步 $t$，中心策略 $\pi(S_t, \tau)$ 只看当前聚合的全局状态 $S_t$ 和任务描述 $\tau$，挑选下一个要激活的单个智能体 $a_t$；该智能体执行并更新状态为 $S_{t+1}$，直到选中终止节点或预算耗尽。
2. **基于强化学习的自适应演化**：每完成一轮任务，系统综合最终答案质量与资源消耗给出奖励，用强化学习持续更新中心调度策略。久而久之，调度器会自动学会提拔高效智能体、剪除贡献微弱或成本过高的冗余节点。

在封闭域和开放域多个基准上的实验表明，该方法在取得更高任务准确率的同时显著压低了计算开销。进一步分析演化后的调用轨迹发现，尽管不同任务的最终拓扑并不固定，但性能跃升的核心规律一致：调度器会自发收敛出更紧凑、带局部循环反思的推理结构，去掉大量无效旁支。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20C04%20Multi-Agent%20Collaboration%20via%20Evolving%20Orchestration) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+C04+in%3Atitle)
