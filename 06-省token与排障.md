# 06 省 token 与排障

这篇讲两件事：为什么你什么也没干 token 就没了，以及出问题的时候按什么顺序查。

前提先说一句。省 token 是为了让额度用得久，不是为了抠。你的时间比 token 贵，这笔账随时要算。

## 一、为什么你的 token 会莫名其妙烧光

按"最烧"到"最不烧"排。

### 一、上下文膨胀

这是最大的窟窿。一个会话聊了几百轮，前面每一轮的工具输出、读过的文件、跑过的命令结果，都会跟着下一轮请求重新发上去。一轮看着不大，乘上几百轮就是天文数字。

真机踩过：一个会话累积到大约 50 万 token 的上下文，因为模型被切到上下文上限只有 20 万的那个，触发了自动压缩；压缩这一步本身太长，超过桌面端 15 秒超时，请求被反复取消（HTTP 499），会话直接卡死。后来手动压缩到约 29k token，单次响应回到 1.5 秒左右。

处置就两条：及时 `/compact`，或者把结论写下来开新会话。别把巨无霸会话甩给上下文小的免费模型，那不是它该干的活。

### 二、推理泄漏

模型在推理里引用了一次"关闭思考标记"这个字面量，服务端的解析器就把推理和正文切成两半，推理内容漏进正文。来回几次，同样的内容在上下文里出现两遍，翻倍。

这个客户端治不了，字面量在十六进制上是 `3c 2f 74 68 69 6e 6b 3e`，token 级根本分不开，等上游修。行为层能做的是别让模型在推理里讨论那个标记。

本机还装了个网关中间件 `think-defuse`，路径 `C:\Users\DR\.config\magpie\plugins\local\think-defuse`。它在 onRequest 里给这类特殊 token 和字面标记中间插零宽字符，同时删掉历史 assistant 消息的 `reasoning_content`，把复发面压下去。这个只覆盖走 Magpie 网关的请求。

### 三、指令重复注入

`AGENTS.md` 放在 `~/.config/opencode/` 下，OpenCode 每轮会自动加载。你要是又在 `opencode.jsonc` 的 `instructions` 数组里把同一个文件指一遍，等于每轮多塞几千字，还容易诱发复读，因为模型看见同样的规则出现两遍，有的会照着复述。

只留一处。要么靠自动加载，要么靠 `instructions`，别两个都上。

### 四、工具太多

MCP 服务器和插件越多，每轮塞给模型的工具定义就越大。工具定义是固定开销，不管你用不用都在。

用完就关：`magpie plugin off <id>`，OpenCode 那边的 MCP 也按需启停，别十几个一直挂着。

### 五、用强模型干杂活

读一个长文件、批量改名、跑格式检查，这种事交给便宜的 subagent 就行。

## 二、可抄的省法

### 分工

lead 用强模型，只做理解、规划、验收。worker 和 reviewer 用便宜模型跑具体活和检查。给 `opencode.jsonc` 的 `agents` 片段，三个 agent 的 model 都写到组上，worker 和 reviewer 的 permissions 里 `{"action":"subagent","resource":"*","effect":"deny"}` 是关键，断掉它们自己再开子代理，否则省下来的额度会被子代理开出一片森林。

```json
"agents": {
  "lead": {
    "mode": "primary",
    "model": "magpie/group/all-vendors-rotate",
    "permissions": [
      { "action": "subagent", "resource": "*", "effect": "deny" },
      { "action": "subagent", "resource": "worker", "effect": "allow" },
      { "action": "subagent", "resource": "reviewer", "effect": "allow" }
    ]
  },
  "worker": {
    "mode": "subagent",
    "model": "magpie/group/all-vendors-rotate",
    "permissions": [
      { "action": "subagent", "resource": "*", "effect": "deny" }
    ]
  },
  "reviewer": {
    "mode": "subagent",
    "model": "magpie/group/all-vendors-rotate",
    "permissions": [
      { "action": "edit", "resource": "*", "effect": "deny" },
      { "action": "subagent", "resource": "*", "effect": "deny" }
    ]
  }
}
```

组名换成你自己的。lead 要更稳就往组里放贵模型，worker 要更省就专门开一个只用便宜模型的组。

### 模型组里放 compact 设置

组的上下文和压缩点可以先定死，agent 那边不用猜：

```
magpie group set <id> compact=200k
magpie group set <id> context=272k
```

`compact` 是 Codex 和 Claude Code 在一个组上压缩会话的触发点，`context` 是告诉 agent 这个组按多大上下文算。`output` 管回复上限。

### 该压缩就压缩

会话超过十万 token 就该压缩了，或者把关键结论落到 `AGENTS.md`、项目文档里，再开一个新会话。新会话带着这些文件进来，比拖着一百轮旧聊天干净得多。

