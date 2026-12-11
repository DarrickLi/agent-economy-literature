# Shapley-Coop: Credit Assignment for Emergent Cooperation in Self-Interested LLM Agents

[← 分工与协作](README.md) · **C09** · 边际贡献与收益分配 · 智能体研究

**作者**　Yun Hua · Haosheng Chen · Shiqin Wang · Wenhao Li · Xiangfeng Wang · Jun Luo

**发表**　NeurIPS 2025 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.neurips.cc/paper_files/paper/2025/hash/80164880902980257ef58412322fc374-Abstract-Conference.html) · [DOI](https://doi.org/10.52202/085713-2965) · [在线全文](https://proceedings.neurips.cc/paper_files/paper/2025/file/80164880902980257ef58412322fc374-Paper-Conference.pdf) · [BibTeX](../references.bib) `hua2025shapleycoop`

## 问题背景

在没有固定流程和中心强令的开放环境里，每个智能体只关心自己的局部收益，很容易卡在收益错配的困境中。论文开头给了一个非常直观的“密室逃脱”例子：两名智能体合作逃生，必须由一个人付出 $-1$ 的代价留在原地拉动机关，另一个人才能开门出去拿到 $+10$ 的奖励。如果奖励全归逃出去的人，谁也不愿当那个拉机关的“冤大头”，结果两人谁都不动，集体收益归零。类似情况在软件开发团队里也很常见：找出致命 bug 的测试员没有提交最终上线代码，但项目成功离不开他。

已有的多智能体协作方案要么靠硬规则限制自主性、要么靠固定角色、要么默认所有成员目标天然一致，缺少一套能让自利智能体通过合理定价与公平分账自发合作起来的信用分配机制。

## 这篇论文的方法

论文借鉴人类社会里的雇佣合约、分包和合作博弈理论，提出 **Shapley-Coop** 协作框架，把“任务中的理性报价协商”和“任务后的按边际贡献分账”打通：

1. **Shapley 思维链（Shapley Chain-of-Thought）**：引入合作博弈中的 Shapley 值，通过衡量每个成员加入所有可能子联盟时带来的平均边际贡献，为看似不对称的付出定价。还是以密室逃脱为例：没有对方配合，单独一人收益都是 0，两人合力净赚 $+9$，算下来两人的 Shapley 值同为 $4.5$；因此拿到 $+10$ 奖励的逃生者应当向付出 $-1$ 的拉机关者转移支付 $5.5$，最终双方净收益都是 $4.5$，各自都有动力立刻合作。
2. **结构化协商协议与事后收益再分配**：任务执行前与执行中，智能体利用 Shapley 思维链估算不同行动方案会给谁带来多大增量收益，并据此提出补偿条件、开展结构化议价匹配；任务结束后，再依据真实执行记录估计不同成员组合的贡献，按 Shapley 值完成透明的收益再分配。

作者在密室逃脱、多步团战游戏（Raid Battle Game）和 ChatDEV 软件开发模拟三个场景上，系统对比了不协商、普通协商、短期估计与完整 Shapley-Coop 四种设置。实验表明，普通口头协商很难解决收益分配冲突，而 Shapley-Coop 能稳定促成自发协作，并在复杂多步软件开发中准确反映各成员的实际贡献。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20C09%20Shapley-Coop%3A%20Credit%20Assignment%20for%20Emergent%20Cooperation%20in%20Self-Interested%20LLM%20Agents) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+C09+in%3Atitle)
