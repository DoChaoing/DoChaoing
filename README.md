<a href="https://dochaoing.github.io/">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/night.png">
    <img width="100%" src="assets/night.svg" alt="Chao Lab · AI 系统工程：源码阅读、架构笔记、可复现实验">
  </picture>
</a>

<p align="center">
  <a href="https://dochaoing.github.io/"><b>技术博客</b></a>　·　
  <a href="https://dochaoing.github.io/lab/"><b>交互实验室</b></a>　·　
  <a href="https://dochaoing.github.io/archives/"><b>全部文章</b></a>　·　
  <a href="https://dochaoing.github.io/subscribe/"><b>订阅更新</b></a>
</p>

### 四道题，动手试一试

<a href="https://dochaoing.github.io/agent/"><img align="middle" width="120" height="30" src="assets/track-agent.svg" alt="Agent · 智能体工程"></a>　[Agent 只走两步，为什么查了六次？](https://dochaoing.github.io/lab/agent-steps/#play)

<a href="https://dochaoing.github.io/systems/"><img align="middle" width="120" height="30" src="assets/track-systems.svg" alt="Systems · AI 系统架构"></a>　[应用只尝试四次，SDK 怎么发了十二次请求？](https://dochaoing.github.io/lab/retry-budget/#play)

<a href="https://dochaoing.github.io/retrieval/"><img align="middle" width="120" height="30" src="assets/track-retrieval.svg" alt="Retrieval · 检索与知识工程"></a>　[检索命中率 100%，哪道题还缺一半证据？](https://dochaoing.github.io/lab/retrieval-evidence/#play)

<a href="https://dochaoing.github.io/inference/"><img align="middle" width="120" height="30" src="assets/track-inference.svg" alt="Inference · 大模型推理"></a>　[留给 KV Cache 的 8 GiB 能撑几路对话？](https://dochaoing.github.io/lab/kv-budget/#play)

### 开源项目

**[agent-recovery](https://github.com/DoChaoing/agent-recovery)**　工具提交后，Agent 还没记下工单号就崩溃了。用两个 SQLite 库和 12 组进程退出记录，验证何时能安全重试。 [回放故障 →](https://dochaoing.github.io/#agent-recovery)

**[chao-lab](https://github.com/DoChaoing/chao-lab)**　沿着一张工单追踪工具重试、Pulsar 重投和应用补发。对照 9 条真实交付记录，找出消息 ID 的去重边界。 [查看记录 →](https://dochaoing.github.io/lab/pulsar-ack/)

<details>
<summary>一个反例：两张工单，为什么也可能做错了？</summary>

用户发起建单，第一次超时后系统自动重试，随后用户又明确要求再建一张。正确结果是两张。

| 三次调用使用的操作号 | 收到的回复 | 实际结果 |
| --- | --- | --- |
| 1、1、2 | 超时、1、2 | 重试找回原单，新确认拿到新单 |
| 1、2、2 | 超时、2、2 | 重试多建一张，新确认却被吞掉 |

两组的数据库行数完全相同。要发现这个错误，需要逐次核对操作号和返回的工单号。

[源码](https://github.com/DoChaoing/chao-lab/blob/main/01-agent-retry/lab.py) · [回放四种去重策略](https://dochaoing.github.io/#agent-retry) · [完整实验](https://dochaoing.github.io/lab/agent-retry/)

</details>
