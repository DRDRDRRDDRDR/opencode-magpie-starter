# OpenCode + Magpie 新人开箱包

这套东西是给「以前只用过 DSH、没碰过 OpenCode」的人准备的。

每个人都在**自己电脑上**装一套：OpenCode 负责界面和干活，Magpie 负责把 DeepSeek 接进来。DeepSeek 的 Key 你自己去官网申请，填进自己的 Magpie。

所以这套东西**不需要别人给你路由地址，也不需要别人给你网关密钥**。你的模型源、你的 Key、你的 Magpie，全在你自己手里。

---

## 你要装什么

装两个安装包，都在本仓库 Release 里：

1. **OpenCode Desktop**：界面，平时用的就是这个。
2. **Magpie**：本机的模型网关，把 DeepSeek 接进来。

不需要 Node.js、Bun、Python、Git。

只有一种情况需要装 Bun：你想把本机 Magpie 共享给别的电脑。那是可选进阶，看 `06-主机怎么发路由.md`，绝大多数人用不到。

---

## Release 页面里都有什么

| 文件 | 是什么 | 谁需要 | 大小 |
| --- | --- | --- | --- |
| `opencode-desktop-win-x64.exe` | OpenCode Desktop 官方安装包，v2.6.6，Windows 64 位 | 所有人 | 约 161 MB |
| `magpie-windows-amd64.exe` | Magpie 本体官方安装包，v0.1.6906，Windows 64 位 | 所有人 | 约 111 MB |
| `opencode-magpie-starter-tutorial.zip` | 这套教程和配置模板的压缩包 | 所有人 | 约 22 KB |
| `magpie-remote-gateway-main.zip` | 把本机 Magpie 共享给别的电脑的路由脚本包 | 只给想共享的人 | 约 8 KB |

前两个是安装包，从官方 Release 原样转发，没有改动：OpenCode 来自 `anomalyco/opencode` 的 v2.6.6，Magpie 来自 `yetone/magpie-releases` 的 v0.1.6906。校验值在 Release 说明里。

---

## 三步开始

1. 双击 `opencode-desktop-win-x64.exe` 和 `magpie-windows-amd64.exe`，两个都装好。
2. 去 `https://platform.deepseek.com` 申请自己的 API Key，然后 `magpie provider add deepseek sk-你的Key` 把它加进 Magpie。
3. 按 `03-把DeepSeek锁进一个路由.md` 写 OpenCode 的配置，完全退出再打开，发一句「你好，回复一个字：通」。

详细的分步操作看 `07-使用者一步一步装.md`，照着点就行。

---

## 教程目录

| 文件 | 讲什么 |
| --- | --- |
| `01-先装OpenCode.md` | OpenCode 是什么，怎么装，装完怎么确认 |
| `02-Magpie和路由.md` | 怎么装 Magpie，怎么申请并填入自己的 DeepSeek Key |
| `03-把DeepSeek锁进一个路由.md` | OpenCode 的配置文件怎么写，怎么把模型锁到 DeepSeek |
| `04-常见问题.md` | 连不上、模型列表为空、DeepSeek Key 无效、卸载和回滚 |
| `05-从DSH换到OpenCode.md` | 只用过 DSH 的人看这篇：概念对照、旧规则怎么搬过来 |
| `06-主机怎么发路由.md` | 进阶可选：想把本机 Magpie 共享给别的电脑时才看 |
| `07-使用者一步一步装.md` | 从头到尾的傻瓜步骤，第一次装照着做 |
| `08-从旧环境迁移过来.md` | 以前有旧网关、旧配置的人怎么搬家：先盘点、再搭新、搬资产、最后清旧 |
| `config/opencode.jsonc` | 本机自用配置模板，改一个模型名就能用 |
| `config/opencode-remote.jsonc` | 进阶：连别人远程路由的模板 |

**建议阅读顺序**：第一次装直接看 `07`，遇到问题翻 `04`；想弄懂原理再看 `01`、`02`、`03`、`05`；以前有旧环境就先看 `08`。

---

## 给其他 AI 或自动化助手的说明

如果接手的是一个 AI 或写脚本的人，先看清楚哪些能自动、哪些必须人点：

**能自动做：**

- 从 Release 下载安装包和教程
- 创建 `C:\Users\<用户名>\.config\opencode` 目录
- 写入 `opencode.jsonc`，UTF-8 无 BOM
- 用 `curl.exe` 验证 `http://127.0.0.1:3425/v1/models` 和一次对话
- 用 `magpie provider add deepseek <key>` 把 Key 加进 Magpie

**必须人工做：**

- 双击运行 OpenCode 和 Magpie 的安装器，过 SmartScreen
- 去 DeepSeek 官网注册并申请 API Key
- 第一次打开 OpenCode、在界面里打开文件夹、发消息

**开干前必须先拿到：** 使用者自己的 DeepSeek API Key。不需要路由地址和网关密钥，那是进阶共享才用的。

**验收判据：** `http://127.0.0.1:3425/v1/models` 返回 200 且列表里有 DeepSeek；OpenCode 模型选择器里出现 `magpie`，默认模型是 DeepSeek；发一句话能在正常时间内收到回复。

如果对方电脑上原来有一套旧环境，比如 DSH、jethub、providers-hub，或者旧 OpenCode 配置，先按 `08-从旧环境迁移过来.md` 盘点，**把新环境跑通之后再清理旧的**，不要一上来就删。

---

## 安全提醒

- DeepSeek 的 API Key 等于钱，别贴到公开仓库、截图或群聊里。
- 配置文件里的 `apiKey` 填 `magpie` 就行，那不是密钥，只是本机访问的占位。
- 想共享给别人时，才需要额外建网关密钥，也只私聊发。
