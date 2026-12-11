# Autonomous Agents for Collaborative Task under Information Asymmetry

[← 分工与协作](README.md) · **C05** · 私有信息与沟通成本 · 智能体研究

**作者**　Wei Liu · Chenxi Wang · Yifei Wang · Zihao Xie · Rennai Qiu · Yufan Dang · Zhuoyun Du · Weize Chen · Cheng Yang · Chen Qian

**发表**　NeurIPS 2024 · 主会长文 · [CCF A，第 57 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=57)

[正式记录](https://proceedings.neurips.cc/paper_files/paper/2024/hash/0534abc9e6db91683d82186ef0d68202-Abstract-Conference.html) · [DOI](https://doi.org/10.52202/079017-0090) · [在线全文](https://proceedings.neurips.cc/paper_files/paper/2024/file/0534abc9e6db91683d82186ef0d68202-Paper-Conference.pdf) · [BibTeX](../references.bib) `liu2024autonomousagents`

## 问题背景

过去的多智能体系统（如虚拟软件公司、虚拟医院）通常假设所有代理共享同一份全局上下文，合起来服务单个用户。但当场景扩展到多用户真实协作时，情况完全变了——例如 Alice 和 Bob 各自的助理要帮所有人敲定一次多人会议时间，或者在《老友记》人物网络中让不同角色的代理拼凑一件各自只知道一部分线索的事件。

此时每个智能体只能看到自己主人的私有信息，形成严重的信息不对称。因为人类数据涉及隐私且实时变化，既不能粗暴地把所有人的聊天记录和日程全汇到一个中心池子里，也不能指望靠预训练或角色扮演提示词凭空猜出别人手里的信息。

## 这篇论文的方法

论文提出信息型多智能体系统 iAgents，把现实中的人类社交网络直接镜像成智能体通信网络，让代表不同用户的智能体通过主动问询来消除信息不对称：

1. **InfoNav 通信导航推理**：面对分散在几十上百人手里的信息，盲目群发会带来巨大通信开销。InfoNav 让代理显式建模自己和邻近节点的心智与信息分布状态，推理“当前缺哪条线索、社交网络里谁最可能知道、该怎么发问”，从而定向导航多轮对话。
2. **混合记忆机制（Mixed Memory）**：每个代理把对应人类用户的历史消息与私有信息组织成混合记忆结构，在收到其他代理询问时能够快速、准确地检索出相关事实并组织回复。
3. **InformativeBench 基准**：作者构建了首个专门评测信息不对称协作的基准，涵盖大型社交网络信息搜寻和小网络上的分布式推理任务。

实验显示，iAgents 能够在包含 140 个人物、588 条社交关系的网络中，自主发起超过 30 轮跨代理对话，在 3 分钟内从近 70,000 条分散消息里精准搜集线索并完成任务；同时基准测试也揭示了这一方向的难度——当时最强的商业大模型在 InformativeBench 上的平均准确率仅为 50.48%，最难子任务只有 22.8%。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20C05%20Autonomous%20Agents%20for%20Collaborative%20Task%20under%20Information%20Asymmetry) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+C05+in%3Atitle)
