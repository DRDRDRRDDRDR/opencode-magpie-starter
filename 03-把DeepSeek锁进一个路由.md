# 03 把 DeepSeek 锁进一个路由

这一节做完以后，OpenCode 只有一个模型入口 `magpie`，默认模型固定是 DeepSeek，会话标题这类辅助任务也走同一个入口。

这里的「路由」就是你本机的 Magpie，地址固定是 `http://127.0.0.1:3425`。不用找别人要。

## 配置文件放哪里

Windows 上的路径是：

```
C:\Users\<你的用户名>\.config\opencode\opencode.jsonc
```

目录不存在就自己新建 `.config\opencode` 两层文件夹。文件如果已经存在，先复制一份改名叫 `opencode.jsonc.bak` 备份。

> 注意是用户目录下的 `.config\opencode`，不是 OpenCode 安装目录。

## 完整配置模板

把下面内容整段复制进去，只需要改一个地方：

- `<MODEL>`：换成你在 `magpie models` 里看到的 DeepSeek 模型名，比如 `deepseek/deepseek-chat`，或者 `auto/deepseek-v4.1-flash`

```jsonc
{
  "$schema": "https://opencode.ai/config.json",

  // 默认模型：锁死到本机 Magpie 上的 DeepSeek
  "model": "magpie/<MODEL>",

  "providers": {
    "magpie": {
      "name": "magpie",
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        // 本机 Magpie 的地址，固定这个，不用改
        "baseURL": "http://127.0.0.1:3425/v1",
        // 本机访问不需要真密钥，填 magpie 占位即可
        "apiKey": "magpie"
      },
      // 从 Magpie 的 /v1/models 自动发现模型
      "discovery": { "format": "openai" }
    }
  },

  // 会话标题这类辅助任务也走同一个入口，避免跑到别家模型
  "agents": {
    "title": {
      "model": "magpie/<MODEL>"
    }
  }
}
```

仓库里的 `config/opencode.jsonc` 就是这份模板。

举个例子，如果你的模型名是 `deepseek/deepseek-chat`，改完就是这样：

```jsonc
"model": "magpie/deepseek/deepseek-chat",
...
"agents": { "title": { "model": "magpie/deepseek/deepseek-chat" } }
```

## 每个字段在说什么

- `model`：OpenCode 启动时默认用的模型。格式是 `供应商ID/模型ID`，这里是 `magpie/deepseek/deepseek-chat`。
- `providers.magpie`：声明一个叫 `magpie` 的供应商，指向你本机的 Magpie。
- `package`：OpenCode V2 的 OpenAI 兼容适配器，固定写 `@opencode/ai/providers/openai-compatible`。
- `settings.baseURL`：本机 Magpie 的 `/v1` 地址，固定 `http://127.0.0.1:3425/v1`。
- `settings.apiKey`：本机访问 Magpie 不需要真密钥，填 `magpie` 占位就行。真正管 DeepSeek 的是 Magpie 里那把 DeepSeek Key。
- `discovery`：启动时去 Magpie 的 `/v1/models` 拉模型列表。
- `agents.title.model`：生成会话标题用的模型，也指到同一个 DeepSeek。

## 为什么这样就算锁死了

1. 配置文件里只声明了 `magpie` 这一个 provider，没有别的供应商入口。
2. 默认模型和标题模型都写死成同一个 DeepSeek。
3. 真正的钥匙在 Magpie 里：你只往里加了 DeepSeek 一个供应商，OpenCode 只能从 Magpie 拿 DeepSeek。

## 模型名对不上怎么办

先看 Magpie 实际列出来的名字：

```powershell
curl.exe -s http://127.0.0.1:3425/v1/models
```

从返回的 JSON 里找到 DeepSeek 那一条的 `id`，把 `model` 和 `agents.title.model` 里的模型 ID 换成它。前缀 `magpie/` 保持不变。

## 写完怎么测

1. 完全退出 OpenCode Desktop（托盘图标也要退），再重新打开。
2. 看模型选择器里有没有 `magpie` 分组，默认是不是你的 DeepSeek。
3. 新建一个会话，发一句「你好，回复一个字：通」。
4. 能收到回复就通了。

如果提示连不上、模型列表为空，看 `04-常见问题.md`。

## 回滚

把 `opencode.jsonc` 删掉，或者用之前备份的 `opencode.jsonc.bak` 覆盖回去，然后重启 OpenCode，就会回到配置之前的状态。

---

## 附：进阶用法，连别人的远程路由

只有当你用的是别人共享出来的路由，才需要下面这份。地址和密钥找那个人要，填法不一样：

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "model": "magpie-remote/<MODEL>",
  "providers": {
    "magpie-remote": {
      "name": "magpie-remote",
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        "baseURL": "<ROUTE_URL>/v1",
        "apiKey": "<GATEWAY_KEY>"
      },
      "discovery": { "format": "openai" }
    }
  },
  "agents": { "title": { "model": "magpie-remote/<MODEL>" } }
}
```

完整说明看 `06-主机怎么发路由.md`。仓库里的 `config/opencode-remote.jsonc` 是这份模板。
