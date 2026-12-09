# 2026-12-09：每日候选（PR #10）逐站核验

本批次合并并核验 [PR #10](https://github.com/ruruamour/ai-relay-atlas/pull/10) 新增的 3 个每日候选域名（`555aiapi.com`、`hajimi.men`、`yzapi.dev`；当日无打开 Issue）。对各站公开页面、文档与公开接口完成只读核验，并在主表、别名表与全库报价集合中完成去重比对。最终新增 **2 家中转站**（其中 **1 家**合入 **106 条**公开报价）、确认 **1 个既有主站别名**并写入[审核过的映射](../../../../relays/reviewed-aliases.csv)。未注册登录、未调用推理接口，也未引入任何密钥或联系方式。

## 核验明细

| 类型 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 已有主站别名（[PR #10](https://github.com/ruruamour/ai-relay-atlas/pull/10)） | `555aiapi.com` | `555codex.xyz`（555） | — | New-API（`/api/status`、`/api/pricing`） | 0（沿用主站既有 39 条） | 两域公开 `/api/status` 返回完全一致的 `system_name`（`555`）、`start_time`、`server_address`（`https://555codex.xyz`）与 `api_info`（`https://555codex.xyz/v1`），且 `/api/pricing`（39 模型）字节级一致；记为 `555codex.xyz` 别名不重复建站。因实时 `/api/pricing` 中 17 个模型采用 `tiered_expr` 且与 `model_ratio` 不一致，本次仅刷新主域探活，保留既有报价行 |
| 新增中转站（[PR #10](https://github.com/ruruamour/ai-relay-atlas/pull/10)） | `hajimi.men` | `hajimi.men`（哈吉米 API） | `api.hajimi.men` | New-API（`/api/status`、`/api/pricing`） | 0 | 公开文档 `https://docs.hajimi.men/` 与 `/api/status`（`server_address=https://hajimi.men`、`api_info=https://api.hajimi.men`，TLS 均通过；`www.hajimi.men` TLS 握手异常）确认主域与推荐接口主机，提供 OpenAI/Anthropic 兼容多厂商接口，与库内 `hajimi.chat`、`sub.hajimi.my` 及 `lanxiu.cc` 部署独立；公开 `/api/pricing` 含 83 模型，其中 81 项采用 `billing_mode=tiered_expr`、82 项 `model_ratio` 为统一占位值 `37.5`，且文档说明充值比例以钱包页实时显示为准，本次主表记 `n_models=0` 并留空 `topup_cny_per_usd` |
| 新增中转站（[PR #10](https://github.com/ruruamour/ai-relay-atlas/pull/10)） | `yzapi.dev` | `yzapi.dev`（云舟API） | `api.yzapi.dev` | New-API 兼容报价（后端 Sub2API `0.2.28`） | 106 | 官网（CloudArkAPI，`www.yzapi.dev` 重定向至 `yzapi.dev`）、`/docs`、`/faq`、`/llms-full.txt` 与 `/api/v1/settings/public` 确认主域为 `yzapi.dev`、推荐接口主机为 `api.yzapi.dev`，公开声明 `¥1=$1` 结算，覆盖 Anthropic、OpenAI、Gemini、Grok、DeepSeek、GLM、Kimi、MiniMax、Qwen 等多厂商与生图接口；站方另提供 New-API 兼容 `/api/status`（`price=1`、`usd_exchange_rate=7.2`）与 `/api/pricing`（106 模型：77 项按 token、29 项按次，已将 42 项国产模型由人民币按 7.2 折算为统一美元额度口径），按此采入全部 106 条报价；与库内 `www.yunzhouapi.com`、`cli.999554.xyz` 品牌及部署独立 |

[逐域核查记录](directory-review.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,196 | 5,198 | +2 家服务（1 家含 106 条公开报价，1 家 `n_models=0`） |
| [别名表](../../../../relays/aliases.csv) | 4,331 | 4,332 | +1（`555aiapi.com → 555codex.xyz`） |
| [候选索引](../../candidate-index.jsonl) | 29,293 | 29,293 | +0 个新键（3 域已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 273,830 | 273,936 | +106 条报价 |
