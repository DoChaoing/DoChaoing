<a href="https://dochaoing.github.io/">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/mason.png">
    <img width="100%" src="assets/mason.svg" alt="Mason.Chen · Chao Lab · 从 Java 系统架构到 AI 系统工程">
  </picture>
</a>

我是 Mason，写了十年 Java。现在我用可复现的实验研究 **AI 应用的可靠性和推理成本**。

[大模型选型图](https://dochaoing.github.io/notes/llm-comparison/) · [文章](https://dochaoing.github.io/archives/) · [在线实验](https://dochaoing.github.io/lab/) · [订阅](https://dochaoing.github.io/subscribe/)

### 点开实验，改个参数看结果

<p align="center">
  <a href="https://dochaoing.github.io/lab/agent-steps/#play"><img width="49%" height="88" src="assets/lab-agent.svg" alt="AI 助手只走两步，为什么查了六次表？"></a>
  <a href="https://dochaoing.github.io/lab/retry-budget/#play"><img width="49%" height="88" src="assets/lab-systems.svg" alt="开启自动重试后，会发出多少次请求？"></a><br>
  <a href="https://dochaoing.github.io/lab/retrieval-evidence/#play"><img width="49%" height="88" src="assets/lab-retrieval.svg" alt="搜到了相关文档，回答问题的证据就齐了吗？"></a>
  <a href="https://dochaoing.github.io/lab/kv-budget/#play"><img width="49%" height="88" src="assets/lab-inference.svg" alt="8 GiB 缓存能同时支持几路对话？"></a>
</p>

专题：[智能体](https://dochaoing.github.io/agent/) · [系统架构](https://dochaoing.github.io/systems/) · [检索](https://dochaoing.github.io/retrieval/) · [推理](https://dochaoing.github.io/inference/)

### 开源项目

**[agent-recovery](https://github.com/DoChaoing/agent-recovery)**　AI 助手崩溃后，怎么继续完成任务，又避免重复操作？我用 12 组实验对比了三种恢复方式。

**[chao-lab](https://github.com/DoChaoing/chao-lab)**　用 Python、SQLite 和 Apache Pulsar 复现请求超时、消息重复投递等故障。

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
