<a href="https://dochaoing.github.io/">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/mason.png">
    <img width="100%" src="assets/mason.svg" alt="Mason.Chen · AI Systems Engineer · 分布式系统 / 大模型推理架构 / AI 基础设施">
  </picture>
</a>

<a href="https://dochaoing.github.io/ChaoInfer/"><img width="100%" height="208" src="assets/infer.svg" alt="ChaoInfer 推理调度模拟：每格 8 MiB，青色是请求私有页，粉色是前缀缓存，深紫色为空闲。点击追踪请求。"></a>

<p align="center">
  <a href="https://dochaoing.github.io/lab/"><img width="23%" height="44" src="assets/nav-lab.svg" alt="在线实验"></a>
  <a href="https://dochaoing.github.io/notes/llm-comparison/"><img width="23%" height="44" src="assets/nav-models.svg" alt="大模型选型图"></a>
  <a href="https://dochaoing.github.io/archives/"><img width="23%" height="44" src="assets/nav-notes.svg" alt="技术笔记"></a>
  <a href="https://dochaoing.github.io/subscribe/"><img width="23%" height="44" src="assets/nav-rss.svg" alt="订阅更新"></a>
</p>

### 开源实现

**[ChaoInfer · Java 推理网关](https://github.com/DoChaoing/ChaoInfer/tree/main/gateway)**　[回放 288 次本机实测](https://dochaoing.github.io/ChaoInfer/#gateway)。队列缩短后，成功请求的首段文本 P95 从 221 降到 77 毫秒，[为什么一半请求没拿到回答？](https://dochaoing.github.io/lab/gateway-queue/)

**[ChaoInfer · 显存模拟](https://github.com/DoChaoing/ChaoInfer)**　[第 28 步](https://dochaoing.github.io/ChaoInfer/)，还有一个并发名额，7 号请求却差 39 页显存。到[第 36 步](https://dochaoing.github.io/ChaoInfer/?step=36&cell=0&request=7)，它和 1 号请求共享了哪些页？

**[Tiled Attention](https://github.com/DoChaoing/chaoblog/blob/develop/source/lab/files/attention/tiled.wgsl)**　每个工作组处理 16 行 Query，逐块读入 K、V。用 [CPU 参考实现](https://github.com/DoChaoing/chaoblog/blob/develop/source/lab/files/attention/core.js)逐项校验 GPU 输出。

**[Agent Recovery](https://github.com/DoChaoing/agent-recovery)**　在工具提交前后强制结束进程。4 个故障点 × 3 种恢复策略，验证重放时的幂等性。

**[Chao Lab](https://github.com/DoChaoing/chao-lab)**　在数据库提交后、消息确认前杀掉消费者。用 9 条 Apache Pulsar 交付记录，区分消息重投和业务补发。

### 交互实验

<a href="https://dochaoing.github.io/lab/attention/"><img width="100%" height="208" src="assets/attention.svg" alt="在浏览器运行 WebGPU 分块注意力内核：逐块计算在线 Softmax，用 CPU 双精度参考检查每个输出。"></a>

<p align="center">
  <a href="https://dochaoing.github.io/lab/agent-steps/#play"><img width="49%" height="104" src="assets/lab-agent.svg" alt="Agent 工具调用编排：smolagents 走 2 步，发起 6 次查询"></a>
  <a href="https://dochaoing.github.io/lab/retry-budget/#play"><img width="49%" height="104" src="assets/lab-systems.svg" alt="多层重试放大：持续模拟 429，4 轮业务尝试触发 12 次传输"></a><br>
  <a href="https://dochaoing.github.io/lab/retrieval-evidence/#play"><img width="49%" height="104" src="assets/lab-retrieval.svg" alt="RAG 评测：Hit@2 命中，证据覆盖率只有 50%"></a>
  <a href="https://dochaoing.github.io/lab/kv-budget/#play"><img width="49%" height="104" src="assets/lab-inference.svg" alt="GQA 显存预算：8 GiB KV Cache 理论上可容纳 8 路 8K 序列"></a>
</p>

专题：[智能体](https://dochaoing.github.io/agent/) · [系统架构](https://dochaoing.github.io/systems/) · [检索](https://dochaoing.github.io/retrieval/) · [推理](https://dochaoing.github.io/inference/)

<details>
<summary>只报修一次，怎么开了两张工单？</summary>

你让 AI 助手报修空调。维修系统已经接单，助手却在收到回复前崩溃了。重启后，它又提交了一遍，维修系统就开了第二张单。

可要是助手在发出请求前就崩溃了，放弃重试又会漏单。

我的做法是先给这次报修分配一个编号。**自动重试用原编号，用户再次报修才换新编号。** 维修系统把编号和工单一起保存，再收到同一编号就返回原来的工单。

<a href="https://dochaoing.github.io/#agent-recovery"><img width="100%" height="124" src="assets/recovery-runs.svg" alt="对比两种崩溃情况：带原编号重试，都只生成一张工单。点开模拟。"></a>

[模拟重启](https://dochaoing.github.io/#agent-recovery) · [实验报告](https://dochaoing.github.io/lab/agent-recovery/) · [运行记录](https://github.com/DoChaoing/agent-recovery/blob/main/results.json)

另外两个实验：

- 同一条报修消息送达三次，会开几张单？[查看 Pulsar 投递记录](https://dochaoing.github.io/lab/pulsar-ack/) · [Spring 事务与 Outbox](https://dochaoing.github.io/notes/spring-agent-outbox/)
- 下周空调又坏了，报修内容一模一样，系统怎么认出这是新请求？[试试四种去重方法](https://dochaoing.github.io/#agent-retry) · [实验报告](https://dochaoing.github.io/lab/agent-retry/) · [源码](https://github.com/DoChaoing/chao-lab/blob/main/01-agent-retry/lab.py)

</details>
