# 02 自己装 Magpie，自己接 DeepSeek

## 先说清楚：这套是「自己搭自己的」

每个人的 OpenCode 都连**自己电脑上**的 Magpie。Magpie 负责把 DeepSeek 接进来。

所以你不需要找任何人要路由地址、网关密钥。你只要：

1. 装 Magpie
2. 自己申请一个 DeepSeek 的 API Key
3. 把 Key 填进自己的 Magpie
4. 让 OpenCode 连本机的 Magpie

DeepSeek 的 Key 是你自己的，用多少、充多少钱都在你自己账号里，跟别人无关。

## 第 1 步：装 Magpie

双击 Release 里的 `magpie-windows-amd64.exe`，按提示装完。

装完新开一个 PowerShell 窗口确认：

```powershell
magpie --version
```

有版本号就说明装好了。默认安装目录是 `C:\Users\<你的用户名>\AppData\Local\Programs\magpie`。

## 第 2 步：申请自己的 DeepSeek API Key

1. 打开 `https://platform.deepseek.com`，注册或登录。
2. 进「API Keys」页面，点「创建 API Key」。
3. 复制那串 `sk-...`，先存到记事本里。这个 Key 只显示一次。

这个 Key 就是你的「源」。不想用 DeepSeek，也可以用 Magpie 支持的其他供应商，比如 Kimi、智谱、MiniMax，方法一样，见第 3 步的预设列表。

## 第 3 步：把 Key 加进 Magpie

```powershell
magpie provider add deepseek sk-你的DeepSeek密钥
```

再看一眼有没有加上：

```powershell
magpie providers
```

列表里出现 DeepSeek 就对了。

想加别的供应商，用 `magpie presets` 看可用的预设名，再 `magpie provider add <预设名> <key>`。比如 Kimi 是 `magpie provider add moonshot <key>`，智谱是 `magpie provider add zhipu <key>`。

## 第 4 步：确认本机网关在跑

```powershell
magpie status
```

看到类似 `magpie 0.1.x serves the gateway on [::]:3425` 就对了。

本机自用**不需要**打开局域网共享。默认只监听本机，最安全。如果你之前开过，可以关掉：

```powershell
magpie lan off
```

## 第 5 步：看 DeepSeek 的模型叫什么

```powershell
magpie models
```

找到 DeepSeek 那几行，记下完整名字。常见是：

- `deepseek/deepseek-chat`
- `deepseek/deepseek-reasoner`

也可能是聚合组的名字，比如 `auto/deepseek-v4.1-flash`。后面写配置要用这个完整名字。

## 第 6 步：本机验证一下

本机访问 Magpie 不用密钥，直接请求：

```powershell
curl.exe -s -o NUL -w "%{http_code}`n" http://127.0.0.1:3425/v1/models
```

返回 `200` 就对了。再看到模型列表就没问题：

```powershell
curl.exe -s http://127.0.0.1:3425/v1/models
```

## 进阶：想把模型共享给别的电脑

那是可选功能，需要开局域网共享、建网关密钥、跑隧道脚本。看 `06-主机怎么发路由.md`。绝大多数人用不到。

## 下一步

Magpie 装好、Key 加好以后，看 `03-把DeepSeek锁进一个路由.md` 写 OpenCode 的配置。
