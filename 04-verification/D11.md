# Atomic and Fair Data Exchange via Blockchain

[← 验证与结算](README.md) · **D11** · 数据交付与原子结算 · 机制基础

**作者**　Ertem Nusret Tas · István András Seres · Yinuo Zhang · Márk Melczer · Mahimna Kelkar · Joseph Bonneau · Valeria Nikolaenko

**发表**　CCS 2024 · 主会长文 · [CCF A，第 20 页](https://www.ccf.org.cn/ccf/contentcore/resource/download?ID=112CF3BF7E1140ACEB271ADAED12A67ADFABB8FF099E40C2759502A85C8A281F#page=20)

[正式记录](https://dl.acm.org/doi/10.1145/3658644.3690248) · [DOI](https://doi.org/10.1145/3658644.3690248) · [在线全文](https://opencryptology.org/2024/418.pdf) · [BibTeX](../references.bib) `tas2024atomicand`

## 问题背景

在数据市场或以太坊 Proto-Danksharding（EIP-4844，链上数据过期后仅保留 KZG 承诺，用户需向全节点花钱买回历史数据）等场景中，买卖双方互不信任：买方手里只有一个简短的数据承诺 $C$，怕付了钱拿到假文件；卖方怕交了文件收不到钱。如果最简单粗暴地让卖方把整个文件上传到智能合约上核对承诺再领钱，成本根本扛不住——论文测算，在以太坊上仅通过 `calldata` 上传 1 MB 数据就要花费约 \$2,100。现有的存储证明也只激励“存着不丢”，却不激励节点响应下载。

## 这篇论文的方法

论文提出基于区块链的原子公平数据交换协议（FDE）以及核心密码学原语——**承诺密钥下的可验证加密（VECK）**，把海量数据留在链下传输，只把“公开一次性解密密钥”与“放款”绑定在同一笔链上结算中，流程分为四步：

1. **发布交易条款与密钥承诺**：卖方先向智能合约提交价格、买方地址以及一次性解密密钥 `sk` 对应的公开验证密钥 `vk`。
2. **链下发送密文与 VECK 证明**：卖方在链下把数据加密成密文发给买方，同时附带一份 VECK 证明——向买方证实这些密文确实是用 `vk` 承诺的密钥加密的，而且解密后一定与双方约定的 KZG 多项式承诺 $C_\phi$ 一致。
3. **买方验明后上链锁款**：买方在本地核验完 VECK 证明（确信只要拿到 `sk` 就一定能解出真数据）后，才把货款锁进智能合约。
4. **交密钥领款或超时退款**：卖方在合约里公开与 `vk` 匹配的 `sk` 即可立刻领走货款，买方同步从链上读出 `sk` 解密得到完整明文；如果卖方逾期不交密钥，买方直接取回锁定资金。

作者利用“密钥与密文同生且只用一次”的特性，基于指数 ElGamal（对称版）和 Paillier（公钥版）给出了两种高效 VECK 构造。整个协议的链上通信量恒定为常数级（仅 3 个签名、1 个验证密钥和 1 个密钥），与文件大小无关，还支持只购买数据子集以及多买方预处理摊销，并在以太坊开源原型上验证了其实用性。

[发起讨论](https://github.com/DarrickLi/agent-economy-literature/issues/new?template=reading.md&title=%5B%E8%AE%A8%E8%AE%BA%5D%20D11%20Atomic%20and%20Fair%20Data%20Exchange%20via%20Blockchain) · [查看已有讨论](https://github.com/DarrickLi/agent-economy-literature/issues?q=is%3Aissue+D11+in%3Atitle)
