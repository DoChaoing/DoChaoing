# Chao / DoChaoing

**Java · 分布式系统 · AI 工程**　 [技术博客](https://dochaoing.github.io/) · [实验室](https://github.com/DoChaoing/chao-lab) · [订阅更新](https://dochaoing.github.io/atom.xml)

写了十年 Java，主要做架构，曾在团队中引入 Apache Pulsar 和 Spring 相关组件。现在我把做分布式系统时习惯问的几个问题带进了 AI 应用：**谁能重试？哪里会重复执行？进程重启后，哪些状态还可信？**

### Chao Lab / AI 系统故障实验

**[02　工单已提交，Pulsar 消费者在 ACK 前退出](https://dochaoing.github.io/lab/pulsar-ack/)**

用独立进程模拟消费者在提交和 ACK 之间崩溃，再让生产者补发同一操作。三组实验各收到了三次交付。按消息 ID 去重能挡住 Broker 重投，却会在应用补发时多建一张工单。

[复现 Pulsar 实验](https://github.com/DoChaoing/chao-lab/tree/main/02-pulsar-ack) · [查看原始记录](https://github.com/DoChaoing/chao-lab/blob/main/02-pulsar-ack/results.json) · [配套阅读：Spring 事务与 Outbox](https://dochaoing.github.io/notes/spring-agent-outbox/)

**[01　Agent 调工具超时了，工单到底建了几张？](https://dochaoing.github.io/lab/agent-retry/)**

给建单服务制造一次提交后的响应丢失。让 Agent 换一个调用 ID 重试，再让用户主动建一张相同的工单。三次调用、两次真实意图，预期得到两张工单。

| 去重依据 | 超时重试后 | 用户再次建单后 |
| :--- | ---: | ---: |
| 工具调用 ID | 2 张 | 3 张 |
| 参数内容 | 1 张 | 1 张 |
| 持久化的业务操作 ID | 1 张 | 2 张 |

在同一个 SQLite 事务内记录工单与操作 ID，可以同时避免重复执行和误吞新请求。外部服务不支持幂等时，这个保证就失效了。

[查看实验代码与复现步骤 →](https://github.com/DoChaoing/chao-lab/tree/main/01-agent-retry)　·　[在线切换策略 →](https://dochaoing.github.io/#agent-retry)

### 工程笔记

- [工具调用](https://dochaoing.github.io/2026/08/18/2026-ToolCalling-Agent安全循环/)：模型提出动作之后，执行器还要检查什么？
- [检索评测](https://dochaoing.github.io/2026/08/17/2026-不用LangChain实现RAG/)：模型答错了，先查检索还是先改提示词？
- [服务边界](https://dochaoing.github.io/2026/08/16/2026-FastAPI-AI服务/)：如何在不调用模型的情况下测试超时和错误映射？
