# MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework

[← 分工与协作](README.md) · **C01** · 固定角色与流程 · 智能体研究

**作者**　Sirui Hong · Mingchen Zhuge · Jonathan Chen · Xiawu Zheng · Yuheng Cheng · Jinlin Wang · Ceyao Zhang · Zili Wang · Steven Ka Shing Yau · Zijuan Lin · Liyang Zhou · Chenyu Ran · Lingfeng Xiao · Chenglin Wu · Jürgen Schmidhuber

**发表**　ICLR 2024 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.iclr.cc/paper_files/paper/2024/hash/6507b115562bb0a305f1958ccc87355a-Abstract-Conference.html) · [在线全文](https://proceedings.iclr.cc/paper_files/paper/2024/file/6507b115562bb0a305f1958ccc87355a-Paper-Conference.pdf) · [BibTeX](../references.bib) `hong2024metagptmeta`

## 问题背景

早期的多智能体框架大多采用自由对话的角色扮演方式，把多个 LLM 简单串联起来。但在软件工程这类长链条复杂任务上，纯自然语言对话很容易出两个问题：一是代理之间会陷入客套废话或死循环（比如产品经理和架构师互相寒暄“你好吗”“吃午饭了吗”），二是前一个环节的细微幻觉会在多轮自由聊天里不断放大，最后产出的代码接口对不上、逻辑自相矛盾、根本跑不起来。

## 这篇论文的方法

MetaGPT 的核心思路是把人类软件公司成熟的标准作业流程（SOP）编码成多智能体的硬约束，用“流水线 + 结构化交接”取代自由聊天：

1. **角色分工与结构化中间产物**：把软件开发拆成产品经理、架构师、项目经理、工程师等明确角色。每个角色不能只输出自由文本，必须按固定格式交付中间产物——例如产品经理先输出标准化的产品需求文档（PRD），架构师据此画出系统接口规范、文件结构与流程图，工程师再按接口写代码，最大程度消除交接歧义。
2. **基于共享消息池的发布—订阅通信**：代理之间不靠混乱的点对点群聊，而是把结构化文档发布到全局消息池，其他角色按自己的职责订阅关心的消息，避免上下文被无关对话污染。
3. **带可执行反馈的迭代调试**：工程师写完初版代码后直接运行测试，一旦报错，再回查记忆中的 PRD、系统设计和代码文件自动定位并修改。

在 HumanEval 和 MBPP 代码生成基准上，MetaGPT 分别达到 85.9% 和 87.7% 的 Pass@1（其中可执行反馈机制单独就在 MBPP 上带来了 5.4% 的绝对提升）；在复杂软件项目生成对比中，相对 AutoGPT、AgentVerse、ChatDev 等框架实现了更高的任务完成率与代码一致性。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20C01%20MetaGPT%3A%20Meta%20Programming%20for%20A%20Multi-Agent%20Collaborative%20Framework) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+C01+in%3Atitle)
