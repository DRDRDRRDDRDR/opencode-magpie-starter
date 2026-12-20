# OpenCode + Magpie 新人开箱包

给只用过 DSH 的人准备的一套东西：装上 OpenCode 桌面版，接上 Magpie 的远程路由，把模型统一锁到一个入口里，平时只用 DeepSeek。

## 包里有什么

到本仓库的 Release 页面下载这三个文件：

| 文件 | 是什么 | 大小 |
| --- | --- | --- |
| `opencode-desktop-win-x64.exe` | OpenCode Desktop 官方安装包，版本 2.6.6，Windows 64 位 | 约 161 MB |
| `magpie-remote-gateway-main.zip` | 作者自己的 Magpie 远程路由包，把本机 Magpie 网关通过 OpenTunnel 共享给别的机器 | 约 8 KB |
| `opencode-magpie-starter-tutorial.zip` | 这套教程和配置模板的压缩包 | 约 10 KB |

OpenCode 安装包来自官方仓库 `anomalyco/opencode` 的 v2.6.6 Release，原样转发，没有改动。

## 装之前先看这一节

你只需要准备三样东西：

1. Windows 10 1803 或更新的 64 位系统。
2. 一个能上网的网络。
3. 路由地址和网关密钥。这两样找发给你这个包的人私下要，公开仓库里不写。

不需要装 Node.js、Bun、Python、Git。OpenCode Desktop 自带后台服务和命令行，不用另外装 CLI。

只有一种情况需要额外装东西：你要自己当路由主机。那就还要装 Magpie 本体、Bun，并且登录 OpenTunnel。具体步骤看 `02-Magpie和路由.md`。

## 三步开始

1. 双击 `opencode-desktop-win-x64.exe`，装好 OpenCode Desktop。
2. 打开 `03-把DeepSeek锁进一个路由.md`，照着把配置写进 `C:\Users\<你的用户名>\.config\opencode\opencode.jsonc`，把路由地址和网关密钥填进去。
3. 完全退出并重新打开 OpenCode，选模型 `magpie-remote/auto/deepseek-v4.1-flash`，发一句话测试。

## 教程目录

- `01-先装OpenCode.md`：OpenCode 是什么，怎么装，装完怎么确认。
- `02-Magpie和路由.md`：Magpie 是什么，直接用现成路由，或者自己搭一个路由。
- `03-把DeepSeek锁进一个路由.md`：配置文件怎么写，模型怎么锁死到 DeepSeek。
- `04-常见问题.md`：连不上、401、模型列表为空、代理、卸载和回滚。
- `config/opencode.jsonc`：配置模板，复制后改两个占位符就能用。

## 安全提醒

- 网关密钥是密码级别的东西，只私聊发给要用的人，不要贴到公开仓库、截图或群聊里。
- 路由地址本身也是半公开信息，别到处发。
- 配置文件只放在自己电脑的用户目录里，不要提交到公开仓库。
