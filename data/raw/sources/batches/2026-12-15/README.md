# 2026-12-15：每日候选（PR #23）逐站核验

本批次合并并核验 [PR #23](https://github.com/ruruamour/ai-relay-atlas/pull/23) 新增的 **1 个**每日候选域名：`api.star-mc.top`。对站方公开页面、文档与只读公开接口完成核验，并在主表、别名表与全库报价中完成去重比对。最终新增 **1 家中转站**（因公开 `/api/pricing` 在 Sub2API/TokenRouter 架构下采用 `input_price`/`output_price` 且 `model_ratio=0`，暂不适配当前扫描器，主表记 `n_models=0`）。未注册登录、未调用推理接口，也未引入任何密钥或个人联系方式。

## 核验明细

| 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---:|---|
| `api.star-mc.top` | `api.star-mc.top`（Helstare） | — | Sub2API / TokenRouter（`/api/v1/settings/public`、`/api/pricing`） | 0 | 官网（`star-mc.top` 与 `www.star-mc.top` TLS 握手异常）、`/llms.txt`、`/docs`、`/seo/claude-code-guide.html`、`/v1/models`（401 `API_KEY_REQUIRED`）与公开 `/api/v1/settings/public`（`0.7.6`，`api_base_url=https://api.star-mc.top`，`balance_unit_name=USD`，`custom_endpoints` 列出加速入口 `https://cdn.helstera.com` 与 `https://patezm.fast1.fly`，TLS 通过）确认主域与主调用主机均为 `api.star-mc.top`；`/api/v1/model-plaza` 与 `/api/status` 返回 404，公开 `/api/pricing` 含 284 模型（`quota_type=0` 的 237 项 `model_ratio=0` 并以 `input_price`/`output_price` 标示单 token 美元价），暂不适配当前 `tools/scan.py` 口径，主表记 `n_models=0` |

[逐域核查记录](directory-review.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,216 | 5,217 | +1（新增 1 家服务，`n_models=0`） |
| [别名表](../../../../relays/aliases.csv) | 4,333 | 4,333 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,313 | 29,313 | +0 个新键（`api.star-mc.top` 已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 274,231 | 274,231 | +0 |
