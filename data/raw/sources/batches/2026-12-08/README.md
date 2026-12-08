# 2026-12-08：每日候选（PR #9）逐站核验

本批次合并并核验 [PR #9](https://github.com/ruruamour/ai-relay-atlas/pull/9) 新增的 1 个每日候选域名 `dunduntoken.com`（当日无打开 Issue）。对站方公开页面、文档与公开接口完成只读核验，并在主表与别名表中完成去重比对。未注册登录、未调用推理接口，也未引入任何密钥或联系方式。

## 核验明细

| 类型 | 域名 | 主表主域 | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---:|---|
| 新增中转站（[PR #9](https://github.com/ruruamour/ai-relay-atlas/pull/9)） | `dunduntoken.com` | `dunduntoken.com`（DunDun · 吨吨） | New-API（`/api/status`、`/api/pricing`） | 0 | 官网（`https://dunduntoken.com/zh-cn`）、`/zh-cn/docs/endpoints` 与公开 `/api/status`（`server_address` 与 `api_info` 均为 `https://dunduntoken.com`，TLS 校验通过；`www.dunduntoken.com` SSL 握手异常）确认规范主域为 `dunduntoken.com`，提供 OpenAI、Anthropic（`/v1/messages`）与 Gemini 原生（`/v1beta`）兼容接口；公开 `/api/pricing` 返回 112 个模型，其中 94 个采用 `billing_mode=tiered_expr` 表达式计费、18 个未单列表达式，且全部 112 项 `model_ratio` 均为统一占位值 `37.5`，`/api/status` 使用 `quota_display_type=CUSTOM`（`custom_currency_symbol=⚡️`、`price=1`、`stripe_unit_price=8`）。当前工具链暂不解析 `tiered_expr` 与 `CUSTOM` 混合币种换算，为避免写入失真报价，主表记 `n_models=0` 并留空 `topup_cny_per_usd` |

[逐域核查记录](directory-review.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,195 | 5,196 | +1 家服务（`n_models=0`） |
| [别名表](../../../../relays/aliases.csv) | 4,331 | 4,331 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,290 | 29,290 | +0 个新键（`dunduntoken.com` 已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 273,830 | 273,830 | +0 条报价 |
