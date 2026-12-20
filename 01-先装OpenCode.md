# 01 先装 OpenCode

## OpenCode 是什么

OpenCode 是一个桌面版 AI 编程助手。你打开一个项目文件夹，在对话框里说需求，它自己读写文件、跑命令、改代码。

和你之前用的 DSH 相比，区别在于：DSH 只围绕 DeepSeek 这一家做，OpenCode 是一个通用外壳，模型通过 provider 接进来。所以我们再用 Magpie 做一层网关，把所有模型入口收成一个，OpenCode 只认这一个入口。

## 怎么装

1. 双击 Release 里的 `opencode-desktop-win-x64.exe`。
2. 如果 Windows 弹出 SmartScreen 提示，点「更多信息」，再点「仍要运行」。
3. 一路下一步，装完打开 OpenCode Desktop。

默认安装目录是 `C:\Users\<你的用户名>\AppData\Local\Programs\ai.opencode.desktop`，一般不用改。

## 装完怎么确认

- 开始菜单或桌面能看到 OpenCode 图标。
- 打开后窗口能正常显示。
- 任务管理器里能看到 `opencode-desktop.exe` 和 `opencode-cli.exe`。

首次打开时，OpenCode 可能会让你登录或选免费模型。可以先跳过，等配置写好以后会自动用你配置里的 `magpie-remote` 路由。

## 不用装的东西

- 不用装 Node.js。
- 不用装 Bun。只有自己搭路由主机时才需要 Bun。
- 不用装 Python。
- 不用装 Git。日常使用用不到，要用 GitHub 技能或插件时再说。
- 不用另外装 OpenCode 命令行版。桌面版自带同一个后台服务和命令行。

## 下一步

装好 OpenCode 之后，看 `02-Magpie和路由.md` 了解路由怎么来，再看 `03-把DeepSeek锁进一个路由.md` 写配置。
