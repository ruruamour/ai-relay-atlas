# 2026-12-06：每日候选（PR #7）逐站核验

本批次对 [PR #7](https://github.com/ruruamour/ai-relay-atlas/pull/7) 合入的 11 个每日候选域名逐一完成只读公开接口扫描、首页/文档核验与站内去重比对。最终新增 **9 家中转站**（其中 **7 家**采得公开报价快照，净增 **900 条**报价），另有 **2 个**域名因拦截或超时暂记 `hold`。未注册登录、未调用推理接口，也未绕过验证码/拦截页。

## 来源分布

| 队列来源 | 待核域名 | 新增服务 | 采得公开报价 | 暂缓（hold） |
|---|---:|---:|---:|---:|
| [1sh1ro/ai-api-zhongzhuan](https://github.com/1sh1ro/ai-api-zhongzhuan/blob/main/data/sites.json) | 9 | 8 | 7 | 1 |
| [API中转站](https://www.apizhongzhuanzhan.com/providers) | 2 | 1 | 0 | 1 |
| **合计** | **11** | **9** | **7** | **2** |

## 新增中转站（9 家）

### 采得公开报价快照（7 家）

| 已核实主域 | 站名 | 系统 | 调用主机（如有） | 报价行数 | 站方依据 |
|---|---|---|---|---:|---|
| `11book.ai` | 11book | New-API | `api.11book.ai` | 33 | 官网与 `/docs` 说明提供 OpenAI/Anthropic 兼容按量 API（`https://api.11book.ai/v1`），公开 `/api/pricing` 覆 Claude、GPT、Gemini、Grok |
| `apiniuma.com` | 超稳API (API牛马) - 满血AI模型,绝不降智 | New-API | — | 290 | 公开 `/api/status` 与 `/api/pricing` 覆多厂商模型，公开充值汇率 `6.68274` 元/美元；与 `www.plusapi.cn` 品牌及 288 条报价不同，独立收录 |
| `huanvel.com` | huanvel · Claude拼车 / Codex拼车 | Sub2API | `api.huanvel.com` | 28 | 公开 `/api/v1/settings/public`（`0.2.43`）指定 `https://api.huanvel.com/`，`/api/v1/model-plaza` 列出 28 个模型 |
| `redapi.vip` | 红联 API | Sub2API | — | 124 | 公开 `/api/v1/settings/public`（`2.27.0`）与 `/api/v1/model-plaza` 列出 124 个多厂商模型 |
| `vibeloop.cc` | Loop.Ai | Sub2API | `api.vibeloop.cc` | 62 | 公开 `/api/v1/settings/public`（`0.2.20`）指定 `https://api.vibeloop.cc`，`/api/v1/model-plaza` 列出 62 个模型 |
| `www.plusapi.cn` | 千流API | New-API | — | 290 | 规范域名为 `www.plusapi.cn`（裸域 TLS 握手异常）；公开 `/api/status` 与 `/api/pricing` 列出 290 模型，充值汇率 `6.68274` 元/美元 |
| `zeroshell.top` | ZeroShell | New-API | — | 73 | 公开 `/api/status`（CNY 计价，`price=1`、`usd_exchange_rate=1`）与 `/api/pricing` 列出 73 个模型 |

### 已核实但暂未入表报价（2 家，`n_models=0`）

| 已核实主域 | 站名 | 调用主机 | 站方依据 |
|---|---|---|---|
| `martllm.com` | MartLLM | `api.martllm.com` | 官网、`/llm-api-pricing`（276 文本模型）与 `/docs` 说明提供 OpenAI/Anthropic 兼容多模态 API（`https://api.martllm.com/v1`），另公开 `/api/v1/public/prices` 只读报价 JSON；非标准 New-API/Sub2API 接口，本次主表暂记 `n_models=0` |
| `relayswitch.io` | RelaySwitch | `api.relayswitch.io` | 官网、`/models`（481 模型）与 `/docs` 说明提供 OpenAI 与 Anthropic 兼容代理（`https://api.relayswitch.io/v1`）；无标准公开报价 JSON 接口，本次主表暂记 `n_models=0` |

## 暂缓核验（`hold`，2 家）

| 域名 | 队列来源 | 核验状态 | 暂缓原因 |
|---|---|---|---|
| `pingcode.ai` | `apizhongzhuanzhan.com` | HTTP 403 | 首页及公开接口均返回 Cloudflare Challenge 拦截，按只读不绕过原则暂不入库 |
| `r8api.com` | `1sh1ro/ai-api-zhongzhuan` | 超时（`TimeoutError`） | `r8api.com` 与 `www.r8api.com` 公开页面及接口访问均超时，暂无法核实 |

[逐域核查记录](directory-review.jsonl)保存全部 11 个域名的公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,185 | 5,194 | +9 家服务（7 家含公开报价） |
| [别名表](../../../../relays/aliases.csv) | 4,331 | 4,331 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,288 | 29,288 | +0 个新键（11 域已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 272,930 | 273,830 | +900 条报价 |
