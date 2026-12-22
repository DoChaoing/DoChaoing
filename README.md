<a href="https://dochaoing.github.io/">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/mason.png">
    <img width="100%" src="assets/mason.svg" alt="Mason.Chen · Chao Lab · 从 Java 系统架构到 AI 系统工程">
  </picture>
</a>

<p align="center">
  <a href="https://dochaoing.github.io/archives/"><b>技术文章</b></a>　·　
  <a href="https://dochaoing.github.io/lab/"><b>在线实验</b></a>　·　
  <a href="https://dochaoing.github.io/subscribe/"><b>订阅更新</b></a>
</p>

### Agent 崩溃后，该重试吗？

在 **[agent-recovery](https://github.com/DoChaoing/agent-recovery)** 里，我选了两个崩溃点：调用工具前和工单提交后。两份日志都停在 `dispatching`。

<a href="https://dochaoing.github.io/#agent-recovery"><img width="100%" height="124" src="assets/recovery-runs.svg" alt="切换故障点。调用前退出：重启时 0 张工单，无键重试和同键重试后均为 1 张。提交后退出：重启时 1 张，无键重试后 2 张，同键重试后 1 张。"></a>

我用**业务操作号做幂等键**，让工单服务在同一事务里保存操作号和工单。沿用原号重试，没建就补建，建过就返回原单号。

[切换故障点](https://dochaoing.github.io/#agent-recovery) · [12 组原始记录](https://github.com/DoChaoing/agent-recovery/blob/main/results.json) · [实验报告](https://dochaoing.github.io/lab/agent-recovery/)

### Pulsar 重投与应用补发

在 **[chao-lab](https://github.com/DoChaoing/chao-lab)** 里，Pulsar 重投沿用原消息 ID，应用补发会换 ID。按消息 ID 去重，最终建了 **2 张**工单；按操作号去重，只有 **1 张**。

[核对 9 次交付](https://dochaoing.github.io/lab/pulsar-ack/) · [Spring 事务与 Outbox](https://dochaoing.github.io/notes/spring-agent-outbox/)

<details>
<summary>建够了两张，为什么还会漏单？</summary>

用户发起建单，第一次超时后系统自动重试，随后用户又明确要求再建一张。正确结果是两张。

- 操作号 `1 → 1 → 2`，回复是 `超时 → 1 → 2`。重试找回原单，新确认拿到新单。
- 操作号 `1 → 2 → 2`，回复是 `超时 → 2 → 2`。重试多建一张，新确认却被吞掉。

两组的数据库行数完全相同。要发现这个错误，需要逐次核对操作号和返回的工单号。

[源码](https://github.com/DoChaoing/chao-lab/blob/main/01-agent-retry/lab.py) · [回放四种去重策略](https://dochaoing.github.io/#agent-retry) · [完整实验](https://dochaoing.github.io/lab/agent-retry/)

</details>

### 在线实验：试着改一组参数

<p align="center">
  <a href="https://dochaoing.github.io/lab/agent-steps/#play"><img width="49%" height="88" src="assets/lab-agent.svg" alt="Agent：只走两步，为什么查了六次？"></a>
  <a href="https://dochaoing.github.io/lab/retry-budget/#play"><img width="49%" height="88" src="assets/lab-systems.svg" alt="Systems：应用尝试四轮，SDK 怎么发出了十二次请求？"></a><br>
  <a href="https://dochaoing.github.io/lab/retrieval-evidence/#play"><img width="49%" height="88" src="assets/lab-retrieval.svg" alt="Retrieval：检索全命中，为什么还缺一半证据？"></a>
  <a href="https://dochaoing.github.io/lab/kv-budget/#play"><img width="49%" height="88" src="assets/lab-inference.svg" alt="Inference：留给 KV Cache 的 8 GiB 能撑几路对话？"></a>
</p>

<p align="center">
  <a href="https://dochaoing.github.io/agent/">智能体</a> ·
  <a href="https://dochaoing.github.io/systems/">系统架构</a> ·
  <a href="https://dochaoing.github.io/retrieval/">检索</a> ·
  <a href="https://dochaoing.github.io/inference/">推理</a>
</p>
