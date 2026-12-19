# 2026-12-19：每日候选（PR #29）逐站核验

本批次合并并核验 [PR #29](https://github.com/ruruamour/ai-relay-atlas/pull/29) 新增的 **3 个**每日候选域名：`lanoapi.xyz`、`www.bullmodel.com` 与 `xmarch.xyz`。对站方公开页面、文档与只读公开接口完成核验，并在主表、别名表与全库报价中完成去重比对。最终新增 **3 家中转站**（其中 `lanoapi.xyz` 采入 **73 条**公开报价，`xmarch.xyz` 采入 **156 条**公开报价，`www.bullmodel.com` 因 `/api/pricing` 返回 403 不可公开拉取而记 `n_models=0`），累计新增报价 **229 条**。未注册登录、未调用推理接口，也未引入任何密钥或个人联系方式。

## 核验明细

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增并采价 | `lanoapi.xyz` | `lanoapi.xyz`（Lano API） | `api.lanoapi.xyz` | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 73 | 官网（`www.lanoapi.xyz` 与 `api.lanoapi.xyz` 亦同站返回 200，TLS 校验通过）、`/docs`、`/pricing`、`api.lanoapi.xyz/v1/models`（401 `API_KEY_REQUIRED`）与公开 `/api/v1/settings/public`（`0.2.30`，`site_name=Lano API`，`api_base_url=https://api.lanoapi.xyz`）及 `/api/v1/model-plaza`（28 组覆盖 OpenAI/Anthropic/Gemini/DeepSeek/Grok/MiniMax，73 个有价模型，另 25 项无单价跳过）确认规范主域与调用主机；与库内既有站点无重名或部署重叠，采入 73 条报价 |
| 新增（`n_models=0`） | `www.bullmodel.com` | `www.bullmodel.com`（BullModel） | `api.bullmodel.com` | New-API/One-API（`/api/status`） | 0 | 官网（`canonical=https://www.bullmodel.com/`，`bullmodel.com` 与 `api.bullmodel.com` 首页均跳转主域，TLS 校验通过）、`/docs/`（明确以 OpenAI/Anthropic 兼容协议提供多厂商聚合服务，官方接入域名 `https://api.bullmodel.com`）、`/models/`、`api.bullmodel.com/v1/models`（401 `Invalid token`）与公开 `/api/status`（`v1.0.0-rc.52-hardened`，`server_address=https://www.bullmodel.com`，`quota_display_type=USD`，`$1` 美元起充按实时汇率折算，主表不填固定人民币汇率）确认主域与调用主机；`/api/pricing` 返回 403（`/models/` 使用自定义静态清单），记 `n_models=0` |
| 新增并采价 | `xmarch.xyz` | `xmarch.xyz` | — | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 156 | 官网（`www.xmarch.xyz` 与 `api.xmarch.xyz` TLS 握手异常）、`/docs`、`/pricing`、`/v1/models`（401 `API_KEY_REQUIRED`）与公开 `/api/v1/settings/public`（`0.2.30-OL.1.1`，`site_name=xmarch.xyz`，`api_base_url=https://xmarch.xyz`，TLS 校验通过）及 `/api/v1/model-plaza`（20 组覆盖 OpenAI/Anthropic/Gemini/DeepSeek/Grok/Kimi/智谱，156 个有价模型，另 23 项无单价跳过）确认规范主域为 `xmarch.xyz`；与库内既有站点无重名或部署重叠，采入 156 条报价 |

[逐域核查记录](directory-review.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,231 | 5,234 | +3（新增 `lanoapi.xyz`、`www.bullmodel.com`、`xmarch.xyz`） |
| [别名表](../../../../relays/aliases.csv) | 4,335 | 4,335 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,334 | 29,334 | +0 个新键（3 域已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 274,891 | 275,120 | +229（`lanoapi.xyz` +73 条，`xmarch.xyz` +156 条） |
