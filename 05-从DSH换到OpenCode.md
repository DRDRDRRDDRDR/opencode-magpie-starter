# 05 从 DSH 换到 OpenCode

这篇专门给「以前只用过 DSH，第一次碰 OpenCode」的人看。不涉及原理，只讲你打开软件之后会碰到什么、原来 DSH 里的习惯怎么搬过来。

## 一句话理解区别

- **DSH**：围着 DeepSeek 做的助手，账号、模型、规则都在 DSH 里。
- **OpenCode**：一个通用的 AI 编程助手外壳，模型通过「供应商」接进来。
- **Magpie**：装在你本机的小网关，把你自己申请的 DeepSeek Key 接进来。OpenCode 只连本机的 Magpie。

对你来说最重要的变化只有一个：**不用在软件里登录 DeepSeek 账号**，Key 是填进 Magpie 的，OpenCode 打开就能用。

## 概念对照表

| DSH 里的东西 | OpenCode 里对应什么 |
| --- | --- |
| DSH 桌面 / 命令行 | OpenCode Desktop（一个窗口） |
| DSH 里选的模型 | 模型选择器里的 `magpie/deepseek/...` 这种 |
| DSH 账号 / API Key | 自己去 DeepSeek 官网申请，填进本机 Magpie；OpenCode 配置里填的 `magpie` 只是占位 |
| DSH 的全局规则 / 记忆 | `C:\Users\<你的用户名>\.config\opencode\AGENTS.md`（OpenCode 每次自动加载） |
| 项目里的说明文件 | 项目根目录放一个 `AGENTS.md`，进这个文件夹时自动加载 |
| DSH 的会话 | OpenCode 左侧的会话列表 |
| DSH 改文件、跑命令 | 一样。OpenCode 会读写文件、执行命令，第一次会让你点「允许」 |

## 第一次打开 OpenCode 会看到什么

1. 如果它让你登录或者选模型，**跳过**。
2. 把 `03` 的配置写好，完全退出再打开。
3. 打开一个你要它干活的文件夹（下面「日常怎么用」第 1 步）。
4. 在对话框里发一句话试试。

## 日常怎么用

1. **打开一个文件夹**：点左上角或欢迎页的「打开文件夹」，选你要改的项目。OpenCode 只能看到这个文件夹里的东西。
2. **新建会话**：点「新建会话」。
3. **说需求**：直接打字，比如「看看这个项目是干什么的」「把这个报错修了」「给这个函数加注释」。
4. **看它干活**：它会读文件、改文件、跑命令。涉及改文件或跑命令时会先征求你的同意，你可以点允许，也可以拒绝。
5. **看改了什么**：会话里会列出它改了哪些文件，点进去能看改动。
6. **换模型**：一般不用换，默认就是你填的 DeepSeek。想确认当前模型，看输入框附近的模型名。

## 原来 DSH 的规则怎么搬过来

如果你在 DSH 里写过「总是用中文回答」「改代码前先备份」「不要动某个目录」这类全局规则，可以原样搬到 OpenCode：

1. 新建文件 `C:\Users\<你的用户名>\.config\opencode\AGENTS.md`（没有 `.config\opencode` 文件夹就自己建）。
2. 把规则按 Markdown 写进去，一条一行，越短越好。
3. 重启 OpenCode。以后每个会话都会自动带上这份规则。

项目自己的规则放在项目根目录的 `AGENTS.md`，不用写进全局文件。

> 不要同时在 `opencode.jsonc` 的 `instructions` 里再写一遍同一个 `AGENTS.md`。OpenCode 会自动加载它，写两遍等于重复注入。

## DSH 的 MCP、技能、插件要不要搬

先不用。日常用 OpenCode 本身就够了。等你确认用顺手了，再按需加：

- MCP 服务器：写在 `opencode.jsonc` 的 `mcp.servers` 里
- 技能：放在 `C:\Users\<你的用户名>\.config\opencode\skills\`
- 插件：写在 `opencode.jsonc` 的 `plugins` 里

这些都不影响「用 DeepSeek 聊天干活」这条主线。

## 两个小提醒

- OpenCode 会真的改文件、真的跑命令。第一次用建议拿一个不重要的测试文件夹练手。
- 配置文件改完要**完全退出** OpenCode 再打开才生效（托盘图标也要退）。