### 缓存要吃到

Magpie 网关支持 prompt cache，配置里 `compatibility.supportsPromptCacheKey: true`（没配的见 Magpie 的设置页）。同一段前缀命中缓存以后，命中的部分不按新 token 计价，这在真实用量里差别很大。

吃缓存的前提是一个会话尽量别频繁切模型。切了模型，缓存就废了，下一条请求整个上下文都要重新算一遍。

真机 7 天统计是这样的，2026-12-26 在一台机器上跑 `magpie usage 7d` 的读数，不代表你的：

```
1.85B tokens last 7 days · 40539 calls · cache read 5.51B · cache hit 76% · ttft 8.5 s · 181 tok/s
```

cache read 比总 token 还大是正常的，因为每条请求都把历史缓存重读一遍，累加起来就是这个量级。76% 的命中率意味着一大半的输入不用重新计价。

### 便宜的干活模型

把 deepseek 一类的 flash 模型当主力执行，贵的模型只在规划、验收、疑难的时候上。这件事第二节那个分工配置已经在做了。

## 三、出事了怎么排（按顺序走一遍）

1. `magpie status` —— 网关在不在、谁是 host（app/tray/web/serve）、版本、监听地址。真机上输出形如 `magpie 0.1.7517 serves the gateway on [::]:3425 · tray · pid 10588`。这些也会写进 `C:\Users\DR\.config\magpie\gateway.json`。
2. `magpie healthcheck` —— 一句话探活，exit 0 就算通。
3. `curl.exe -s -o NUL -w "%{http_code}`n" http://127.0.0.1:3425/v1/models` —— 必须打印 200 才算真通。
4. `magpie doctor` —— 它会列出每个 provider 通不通、哪个账号在冷静期、哪个模型没人能服务、哪条用量日志写不了，一条条告诉你为什么，不动任何东西。exit 0 全绿，1 有问题，2 是它自己都查不了。
5. `magpie log -n 100` / `magpie log -f` —— 网关日志。`-n` 看最后 100 行，`-f` 跟着滚。
6. `magpie route <route id>` —— 一次请求的完整决策。request 落到哪个号、试了几次、为什么把别的号排除了。
7. `magpie usage --csv --last 1h` —— 最近一小时每条请求的状态码、模型、tokens、route_id。

### 常见症状对照

卡在转圈不回来：多半是 key 失效或者网关根本没起。先 `magpie status`，再 `magpie log -n 50` 看最后几行报错。

`No tool named ...`：插件目录被文件监视反复重载，或者工具清单刚变完。重启服务。

`File is locked by another process`：同一个 SQLite 库被两个版本的插件实例抢锁。把重复的那个实例停掉，别两个版本同时跑。

本地端口连不上但 `netstat` 明明在听：代理劫持。把 `127.0.0.1` 加进 `NO_PROXY` 和 `no_proxy` 两个环境变量，两个都要写，大小写不同的客户端各读一个。

### 本机的一条硬经验

OpenCode 的文件监视会随模型清单重写而触发全量插件重载。工具目录重建的那一刻，正在进行的调用会报 `No tool named ...`，表现就是"工具一直在换"。

关掉监视用环境变量：

```powershell
[Environment]::SetEnvironmentVariable('OPENCODE_FILEWATCHER_DISABLE', '1', 'User')
```

代价得知道：改 `opencode.jsonc`、`AGENTS.md`、技能目录以后不再热更新，要 `opencode service restart` 才生效。改一行配置等一次重启，跟工具在手里切来切去比，这个买卖划算。

## 四、性能/额度之外的实话

别把省 token 当唯一目标。一次重构、一次正确的改动，早省几万 token。该花钱的时候花。

免费额度的可用性会抽风。重要活留一个付费兜底：

```
magpie provider fallback <id> <provider/model>
```

`<id>` 是你的 provider id，后面写兜底落到哪个 provider/model。额度用光或者上游挂了的时候，请求会走它。`none` 是清掉。

## 五、这篇哪些数是真机读数

- 1.85B tokens / 40539 calls / cache read 5.51B / cache hit 76% / ttft 8.5 s / 181 tok/s：2026-12-26 这台机器 `magpie usage 7d` 的输出，标了机器和时间，不代表你。
- 50 万 token 的会话、20 万上限、HTTP 499、压缩到 29k token 后约 1.5 秒：本人这台机器的历史记录，你那边会话大小和延迟不会一样。
- `magpie status` 那行输出是当场跑出来的。
- prompt cache 的配置字段 `compatibility.supportsPromptCacheKey: true` 照抄的 Magpie 配置，你这台机器的实际开关去设置页看，我没在你的配置里逐个核过。
