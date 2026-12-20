# 01 先装 OpenCode

## OpenCode 是什么

一句话：**OpenCode 是一个桌面版 AI 编程助手**。你打开一个文件夹，在对话框里说需求，它自己读写文件、跑命令、改代码。

和你之前用的 DSH 相比：

- DSH 是围着 DeepSeek 这一家做的；OpenCode 是一个通用外壳，模型是「接」进来的。
- 所以作者再加了一层 Magpie 当网关，把所有模型入口收成一个，OpenCode 只认这一个入口，用的还是 DeepSeek。
- 对使用者来说，日常体验和 DSH 差不多：开窗口、说需求、它干活。

## 你要装哪个文件

Release 页面里有四个文件，**你只需要装第一个**：

| 文件 | 要不要装 |
| --- | --- |
| `opencode-desktop-win-x64.exe` | 要装。OpenCode Desktop 安装包 |
| `magpie-windows-amd64.exe` | 不用装。只有自己当路由主机才装 |
| `magpie-remote-gateway-main.zip` | 不用下。只有自己当路由主机才用 |
| `opencode-magpie-starter-tutorial.zip` | 就是这套教程，解压看就行 |

## 怎么装

1. 双击 `opencode-desktop-win-x64.exe`。
2. 如果 Windows 弹出「已保护你的电脑」的 SmartScreen 提示，点「更多信息」，再点「仍要运行」。
3. 一路下一步，装完打开 OpenCode Desktop。

默认安装目录是 `C:\Users\<你的用户名>\AppData\Local\Programs\ai.opencode.desktop`，一般不用改。

## 装完怎么确认

- 开始菜单或桌面能看到 OpenCode 图标。
- 打开后窗口能正常显示。
- 任务管理器里能看到 `opencode-desktop.exe` 和 `opencode-cli.exe`。

首次打开时，OpenCode 可能会让你登录账号或者选一个免费模型。**先跳过**，不用登录。等 `03` 的配置写好以后，它会自动用你配置里的 `magpie-remote` 路由。

## 不用装的东西

- 不用装 Node.js。
- 不用装 Bun。只有自己搭路由主机时才需要 Bun。
- 不用装 Python。
- 不用装 Git。日常使用用不到。
- 不用另外装 OpenCode 命令行版。桌面版自带同一个后台服务和命令行。

## 下一步

装好 OpenCode 之后，先看 `03-把DeepSeek锁进一个路由.md` 写配置。想先弄明白 Magpie 和路由是怎么回事，再看 `02-Magpie和路由.md`。
