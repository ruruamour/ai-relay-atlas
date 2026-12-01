# 2026-12-01：每日候选队列首轮 24 个域名逐站复核

对 [每日候选队列](../../daily-candidates.jsonl) 累计收录的全部 24 个未核验域名（2026-11-23 首轮 15 个与 2026-11-25 至 2026-11-29 增补 9 个）逐一完成公开接口扫描、首页探活与站方公开页面核验。最终新增 **21 家中转站**、确认 **3 个已有主站别名**，并合入 **14 站**公开报价快照（12 家新站 + 2 家已有主站补齐/刷新）。未调用推理接口，也未核验上游身份。

## 来源分布

| 队列来源 | 待核域名 | 新增服务 | 归入已有站别名 | 其中采得公开报价 |
|---|---:|---:|---:|---:|
| [1sh1ro/ai-api-zhongzhuan](https://github.com/1sh1ro/ai-api-zhongzhuan/blob/main/data/sites.json) | 13 | 13 | 0 | 8 |
| [API中转站](https://www.apizhongzhuanzhan.com/providers) | 9 | 7 | 2 | 4（含已有站补齐/刷新 2 站） |
| [HowToken](https://howtok.net/) | 2 | 1 | 1 | 0 |
| **合计** | **24** | **21** | **3** | **14 站报价快照** |

## 新增中转站（21 家）

### 采得公开报价快照（12 家）

| 已核实主域 | 站名 | 系统 | 报价行数 | 站方依据 |
|---|---|---|---:|---|
| `ai.wisech.com` | 云枢AI——国产大模型提供商 | New-API | 37 | 公开 `/api/status` 与 `/api/pricing` 列出 Qwen、Doubao、GLM、Kimi、DeepSeek、MiniMax 等多厂商模型 |
| `api.levogat.com` | Levogat API | New-API | 299 | 首页声明该域为规范域名（根域 `levogat.com` 为无关制造业站点）；公开 `/api/pricing` 覆 13+ 家族 |
| `beeaicloud.com` | 蜂桥AI | New-API | 61 | 官网说明提供统一 AI 模型 API 中转；公开 `/api/pricing` 覆 OpenAI、Claude、Gemini、DeepSeek、Qwen 等 |
| `boombit.online` | BoomBit | New-API | 14 | 公开 `/api/status` 与 `/api/pricing` 可采 14 个 Claude 系列模型（Anthropic 原生及 OpenAI 兼容接口） |
| `flyrouter.ai` | FlyRouter | New-API | 62 | 官网说明一把密钥接入 Claude、GPT、Gemini、Grok 等；公开 `/api/pricing` 覆 12 个家族 |
| `jiujiuapi.com` | JiuJiu API | New-API | 116 | 公开 `/api/status` 与 `/api/pricing` 覆 Gemini、Claude、OpenAI、Grok、Doubao、Qwen 等 9 个家族 |
| `l7shop.xyz` | 低价中转站deepseek，gpt 。L7shop | Sub2API | 19 | 公开 `/api/v1/settings/public` 与 `/api/v1/model-plaza` 覆 OpenAI、GLM、DeepSeek、Kimi、MiniMax |
| `mirgo.top` | Mirgo | New-API | 63 | 官网说明提供 OpenAI 兼容与 Anthropic 格式多模型接口；公开 `/api/pricing` 覆 10 个家族 |
| `newapi.xingqiaoapi.cn` | 星桥 | New-API | 196 | 官网声明规范域名为 `newapi.xingqiaoapi.cn`；公开 `/api/pricing` 覆 12 个家族 |
| `token-x.com` | Token-X | New-API | 14 | 浏览器实核首页说明统一 API 聚合 Claude、GPT、Gemini 等多提供商；当前 `/api/pricing` 在线 14 个 OpenAI 模型 |
| `www.token8341.com` | 8341Token 工厂 | New-API | 60 | 官网比价表覆盖 9 家厂商并在首页给出 `api.token8341.com/v1`，通过 `api_host=api.token8341.com` 采得 60 模型报价 |
| `znbcode.com` | znbcode | Sub2API | 45 | 官网说明提供 OpenAI 兼容与 Anthropic 原生接口；公开 `/api/v1/model-plaza` 覆 7 个家族 |

### 已核实但无公开报价接口（9 家，`n_models=0`）

| 已核实主域 | 站名 | 调用主机（如有） | 站方依据 |
|---|---|---|---|
| `a2agent.me` | A2Agent | — | 首页及 `/models` 列出 GLM、Kimi、DeepSeek、Qwen 与 MiniMax 共 23 个模型；公开 Sub2API 设置接口可用 |
| `api.honglin.asia` | Horizon API | — | 浏览器实核首页说明提供 OpenAI 与 Anthropic 接口（主推 GPT-6 与 Claude Opus 5）；公开 Sub2API 设置接口可用 |
| `eirouter.ai` | eirouter.ai | `api.eirouter.ai` | 浏览器实核首页说明连接 Claude、GPT、Gemini，示例指向 `api.eirouter.ai/openai/v1`（Sub2API）；未见与 `www.eirouter.com` 关联声明 |
| `gptx.cc` | GPTX.CC | `api.gptx.cc` | 首页说明接入 GPT、Claude 与 Gemini，给出 `api.gptx.cc/v1`（Sub2API）及 `¥1=$1` 额度说明 |
| `modelrush.ai` | ModelRush | — | 官网及 `/models` 列出 OpenAI、Grok、DeepSeek、MiniMax 与 Qwen 统一 OpenAI 兼容接口 |
| `onomeo.com` | onomeo | — | 官网及 `/models` 列出 Anthropic、OpenAI、Google、DeepSeek、Qwen、xAI 等 45 个模型 |
| `platform.zhizengzeng.com` | 智增增API | `api.zhizengzeng.com` | 浏览器实核平台首页与 `doc.zhizengzeng.com/doc-3979947` 列出 500+ 多厂商模型并指定 `api.zhizengzeng.com/v1` |
| `www.codebyai.net` | Code By AI | — | 官网规范域名为 `www.codebyai.net`，`/pricing` 说明一把密钥接入 Claude、GPT/Codex、Gemini、Grok 与 DeepSeek |
| `www.getoken.tech` | GeToken | `api.getoken.tech` | 浏览器实核首页、`/pricing` 与 `/tutorial` 说明聚合 Claude、GPT 与 Gemini，指定 `api.getoken.tech/v1` |

## 已有主站的已核实别名（3 个）

以下 3 个候选均对应主表中既有服务，写入[审核过的映射](../../../../relays/reviewed-aliases.csv)，不重复建站：

| 候选别名 | 已有规范主域 | 站方核验依据与主站更新 |
|---|---|---|
| `agent.midalo.ai` | `midalo.ai`（Midalo） | 首页重定向至 `midalo.ai`，且两域 `/api/status` 与 `/api/pricing`（89 模型、充值价 7.3 元/美元）完全一致；同步为主站补齐 89 条报价 |
| `aicodewith.ai` | `aicodewith.com`（AICodeWith） | 已收录主域 `aicodewith.com` 直接跳转至 `https://aicodewith.ai/zh`，文档说明覆盖多厂商模型；保持既有主域，登记新域为别名 |
| `hziai.cc` | `api.hzapi.vip`（HZ- API） | 浏览器实核 `hziai.cc` 页脚声明「主站 hziai.cc · 网关 api.hzapi.vip」，首页给出 `https://api.hzapi.vip/v1`，两域 Sub2API 设置与模型广场（44 模型）完全一致；同步刷新主站报价（39 → 44） |

[逐域核查记录](directory-review.jsonl)保存全部 24 个队列域名的公开页面链接、状态码与核验摘要。

## 同日社区 Issue 收录核验（2 家）

同日另核验 2 条仓库收录 Issue，依据另存于 [directory-review-issues.jsonl](directory-review-issues.jsonl)：

| Issue | 已核实主域 | 站名 | 系统 | 报价行数 | 站方依据 |
|---|---|---|---|---:|---|
| [#1](https://github.com/ruruamour/ai-relay-atlas/issues/1) | `api.yisama.asia` | YisamaAPI | New-API | 92 | 公开 `/api/status` 与 `/api/pricing` 覆豆包、OpenAI、Claude、Gemini、DeepSeek 等 14 家族，公开充值价 `¥1/$` |
| [#2](https://github.com/ruruamour/ai-relay-atlas/issues/2) | `otterapi.top` | OtterAPI | Sub2API | 41 | 公开 `/api/v1/settings/public`（`0.2.23`）与 `/api/v1/model-plaza` 覆 Claude、OpenAI、Gemini、DeepSeek 等 7 家族，广场说明纯按量计费且 `¥1=$1` |

## 本批次的净变化

- **每日队列 24 域首轮复核**：中转站主表 `5,165 → 5,186`（+21），别名 `4,328 → 4,331`（+3），报价 `271,412 → 272,492`（+1,080）。
- **随后数据清洗（`5124cf1`）**：剔除 5 个无报价 `微信服务器` 伪站（`5,186 → 5,181`），归一 `model_base` 分裂。
- **社区 Issue #1、#2 增补**：中转站主表 `5,181 → 5,183`（+2），报价 `272,491 → 272,624`（+133），候选索引 `29,273 → 29,275`（+2）。
