# 10 三层 agent 实战：强模型规划，便宜模型干活

前九篇把 OpenCode 和 Magpie 装通了。这一篇讲一件更实际的事：怎么让"强模型负责判断、便宜模型负责跑腿"这套分工真能用起来，而不是写了三个 agent 名字摆着好看。

## 一、为什么要分三层

一个强模型干所有事，账单和延迟都受不了。一个便宜模型干所有事，规划会散、验收会松，它很容易在第一次命令失败后就自我感觉良好地宣布完成。

所以拆成三个人：

- **lead** 理解你的目标、摸清现有约束、拆活、定验收标准，最后自己拍板。
- **worker** 拿到一段边界清晰的活，去读文件、改代码、跑命令。
- **reviewer** 独立看 worker 的改动和证据，只核对，不动手。

真机上这三个 agent 的模型都挂在同一个轮换组上，`magpie/group/all-vendors-rotate`。这样哪家临时限流都不至于卡死整个流程。

## 二、先给能跑的完整片段

把下面这段放进 `opencode.jsonc` 的顶层（和 `providers`、`agents` 平级，注意这里是 `agents`，不是 provider 里的）。`models` 和密钥都写你自己的。

```jsonc
{
  "default_agent": "lead",

  "agents": {
    "lead": {
      "description": "强模型：理解需求、规划、委派、验收返工",
      "mode": "primary",
      "model": "magpie/group/all-vendors-rotate",
      "system": "你是 Lead。先弄清用户到底要什么、现有约束有哪些，再判断这活值不值得委派。复杂任务先列出计划，把边界清楚、能独立完成的活交给 Worker。Worker 回来以后，你要看实际改动、命令输出和测试证据，不满意就返工。任务没完成之前，代理自己说的『我搞定了』不算证据。小问题自己直接做，别为了形式硬拆。",
      "permissions": [
        { "action": "subagent", "resource": "*", "effect": "deny" },
        { "action": "subagent", "resource": "worker", "effect": "allow" },
        { "action": "subagent", "resource": "reviewer", "effect": "allow" }
      ]
    },

    "worker": {
      "description": "听 Lead 的：改代码、跑命令、报结果",
      "mode": "subagent",
      "model": "magpie/group/all-vendors-rotate",
      "system": "你是 Worker。你只处理 Lead 给你的明确范围。动手前先把相关文件和约束读一遍，再改代码、跑 Lead 指定的检查。返回时写清：实际改了哪些文件、跑了哪些命令、命令的原始输出、还有哪些问题没解决。不要自己扩大范围，也不要再造子代理。",
      "permissions": [
        { "action": "subagent", "resource": "*", "effect": "deny" }
      ]
    },

    "reviewer": {
      "description": "只核对，不改文件：看 Worker 的改动和证据",
      "mode": "subagent",
      "model": "magpie/group/all-vendors-rotate",
      "system": "你是 Reviewer。独立核对 Lead 指定范围内的实际改动：需求有没有对得上、接口有没有连带影响、测试命令是什么、运行结果是什么。把结论分成『观察到通过』『观察到失败』『未验证』三类，给出文件路径和证据。不要自己改文件，也不要造子代理。",
      "permissions": [
        { "action": "edit", "resource": "*", "effect": "deny" },
        { "action": "subagent", "resource": "*", "effect": "deny" }
      ]
    }
  }
}
```

三个人的权限差别就三行：lead 只放行 `worker` 和 `reviewer`，别的 subagent 一律 `deny`；worker 断掉全部 subagent；reviewer 额外把 `edit` 断掉。

## 三、模型怎么配才省钱

先用最省心的做法：三个人都挂同一个组，`magpie/group/all-vendors-rotate`。这个组里放几家的模型，`routing=rotate` 每发一条消息轮一个 key，`routing=usage` 谁剩下的额度多用谁。组名 `all-vendors-rotate` 是我自己起的，你的可能是别的。

想再省一步，就给 lead 和干活的人分不同的组。组是你自己拿 `magpie group add` 建的：

```powershell
# 规划用的强组（举例子，模型名按 magpie models 里有的改）
magpie group add plan-strong models=deepseek/deepseek-v4,claude/claude-opus-5-5 routing=order
# 干活用的免费组，先把快过期的免费额度用完，没了才用付费
magpie group add do-work models='openrouter/*:free,opencode-zen/*-free' routing=expiring
```

