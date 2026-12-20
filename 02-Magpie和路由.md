# 02 Magpie 和路由

## Magpie 是什么

Magpie 是一个跑在本机的模型网关，默认监听 `127.0.0.1:3425`。你在 Magpie 里添加 DeepSeek 的 API Key，或者登录其他账号，Magpie 把它们统一包装成一个 OpenAI 兼容的 `/v1` 接口。

OpenCode 只需要连这一个接口，就能用 Magpie 里的所有模型。这就是「把所有模型锁到一个路由里」的意思。

## 两种用法，先对号入座

### 用法 A：直接用别人搭好的路由

这是最常见的情况。发给你这个包的人会私下给你两样东西：

- 路由地址，形如 `https://<路由名>.<隧道域名>/v1`
- 网关密钥，形如 `sk-magpie-key-...`

拿到这两样，直接跳到 `03-把DeepSeek锁进一个路由.md` 写配置。你本机不用装 Magpie，也不用装 Bun。

### 用法 B：自己当主机，搭一个路由

只有你想给别的机器共享模型时才需要。你需要：

- 装好 Magpie 本体并登录，或者添加 DeepSeek 的 API Key
- 装 Bun
- 登录 OpenTunnel，也就是 OpenCode 远程配对用的那个隧道
- 用作者的 `magpie-remote-gateway-main.zip` 这个包

## 用法 B 的完整步骤

### 1. 装 Magpie

到 usemagpie.ai 下载 Windows 版，或者到 GitHub 的 `yetone/magpie-releases` 下载 `magpie-windows-amd64.exe`，双击安装。

装完打开 Magpie，在「供应商」里添加 DeepSeek，粘贴 API Key，保存。确认命令行里能执行 `magpie --version`。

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

屏幕上会显示一串 `sk-magpie-key-...`，只显示这一次，马上记下来。下面用 `<GATEWAY_KEY>` 代替它。

### 4. 把这把密钥锁到 DeepSeek

先看网关里有哪些模型：

```powershell
magpie models
```

记下 DeepSeek 模型的完整名字，比如 `deepseek/...` 或 `auto/deepseek-v4.1-flash`，然后限制这把密钥只能调用这些模型：

```powershell
magpie gateway-key models <密钥ID> <模型名1> <模型名2>
```

需要限速时可以再加：

```powershell
magpie gateway-key limit <密钥ID> <每秒请求数>
```

密钥 ID 用 `magpie gateway-key list` 查看。

### 5. 装 Bun，启动隧道

装 Bun 之后，解压 `magpie-remote-gateway-main.zip`，在解压出来的目录里执行：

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

再发一条真实对话确认：

```powershell
curl.exe -s https://<路由名>.<隧道域名>/v1/chat/completions -H "Authorization: Bearer <GATEWAY_KEY>" -H "Content-Type: application/json" -d "{\"model\":\"<模型名>\",\"messages\":[{\"role\":\"user\",\"content\":\"回复一个字：通\"}],\"max_tokens\":16}"
```

### 8. 把地址和密钥交给使用者

把 `status.json` 里的 `url` 加上 `/v1`，和 `<GATEWAY_KEY>` 一起私下发给对方。不要贴到公开仓库或群聊。

## 下一步

不管是用法 A 还是用法 B，接下来都看 `03-把DeepSeek锁进一个路由.md`。
