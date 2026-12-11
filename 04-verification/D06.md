# zkLLM: Zero Knowledge Proofs for Large Language Models

[← 验证与结算](README.md) · **D06** · 推理证明 · 机制基础

**作者**　Haochen Sun · Jason Li · Hongyang Zhang

**发表**　CCS 2024 · 主会长文 · [CCF A，第 20 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=20)

[正式记录](https://doi.org/10.1145/3658644.3670334) · [在线全文](https://arxiv.org/pdf/2404.16109) · [BibTeX](../references.bib) `sun2024zkllmzero`

## 问题背景

当大模型通过云端 API 对外提供服务，或者监管机构审计某个模型是否真的生成了违法/侵权输出时，会遇到一个两难困境：客户或监管方需要密码学级别的证据，确认收到的回答确实是由承诺的特定大模型算出来的（而不是服务方偷偷换了便宜小模型或事后篡改了文本）；但模型开发者又把训练好的参数当成核心知识产权，不可能把权重直接交出去让人重跑核验。

零知识证明（ZKP）天然适合解决这种“证明算对了但保密权重”的需求，但把传统 ZKP 搬到现代 LLM 上会撞上三堵墙：参数量动辄百亿、通用 ZKP 框架并行度差；大模型里充斥 GELU、SwiGLU 这类非算术激活函数，传统比特拆解开销太大；更重要的是 Transformer 每一层都大量使用多变量 Softmax 注意力机制，以往面向 CNN/MLP 的零知识证明方案几乎都没处理过层内 Softmax。

## 这篇论文的方法

论文提出首个专门面向大语言模型的零知识证明方案 **zkLLM**，通过两项核心密码学协议和全并行 GPU 实现攻克上述瓶颈：

1. **并行张量查表论证 `tlookup`**：为了高效验证 GELU、SwiGLU 等任意非算术张量运算，作者基于 sumcheck 协议设计了面向张量结构的查表论证，把“张量元素都在合法输入—输出表内”转化为单点随机挑战下的有理函数恒等式检查。它在理论上不引入渐近时间或内存额外开销，而且天然契合 GPU 并行计算。
2. **注意力层专用证明协议 `zkAttn`**：因为 Softmax 是多变量函数，直接列全所有输入—输出查表不可行。作者巧妙利用 Softmax 的平移不变性与指数函数的同态分解性质：先用矩阵乘法 sumcheck 证明 $Z = QK^\top$；再对每行减去偏移量 $\hat{z}$ 使指数和为 1，把多变量 Softmax 化为逐元素 $\exp(\cdot)$；接着将数值按 $b$ 进制拆成 $K$ 位，利用 $\exp(-\sum b^k Z^{(k)}) = \prod \exp(-b^k Z^{(k)})$ 对每一项分别套用 `tlookup`，最后只需额外校验每行输出之和等于 1，就彻底绕开了直接验证复杂非算术归一化因子的难题。

借助全并行 CUDA 实现，zkLLM 能够在完全不泄露模型参数的前提下，为高达 130 亿参数的大模型在 1–15 分钟内生成完整推理证明，证明体积不到 200 KB，验证方仅需 1–3 秒即可完成核验。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20D06%20zkLLM%3A%20Zero%20Knowledge%20Proofs%20for%20Large%20Language%20Models) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+D06+in%3Atitle)
