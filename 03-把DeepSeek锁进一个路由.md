# 03 把 DeepSeek 锁进一个路由

这一节做完以后，OpenCode 只有一个模型入口 `magpie-remote`，默认模型固定是 DeepSeek，会话标题这类辅助任务也走同一个入口。

## 配置文件放哪里

Windows 上的路径是：

```
C:\Users\<你的用户名>\.config\opencode\opencode.jsonc
```

目录不存在就自己新建 `.config\opencode` 两层文件夹。文件如果已经存在，先复制一份改名叫 `opencode.jsonc.bak` 备份。

> 注意是用户目录下的 `.config\opencode`，不是 OpenCode 安装目录。

## 完整配置模板

把下面内容整段复制进去，只需要改两个占位符：

- `<ROUTE_URL>`：路由地址，**完整 URL，带 `https://`，结尾不要带斜杠，也不要带 `/v1`**。例如 `https://magpie.ccf5ucl37ayj.opentunnel.xyz`
- `<GATEWAY_KEY>`：网关密钥，形如 `sk-magpie-key-...`

```jsonc
{
  "$schema": "https://opencode.ai/config.json",

  // 默认模型：锁死到 magpie-remote 这条路由上的 DeepSeek
  "model": "magpie-remote/auto/deepseek-v4.1-flash",

  "providers": {
    "magpie-remote": {
      "name": "magpie-remote",
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        "baseURL": "<ROUTE_URL>/v1",
        "apiKey": "<GATEWAY_KEY>"
      },
      // 从网关的 /v1/models 自动发现模型
      "discovery": { "format": "openai" }
    }
  },

  // 会话标题这类辅助任务也走同一个入口，避免跑到别家模型
  "agents": {
    "title": {
      "model": "magpie-remote/auto/deepseek-v4.1-flash"
    }
  }
}
```

仓库里的 `config/opencode.jsonc` 就是这份模板，可以直接复制。

改完以后，模板里长这样（示例，地址和密钥是假的）：

```jsonc
"model": "magpie-remote/auto/deepseek-v4.1-flash",
"providers": {
  "magpie-remote": {
    "package": "@opencode/ai/providers/openai-compatible",
    "settings": {
      "baseURL": "https://magpie.ccf5ucl37ayj.opentunnel.xyz/v1",
      "apiKey": "sk-magpie-key-这里换成你的密钥"
    },
    "discovery": { "format": "openai" }
  }
}
```

## 每个字段在说什么

- `model`：OpenCode 启动时默认用的模型。格式是 `供应商ID/模型ID`，这里就是 `magpie-remote/auto/deepseek-v4.1-flash`。
- `providers.magpie-remote`：声明一个叫 `magpie-remote` 的供应商。名字可以自己起，但 `model` 里的前缀要和它一致。
- `package`：OpenCode V2 的 OpenAI 兼容适配器，固定写 `@opencode/ai/providers/openai-compatible`。
- `settings.baseURL`：Magpie 路由的 `/v1` 地址。OpenCode 只往这一个地址发请求。模板里已经拼了 `/v1`，所以 `<ROUTE_URL>` 不要再带 `/v1`。
- `settings.apiKey`：网关密钥。
- `discovery`：启动时去网关的 `/v1/models` 拉模型列表。
- `agents.title.model`：生成会话标题用的模型，也指到同一个 DeepSeek，避免默认跑到别的模型上去。

## 为什么这样就算锁死了

1. 配置文件里只声明了 `magpie-remote` 这一个 provider，没有别的供应商入口。
2. 默认模型和标题模型都写死成 `magpie-remote/auto/deepseek-v4.1-flash`。
3. 真正的兜底在网关那一层：路由主机上用 `magpie gateway-key models` 把这把密钥限制成只能调 DeepSeek 模型。就算别人改了配置，网关也只放行 DeepSeek。

## 模型名对不上怎么办

如果你拿到的路由里 DeepSeek 模型名不是 `auto/deepseek-v4.1-flash`，先查网关实际列出来的名字：

```powershell
curl.exe -s -H "Authorization: Bearer <GATEWAY_KEY>" <ROUTE_URL>/v1/models
```

从返回的 JSON 里找到 DeepSeek 那一条的 `id`，把 `model` 和 `agents.title.model` 里的模型 ID 换成它。前缀 `magpie-remote/` 保持不变。

如果网关那边把密钥限制成了只能用 DeepSeek，`/v1/models` 里就只会列出 DeepSeek 的模型，挑一个填进去即可。

## 写完怎么测

1. 完全退出 OpenCode Desktop（托盘图标也要退），再重新打开。
2. 看模型选择器里有没有 `magpie-remote` 分组，默认是不是 DeepSeek。
3. 新建一个会话，发一句「你好，回复一个字：通」。
4. 能收到回复就通了。

如果提示 401、403、502 或者模型列表为空，看 `04-常见问题.md`。

## 回滚

把 `opencode.jsonc` 删掉，或者用之前备份的 `opencode.jsonc.bak` 覆盖回去，然后重启 OpenCode，就会回到配置之前的状态。