然后 lead 填 `magpie/group/plan-strong`，worker 和 reviewer 填 `magpie/group/do-work`。id 会被自动改写，建完用 `magpie group <id>` 看一眼实际叫什么，别靠猜。

`default_agent` 设成 `lead`，这样一开 OpenCode 就是 lead 在跟你对接，不会冒出一个没人管的普通会话。

## 四、委派怎么写才有效

这是整套东西能跑起来的关键。委派写得含糊，worker 就会开始乱翻目录、乱改文件，或者只读不写。

**反面例**：

> 帮我修一下这个 bug

worker 拿到这句会怎么做？先把项目翻一遍，找到好几个可疑点，挑一个改了，跑不跑命令看心情,最后给你一句"修好了"。

**正面例**：一个合格的委派至少要带六块。

```
背景：这是 <仓库路径>，本地已能跑 npm test。上次提交 <commitish> 后，npm test 里的 auth.spec.ts 有 3 条失败。
目标：让 auth.spec.ts 全部通过，不改变现有对外接口行为。
写入范围：只允许改 src/auth/ 下的文件，以及 tests/auth/ 下的 fixture。
不许碰：.env*、任何密钥文件、package.json 的依赖版本、其它模块的源码。
验收命令：cd <仓库路径> && npm test -- tests/auth 2>&1，退出码为 0，且输出里 3 个 failed 变成 0 个。
返回什么：改了哪些文件（路径）、每条命令的原文和原始输出、还剩下的问题、以及你判断没验证到的部分。
```

这六块——背景、目标、写入范围、不许碰、验收命令、返回格式——缺哪块 worker 就在哪块上自由发挥。给一次省一句，最后都要花时间返工。

什么时候**别**委派：

- 改动只有一行，委派本身的开销比改代码还大。
- 需要边看边判断的探索型活，得你跟模型来回对，worker 拿不到你的即时反馈。
- 写文档、写说明这类要保持统一口味的活，多人写容易风格打架，交给一个人从头写到尾。

## 五、怎么验收

别听"我完成了"这四个字。只认三样：

1. **文件真的变了**。看 `git diff` 或者自己读一遍文件，别信摘要。
2. **命令真的跑了**。要原始输出和退出码，不要"运行成功"这种转述。
3. **测试真的过了**。要运行时证据，有时间戳、有实际输出；"只编译通过"不算。

有一条要写死：**存在任何 FAIL，就不能拿别的通过项包装成整体通过**。哪条检查这次没重跑，就老老实实标"未重跑"，不要拿上次的结果顶替。

实际干活时，让 reviewer 只看证据、不重复跑全部测试：它的价值在挑刺，不在重新执行。最后怎么定，由 lead 拍板——lead 是唯一对交付负责的那个人。

## 六、常见翻车

- **worker 跑了半小时只读文件不改**：多半是委派时没给写入范围，模型默认谨慎，不敢动。把"只允许改哪几个目录"写死，它就敢动手了。
- **三个 agent 互相派活套娃**：permissions 里没断掉 subagent，worker 又造了个 worker，结果一层套一层。上面那三行 `subagent` 的 `deny` 就是用来断链的。
- **同一个会话里上下文互相污染**：OpenCode 的 subagent 默认就是独立会话，worker 拿到的上下文是干净的，不会把你和 lead 的整段聊天带进去。这一点默认就对，别手动往一个会话里塞。
- **长会话下 lead 的上下文被工具输出撑爆**：agent 每个工具调用的原始输出都堆在上下文里，越跑越慢、越跑越贵。压缩策略见 06 篇。

## 七、一句话

强模型值钱的地方是判断，不是打字。让它少打点字、多做决定，便宜的那些去搬砖，钱自然就省下来了。

---

未验证的部分：上面 `magpie group add` 的两条命令是按 `magpie group --help` 里的示例改写的，`models=` 里的具体模型名请你用 `magpie models` 核对后再跑；`routing=expiring`、`routing=rotate`、`routing=usage` 这几个参数名已在 `magpie group --help` 的输出中确认存在。`permissions` 的 `subagent` 和 `edit` 两种 action 与真机 `opencode.jsonc` 的写法一致，字段名照抄。
