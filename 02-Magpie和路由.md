# 02 Magpie 和路由

## Magpie 是什么

Magpie 是一个跑在本机的模型网关，默认监听 `127.0.0.1:3425`。

你在 Magpie 里添加 DeepSeek 的 API Key，或者登录其他账号，Magpie 把它们统一包装成一个 OpenAI 兼容的 `/v1` 接口。OpenCode 只需要连这一个接口，就能用 Magpie 里的模型。

这就是「把模型锁到一个路由里」的意思：**OpenCode 这边只有一个入口，入口后面是 Magpie，Magpie 里基本只放 DeepSeek。**

## 两种用法，先对号入座

### 用法 A：直接用别人搭好的路由（新人最常见）

发给你这个包的人会私下给你两样东西：

- **路由地址**，形如 `https://<路由名>.<隧道域名>`，例如 `https://magpie.ccf5ucl37ayj.opentunnel.xyz`
- **网关密钥**，形如 `sk-magpie-key-...`

拿到这两样，直接跳到 `03-把DeepSeek锁进一个路由.md` 写配置。

你本机不用装 Magpie，不用装 Bun，什么都不用配。

### 用法 B：自己当主机，搭一个路由

只有你想把本机的 Magpie 共享给别的电脑时才需要。你需要：

- 装好 Magpie 本体（Release 里的 `magpie-windows-amd64.exe`），里面只放 DeepSeek 的 API Key
- 装 Bun（跑路由脚本用）
- 登录过 OpenTunnel，或者让脚本自动建一个身份
- 解压 `magpie-remote-gateway-main.zip`

## 用法 B 的完整步骤

### 1. 装 Magpie

双击 Release 里的 `magpie-windows-amd64.exe`，按提示装完。

装完打开 Magpie，在「供应商」里添加 DeepSeek，粘贴 API Key，保存。也可以用命令行：

```powershell
magpie provider add deepseek sk-你的DeepSeek密钥
```

确认命令行能跑：

```powershell
magpie --version
```

> 想让这个网关「基本只用 DeepSeek」，就在这里只添加 DeepSeek 一个供应商。后面第 4 步还会把网关密钥再锁一次，双保险。

### 2. 打开局域网共享

```powershell
magpie lan on
magpie lan
```

看到 `Share on local network: on` 就对了。这时 3425 端口会监听在 `0.0.0.0` 上。

### 3. 建一把网关密钥

```powershell
magpie gateway-key add remote-machines
```

屏幕上会显示一串 `sk-magpie-key-...`，**只显示这一次**，马上记下来。下面用 `<GATEWAY_KEY>` 代替它。

### 4. 把这把密钥锁到 DeepSeek

先看网关里有哪些模型：

```powershell
magpie models
```

找到 DeepSeek 那几行的完整名字（格式是 `供应商/模型`，比如 `deepseek/deepseek-chat`，也可能是聚合组 `auto/deepseek-v4.1-flash`）。

然后限制这把密钥只能调用这些模型：

```powershell
magpie gateway-key models <密钥ID> deepseek/*
```

`<密钥ID>` 用 `magpie gateway-key list` 查看。`deepseek/*` 表示 DeepSeek 这个供应商下的所有模型；想精确到某一个就写全名，比如 `deepseek/deepseek-chat`。可以一次写多个，用空格隔开。

需要限速时可以再加：

```powershell
magpie gateway-key limit <密钥ID> <每秒请求数>
```

### 5. 装 Bun，启动隧道

到 `https://bun.sh` 装 Bun。在 PowerShell 里先落盘再跑：

```powershell
curl.exe -fsSL https://bun.sh/install.ps1 -o "$env:TEMP\bun-install.ps1"
powershell -ExecutionPolicy Bypass -File "$env:TEMP\bun-install.ps1"
```

装完新开一个 PowerShell 窗口确认：

```powershell
bun --version
```

解压 `magpie-remote-gateway-main.zip`，在解压出来的目录里执行：

```powershell
bun add @opentunnel/client
bun tunnel-magpie.mjs
```

脚本会自动探测本机局域网 IP，把 OpenTunnel 的 `magpie` 路由指到 `<局域网IP>:3425`，并把结果写进同目录的 `status.json`：

```json
{
  "url": "https://<路由名>.<隧道域名>",
  "target": "<局域网IP>:3425",
  "route": "magpie"
}
```

如果当前网络访问不了 `opentunnel.xyz`，先设代理再跑：

```powershell
$env:MAGPIE_TUNNEL_PROXY = "http://127.0.0.1:<代理端口>"
bun tunnel-magpie.mjs
```

### 6. 设置开机自启

在同一个目录执行：

```powershell
powershell -ExecutionPolicy Bypass -File install-autostart.ps1
```

它会生成 `start-hidden.vbs` 并写进当前用户的启动项，不需要管理员权限。要移除时加 `-Remove`。

### 7. 验证路由

无密钥访问应该返回 401：

```powershell
curl.exe -s -o NUL -w "%{http_code}\n" https://<路由名>.<隧道域名>/v1/models
```

带密钥访问应该返回 200，并列出模型：

```powershell
curl.exe -s -H "Authorization: Bearer <GATEWAY_KEY>" https://<路由名>.<隧道域名>/v1/models
```

再发一条真实对话确认（PowerShell 写法，避免 curl 在 PowerShell 里的引号坑）：

```powershell
$body = @{
  model      = "auto/deepseek-v4.1-flash"
  messages   = @(@{ role = "user"; content = "Reply with one word: pong" })
  max_tokens = 256
} | ConvertTo-Json -Depth 5

Invoke-RestMethod -Uri "https://<路由名>.<隧道域名>/v1/chat/completions" `
  -Method Post `
  -Headers @{ Authorization = "Bearer <GATEWAY_KEY>" } `
  -ContentType "application/json" `
  -Body $body
```

返回里的 `choices[0].message.content` 应该是 `pong`。

### 8. 把地址和密钥交给使用者

把 `status.json` 里的 `url` 加上 `/v1`，和 `<GATEWAY_KEY>` 一起私下发给对方。不要贴到公开仓库或群聊。

详细的「主机要做什么、怎么撤销」，看 `06-主机怎么发路由.md`。

## 下一步

不管是用法 A 还是用法 B，接下来都看 `03-把DeepSeek锁进一个路由.md`。
