# 2026-12-12：每日候选（PR #15）与社区收录 Issue #16 逐站核验

本批次合并并核验 [PR #15](https://github.com/ruruamour/ai-relay-atlas/pull/15) 新增的 2 个每日候选域名（`byterill.com`、`maodouapi.cc`），以及社区提交的 [Issue #16](https://github.com/ruruamour/ai-relay-atlas/issues/16)（`www.cscxigua.com`）。对各站公开页面、文档与只读公开接口完成核验，并在主表、别名表与全库报价中完成去重比对。最终新增 **3 家中转站**（均因 `tiered_expr` / 占位 `model_ratio=37.5` 或自定义目录接口暂记 `n_models=0`，无新增别名）。未注册登录、未调用推理接口，也未引入任何密钥或个人联系方式。

## 核验明细

| 类型 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增中转站（[PR #15](https://github.com/ruruamour/ai-relay-atlas/pull/15)） | `byterill.com` | `byterill.com`（词流） | `api.byterill.com` | New-API（`/api/status`、`/api/pricing`） | 0 | 官网（`api.byterill.com` 同站跳转主域；`www.byterill.com` 与 `docs.byterill.com` TLS 握手异常）、`/about`、`/v1/models`（401 鉴权）与公开 `/api/status`（`v1.0.0-rc.52`，`server_address=https://byterill.com`，`api_info` 列出 `https://api.byterill.com` 与 `https://api.byterill.com/v1`，`usd_exchange_rate=7.3`，TLS 校验通过）确认主域与推荐接口主机；公开 `/api/pricing` 含 65 模型（37 项 `tiered_expr`、19 项 `model_ratio` 为占位值 `37.5`），为避免写入失真报价，本次主表记 `n_models=0` |
| 新增中转站（[PR #15](https://github.com/ruruamour/ai-relay-atlas/pull/15)） | `maodouapi.cc` | `maodouapi.cc`（毛豆API） | — | New-API（`/api/status`、`/api/pricing`） | 0 | 官网（`www.maodouapi.cc` 与 `docs.maodouapi.cc` TLS 握手异常，`api.maodouapi.cc` 404）、`/docs`、`/about`、`/v1/models`（401 鉴权）与公开 `/api/status`（`server_address=https://maodouapi.cc`，`api_info` 指向 `https://maodouapi.cc`，`price=1`、`custom_currency_symbol=¥`，页脚声明充值 1:1 到账，TLS 校验通过）确认主域与调用主机均为 `maodouapi.cc`；公开 `/api/pricing` 含 70 模型（56 项 `tiered_expr`、28 项 `model_ratio` 为占位值 `37.5`），为避免写入失真报价，本次主表记 `n_models=0` |
| 新增中转站（[Issue #16](https://github.com/ruruamour/ai-relay-atlas/issues/16)） | `www.cscxigua.com` | `www.cscxigua.com`（水果 AI 中转站） | `api.cscxigua.com` | Sub2API（`/api/v1/settings/public`）+ 自定义 `/hub-api/catalog` | 0 | 官网（`cscxigua.com` 301 重定向至 `www.cscxigua.com`，`terms.html` 适用站点为 `www.cscxigua.com`；`api.cscxigua.com/` 302 重定向至 `/entry.html`）、`/guides/claude-code.html`、`/hub-api/catalog`（列出 Claude、GPT/Codex、Gemini、DeepSeek 共 4 组 9 模型，`cny_per_usd=6.8`）与 `api.cscxigua.com`（`/api/v1/settings/public` Sub2API `0.2.23`、`/v1/models` 401 鉴权，TLS 均通过）确认主域与调用主机；因自定义目录接口且 `model-plaza` 未启用，主表暂记 `n_models=0`，与库内 `xiguapi.icu` 品牌及部署独立 |

[每日候选逐域核查记录](directory-review.jsonl)与[社区 Issue 核查记录](directory-review-issues.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,203 | 5,206 | +3 家服务（均为 `n_models=0`） |
| [别名表](../../../../relays/aliases.csv) | 4,332 | 4,332 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,300 | 29,301 | +1 个新键（`www.cscxigua.com`；3 域已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 273,973 | 273,973 | +0 条报价 |
