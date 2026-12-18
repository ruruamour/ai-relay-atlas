# 2026-12-18：每日候选（PR #27）逐站核验

本批次合并并核验 [PR #27](https://github.com/ruruamour/ai-relay-atlas/pull/27) 新增的 **2 个**每日候选域名：`8xh.pro` 与 `tokcoding.cc`。对站方公开页面、文档与只读公开接口完成核验，并在主表、别名表与全库报价中完成去重比对。最终归并 **1 个既有主站别名**（`8xh.pro → ai.wfpromax.xyz`，写入[审核过的映射](../../../../relays/reviewed-aliases.csv) 并刷新主站 73 条报价）、新增 **1 家中转站**（`tokcoding.cc`，TokCoding，采入 63 条公开报价），累计新增报价 **136 条**。未注册登录、未调用推理接口，也未引入任何密钥或个人联系方式。

## 核验明细

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 别名归并并刷新报价 | `8xh.pro` | `ai.wfpromax.xyz`（星火AI 智能网关） | `8xh.pro` | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 73（主站原 0） | `8xh.pro` 与既有已收录主域 `ai.wfpromax.xyz` 的首页 `canonical`（`https://8xh.pro/`）、`/api/v1/settings/public`（`0.2.29`，`site_name=星火AI 智能网关`，`api_base_url=https://8xh.pro`，同 `site_logo`）及 `/api/v1/model-plaza`（15 组 73 个模型，`usd_to_cny_rate=1`、`cny_recharge_one_to_one=true`）完全一致；`www.8xh.pro` 与 `api.8xh.pro` TLS 握手异常，两域 `/v1/models` 均返回 401 `API_KEY_REQUIRED`。归入 `ai.wfpromax.xyz` 别名不重复建站，为主站补全调用主机 `8xh.pro`、汇率 `1` 与 73 条报价 |
| 新增并采价 | `tokcoding.cc` | `tokcoding.cc`（TokCoding） | — | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 63 | 官网（`www.tokcoding.cc` 与 `api.tokcoding.cc` TLS 握手异常）、`https://pages.tokcoding.cc/docs/`（说明以单个 API Key 接入 OpenAI 与 Anthropic 兼容接口，API 地址 `https://tokcoding.cc`）、`/pricing`、`/v1/models`（401 `API_KEY_REQUIRED`）与公开 `/api/v1/settings/public`（`0.2.29`，`api_base_url=https://tokcoding.cc`，TLS 校验通过）及 `/api/v1/model-plaza`（10 组 63 个模型）确认规范主域为 `tokcoding.cc`；与库内既有站点无重名或部署重叠，采入 63 条报价 |

[逐域核查记录](directory-review.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,230 | 5,231 | +1（新增 1 家服务，另归并 1 别名并刷新既有主站 `ai.wfpromax.xyz`） |
| [别名表](../../../../relays/aliases.csv) | 4,334 | 4,335 | +1（`8xh.pro → ai.wfpromax.xyz`） |
| [候选索引](../../candidate-index.jsonl) | 29,331 | 29,331 | +0 个新键（`8xh.pro` 与 `tokcoding.cc` 已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 274,755 | 274,891 | +136（既有主站 `ai.wfpromax.xyz` +73 条，新增 `tokcoding.cc` +63 条） |
