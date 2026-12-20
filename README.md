# OpenCode + Magpie 开箱包

给只用过 DSH 的人。在自己电脑上装 OpenCode 和 Magpie，自己申请 DeepSeek 的 Key，**不用找别人要路由地址和密钥**。

## 包里有什么

| 文件 | 是什么 |
| --- | --- |
| `opencode-desktop-win-x64.exe` | OpenCode Desktop 2.6.6，平时用的界面 |
| `magpie-windows-amd64.exe` | Magpie 0.1.6906，把 DeepSeek 接进本机的网关 |
| `opencode-magpie-starter-tutorial.zip` | 本教程 |
| `magpie-remote-gateway-main.zip` | 想把模型共享给别的电脑才用，先不用管 |

安装包官方原样转发，SHA256 在 Release 说明里。

## 三步开始

1. 装两个安装包：OpenCode 和 Magpie。
2. 去 `https://platform.deepseek.com` 申请自己的 API Key，`magpie provider add deepseek sk-你的Key`。
3. 看 `01-自己装一遍.md` 写配置，重开 OpenCode，发一句话。

## 看哪篇

- `01-自己装一遍.md`：从头装到能用。
- `02-常见问题.md`：卡住了看这个。
- `03-换到这套来.md`：以前用 DSH，或有旧网关、旧配置的看这个。
- `附录-共享给别的电脑.md`：想把本机模型共享出去再看，大多数人用不到。

DeepSeek 的 Key 等于钱，别外传。
