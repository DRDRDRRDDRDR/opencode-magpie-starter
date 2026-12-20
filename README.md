# OpenCode + Magpie 新人开箱包

这套东西是给「以前只用过 DSH、没碰过 OpenCode」的人准备的。

装完之后，你电脑上会多一个 **OpenCode**。打开它、选一个项目文件夹，就能像用 DSH 那样在对话框里说需求，它自己读写文件、跑命令、改代码。背后连的是发给你这个包的人搭好的 **Magpie 路由**，模型固定是 DeepSeek，不用你自己登录 DeepSeek，也不用自己配 API Key。

---

## 先看这个：你到底要装什么

对号入座，只有两种情况：

**情况一：你只是来用的（绝大多数人）**

只装一个东西：**OpenCode Desktop**。

路由地址和网关密钥找发给你这个包的人私下要，拿到以后填进配置文件就行。本机不用装 Magpie，不用装 Bun，也不用装 Node.js、Python、Git。

**情况二：你想自己当「路由主机」**

就是像作者一样，把自己 Magpie 里的模型通过一条公网地址共享给别的电脑用。那要装：

1. OpenCode Desktop
2. Magpie 本体
3. Bun（跑路由脚本用）
4. 解压 `magpie-remote-gateway-main.zip`，照着 `06-主机怎么发路由.md` 做

---

## Release 页面里都有什么

到本仓库的 **Releases** 页面下载：

| 文件 | 是什么 | 谁需要 | 大小 |
| --- | --- | --- | --- |
| `opencode-desktop-win-x64.exe` | OpenCode Desktop 官方安装包，v2.6.6，Windows 64 位 | 所有人 | 约 161 MB |
| `magpie-windows-amd64.exe` | Magpie 本体官方安装包，v0.1.6900，Windows 64 位 | 自己当路由主机的人 | 约 111 MB |
| `magpie-remote-gateway-main.zip` | 把本机 Magpie 通过 OpenTunnel 共享出去的路由脚本包 | 自己当路由主机的人 | 约 8 KB |
| `opencode-magpie-starter-tutorial.zip` | 这套教程和配置模板的压缩包 | 所有人 | 约 18 KB |

前两个是安装包，从官方 Release 原样转发，没有改动：OpenCode 来自 `anomalyco/opencode` 的 v2.6.6，Magpie 来自 `yetone/magpie-releases` 的 v0.1.6900。校验值在 Release 说明里。

> 新人只用得着 `opencode-desktop-win-x64.exe` 和这套教程。另外两个先放着，等你要自己搭路由再装。

---

## 三步开始

1. 双击 `opencode-desktop-win-x64.exe`，一路下一步，装好 OpenCode Desktop。
2. 打开 `03-把DeepSeek锁进一个路由.md`，照着把配置写进 `C:\Users\<你的用户名>\.config\opencode\opencode.jsonc`，把路由地址和网关密钥填进去（找发给你包的人要）。
3. 完全退出 OpenCode，再重新打开，模型选 `magpie-remote/auto/deepseek-v4.1-flash`，发一句「你好，回复一个字：通」。

收到回复就说明通了。

---

## 教程目录

| 文件 | 讲什么 |
| --- | --- |
| `01-先装OpenCode.md` | OpenCode 是什么，怎么装，装完怎么确认 |
| `02-Magpie和路由.md` | Magpie 是什么；直接用现成路由，或者自己搭一个 |
| `03-把DeepSeek锁进一个路由.md` | 配置文件怎么写，怎么把模型锁死到 DeepSeek |
| `04-常见问题.md` | 连不上、401、模型列表为空、代理、卸载和回滚 |
| `05-从DSH换到OpenCode.md` | 只用过 DSH 的人看这篇：概念对照、旧规则怎么搬过来、日常怎么用 |
| `06-主机怎么发路由.md` | 给路由主机看的：建密钥、把密钥限制成只能用 DeepSeek、发地址、撤销 |
| `config/opencode.jsonc` | 配置模板，复制后改两个占位符就能用 |

**建议阅读顺序**：`01` → `03` → `05` → `04`（遇到问题再翻）。想自己当主机再加 `02` 和 `06`。

---

## 安全提醒

- 网关密钥是密码级别的东西，只私聊发给要用的人，不要贴到公开仓库、截图或群聊里。
- 路由地址本身也别到处发。
- 配置文件只放在自己电脑的用户目录里，不要提交到公开仓库。
- 密钥泄露了，找路由主机的人删掉旧的、重新建一把，然后大家改配置里的 `apiKey`。
