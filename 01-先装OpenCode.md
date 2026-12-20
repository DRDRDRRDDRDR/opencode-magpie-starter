# 01 先装 OpenCode

## OpenCode 是什么

一句话：**OpenCode 是一个桌面版 AI 编程助手**。你打开一个文件夹，在对话框里说需求，它自己读写文件、跑命令、改代码。

和你之前用的 DSH 相比：

- DSH 是围着 DeepSeek 这一家做的；OpenCode 是一个通用外壳，模型是「接」进来的。
- 所以再配一个 Magpie 当本机网关，把 DeepSeek 接进来。OpenCode 只认 Magpie 这一个入口，用的还是 DeepSeek。
- 对使用者来说，日常体验和 DSH 差不多：开窗口、说需求、它干活。

## 你要装两个东西

| 文件 | 是什么 | 要不要装 |
| --- | --- | --- |
| `opencode-desktop-win-x64.exe` | OpenCode Desktop 安装包 | 要装，就是这篇 |
| `magpie-windows-amd64.exe` | Magpie 本体安装包 | 要装，看 `02-Magpie和路由.md` |

`magpie-remote-gateway-main.zip` 只有想把模型共享给别人时才用，普通人不用管。

## 怎么装 OpenCode

1. 双击 `opencode-desktop-win-x64.exe`。
2. 如果 Windows 弹出「已保护你的电脑」的 SmartScreen 提示，点「更多信息」，再点「仍要运行」。
3. 一路下一步，装完打开 OpenCode Desktop。

默认安装目录是 `C:\Users\<你的用户名>\AppData\Local\Programs\ai.opencode.desktop`，一般不用改。

## 装完怎么确认

- 开始菜单或桌面能看到 OpenCode 图标。
- 打开后窗口能正常显示。
- 任务管理器里能看到 `opencode-desktop.exe`。

首次打开时，OpenCode 可能会让你登录账号或者选一个免费模型。**先跳过**，不用登录。等配置写好以后，它会自动用你配的本机 Magpie 路由。

## 不用装的东西

- 不用装 Node.js。
- 不用装 Python。
- 不用装 Git。日常使用用不到。
- 不用另外装 OpenCode 命令行版。桌面版自带同一个后台服务和命令行。
- Bun 也先不用装，只有想把模型共享给别的电脑时才需要。

## 下一步

装好 OpenCode 之后，接着装 Magpie、申请自己的 DeepSeek Key，看 `02-Magpie和路由.md`。
