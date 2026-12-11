# 2026-12-11：每日候选（PR #13）与社区收录 Issue #12/#14 逐站核验

本批次合并并核验 [PR #13](https://github.com/ruruamour/ai-relay-atlas/pull/13) 新增的 1 个每日候选域名（`ainb.plus`），以及社区提交的 [Issue #12](https://github.com/ruruamour/ai-relay-atlas/issues/12)（`api.cingsi.xyz`）与 [Issue #14](https://github.com/ruruamour/ai-relay-atlas/issues/14)（`www.litehub.cc`）。对各站公开页面、文档与只读公开接口完成核验，并在主表、别名表与全库报价中完成去重比对。最终新增 **3 家中转站**（其中 **1 家**合入 **25 条**公开报价，**2 家**因 `tiered_expr` / 占位 `model_ratio` 暂记 `n_models=0`，无新增别名）。未注册登录、未调用推理接口，也未引入任何密钥或个人联系方式。

## 核验明细

| 类型 | 域名 | 主表主域 | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---:|---:|---|
| 新增中转站（[PR #13](https://github.com/ruruamour/ai-relay-atlas/pull/13)） | `ainb.plus` | `ainb.plus`（NEXUS AI） | New-API（`/api/status`、`/api/pricing`） | 0 | 官网（`www.ainb.plus`、`api.ainb.plus` 与 `coolhs.com` 同站页面）、`docs.coolhs.com`（`docs.ainb.plus` 重定向）与 `/api/status`（`v0.1.0-nexus.1`，`api_info` 主线路 `https://ainb.plus/v1`，`price=1`、`quota_display_type=CNY`、`¥1=$1` 结算，TLS 校验通过）确认规范主域为 `ainb.plus`，提供 OpenAI/Anthropic/Gemini 兼容多厂商接口，与库内 `ainb.space`、`ainb.top`、`one.ainb.space` 品牌与部署均独立；公开 `/api/pricing` 含 46 模型（9 项 `tiered_expr`、14 项 `model_ratio` 为占位值 `37.5`），为避免写入失真报价，本次主表记 `n_models=0` |
| 新增中转站（[Issue #12](https://github.com/ruruamour/ai-relay-atlas/issues/12)） | `api.cingsi.xyz` | `api.cingsi.xyz`（辞思 API） | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 25 | 官网、`/intro`、`/v1/models`（401 鉴权）与公开 `/api/v1/settings/public`（`0.2.28`，`api_base_url=https://api.cingsi.xyz/v1`，`model_plaza_require_auth=false`，TLS 校验通过；裸域与 `www.cingsi.xyz` TLS 握手异常）确认规范主域为 `api.cingsi.xyz`。站方公开 `/api/v1/model-plaza` 已免登录可读，明确标注人民币计价（`¥1=¥1`），列出 `GPT-不降智`（`0.1x`）、`国模`（`0.1x`）与 `Kimi-全系列模型`（`0.15x`）共 25 个模型，按 `topup_cny_per_usd=1` 采入全部 25 条报价保留实付人民币原值 |
| 新增中转站（[Issue #14](https://github.com/ruruamour/ai-relay-atlas/issues/14)） | `www.litehub.cc` | `www.litehub.cc`（LiteHub API） | New-API（`/api/status`、`/api/pricing`） | 0 | 官网、`/pricing`、`/v1/models`（401 鉴权）与公开 `/api/status`（`v0.0.0`，`server_address=https://www.litehub.cc`，`price=1`、`quota_display_type=CNY`，TLS 校验通过；`litehub.cc` 同站、`api.litehub.cc` TLS 握手异常）确认规范主域为 `www.litehub.cc`，提供 OpenAI 兼容多厂商接口。公开 `/api/pricing` 含 33 模型（`GPT-Pro` 分组倍率 `0.14x`），其中全部 6 个 GPT 对话模型采用 `billing_mode=tiered_expr` 且 `model_ratio` 为占位值 `37.5` 或与表达式口径不一致，为避免写入失真或不完整报价，本次主表记 `n_models=0` |

[每日候选逐域核查记录](directory-review.jsonl)与[社区 Issue 核查记录](directory-review-issues.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,200 | 5,203 | +3 家服务（1 家含 25 条公开报价，2 家 `n_models=0`） |
| [别名表](../../../../relays/aliases.csv) | 4,332 | 4,332 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,296 | 29,298 | +2 个新键（`api.cingsi.xyz`、`www.litehub.cc`；3 域已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 273,948 | 273,973 | +25 条报价 |
