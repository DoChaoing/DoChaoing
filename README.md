<a href="https://dochaoing.github.io/">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/chao-lab.png">
    <img width="100%" src="assets/chao-lab.svg" alt="Chao Lab · 分布式系统与 AI 工程，访问技术博客">
  </picture>
</a>

### Agent 超时重试，工单建了几张？

我模拟建单后响应丢失。Agent 换调用 ID 重试，用户随后又要一张相同的工单。**预期共两张。**

<a href="https://dochaoing.github.io/lab/agent-retry/"><img src="assets/compare.svg" width="100%" alt="Python 和 SQLite 实测：按调用 ID 去重建了 3 张，按请求参数建了 1 张，按业务操作 ID 建了 2 张。点击阅读完整实验。"></a>

<p align="center">
  <a href="https://github.com/DoChaoing/chao-lab/blob/main/01-agent-retry/lab.py"><img src="assets/source.svg" width="23%" alt="查看源码"></a>
  <a href="https://dochaoing.github.io/#agent-retry"><img src="assets/replay.svg" width="23%" alt="在线回放"></a>
  <a href="https://dochaoing.github.io/lab/agent-retry/"><img src="assets/report.svg" width="23%" alt="完整实验"></a>
  <a href="https://dochaoing.github.io/subscribe/"><img src="assets/rss.svg" width="23%" alt="订阅更新"></a>
</p>

<details>
<summary>为什么操作 ID 能同时防止重复和漏单？</summary>

重试沿用原操作 ID，用户再次确认才分配新 ID。实验中，工单和操作 ID 在同一个 SQLite 事务里提交。第三方服务不支持幂等或查单时，单靠 Agent 本地记录无法保证只执行一次。

</details>

### 继续追踪这张工单

<a href="https://github.com/DoChaoing/agent-recovery"><img align="middle" src="assets/recovery.svg" alt="Agent Recovery 源码"></a>　工具提交后进程退出，重启时该不该再执行？4 个退出点，12 组实测。

<a href="https://github.com/DoChaoing/chao-lab"><img align="middle" src="assets/lab.svg" alt="Chao Lab 实验仓库"></a>　消费者提交后没来得及 ACK。用 9 条 Pulsar 交付记录区分重投与补发。
