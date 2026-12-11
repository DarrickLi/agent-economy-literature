# 验证与结算

[← 首页](../README.md) · [收录标准](../SOURCES.md) · [全部引用](../references.bib)

**怎样判定履约，发生争议时凭什么付款？**

客户收到补丁后，还有三个问题。它通过了哪些测试？服务方是否按承诺调用了指定模型？如果双方对结果有分歧，什么证据可以让托管账户付款或退款？

## 建议读法

先读 D01 和 D02，比较按需求验收交付物与逐步评审推理轨迹。D03–D05 讨论昂贵复核如何分配、怎样鼓励评审认真报告。D06–D08 分别追问计算能否证明、服务如何收费、争议如何裁决。

## 论文目录

点击题名打开中文导读、作者、正式记录和共读问题。最后一列可直接阅读原文。

| 编号 | 论文 | 发表 | 主题 | 关联 | 阅读 |
| --- | --- | --- | --- | --- | --- |
| D01 | [Agent-as-a-Judge: Evaluate Agents with Agents](D01.md) | ICML 2025 | 交付验收 | 智能体研究 | [PDF](../pdf/D01.pdf) |
| D02 | [MAS-ProVe: Understanding the Process Verification of Multi-Agent Systems](D02.md) | ICML 2026 | 过程核验 | 智能体研究 | [PDF](../pdf/D02.pdf) |
| D03 | [When to Trust the Cheap Check: Weak and Strong Verification for Reasoning](D03.md) | ICML 2026 | 分级复核 | 机制基础 | [PDF](../pdf/D03.pdf) |
| D04 | [Optimal Spot-Checking for Improving Evaluation Accuracy of Peer Grading Systems](D04.md) | AAAI 2018 | 策略性抽查 | 机制基础 | [全文](https://cdn.aaai.org/ojs/11336/11336-13-14864-1-2-20201228.pdf) |
| D05 | [Stochastically Dominant Peer Prediction](D05.md) | NeurIPS 2025 | 互评激励 | 机制基础 | [全文](https://proceedings.neurips.cc/paper_files/paper/2025/file/dec884800bd9b7143fde9ee5cfcb8142-Paper-Conference.pdf) |
| D06 | [zkLLM: Zero Knowledge Proofs for Large Language Models](D06.md) | CCS 2024 | 推理证明 | 机制基础 | [全文](https://arxiv.org/pdf/2404.16109) |
| D07 | [Zero-Knowledge Contingent Payments Revisited: Attacks and Payments for Services](D07.md) | CCS 2017 | 服务付款 | 机制基础 | [全文](https://acmccs.github.io/papers/p229-campanelliA.pdf) |
| D08 | [FairSwap: How To Fairly Exchange Digital Goods](D08.md) | CCS 2018 | 争议与结算 | 机制基础 | [全文](https://opencryptology.org/2018/740.pdf) |

## 可以一起做的对照

对同一批补丁比较自动验收、随机抽查和按置信度复核。记录误付、误拒、复核成本和结算时延。再把判定器换成同源模型，检查误差是否集中在同一类订单。

这是从文献延伸出的讨论方案，尚未执行。

[参与共读](../CONTRIBUTING.md) · [下一方向 · 身份、授权与声誉](../01-identity/README.md)
