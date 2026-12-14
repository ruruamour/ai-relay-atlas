# 2026-12-14：每日候选（PR #22）逐站核验

本批次合并并核验 [PR #22](https://github.com/ruruamour/ai-relay-atlas/pull/22) 新增的 **8 个**每日候选域名（队列新增 9 条记录，其中 `menghuan.si` 出自双目录源）：`brocod.ing`、`impact-relay.com`、`interflow.lumemodo.com`、`menghuan.si`、`t7api.com`、`token.3dpclub.com`、`totoapi.cc` 与 `www.gptapis.xyz`。对各站公开页面、文档与只读公开接口完成核验，并在主表、别名表与全库报价中完成去重比对。最终新增 **8 家中转站**（其中 **6 家**采得公开报价快照，共合入 **366 条**报价；`interflow.lumemodo.com` 与 `token.3dpclub.com` 因无标准报价接口或采用自定义目录接口暂记 `n_models=0`）。未注册登录、未调用推理接口，也未引入任何密钥或个人联系方式。

## 核验明细

| 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---:|---|
| `brocod.ing` | `brocod.ing`（Brocoding） | — | New-API（`/api/status`、`/api/pricing`） | 26 | 官网（`canonical=https://brocod.ing/`，`www.brocod.ing` 亦可访问，`api.`/`docs.` TLS 握手异常）、`/docs`、`/models`、`/v1/models`（401）与公开 `/api/status`（`1.0.0-rc.11+3bbd3ca298dc`，`server_address=https://brocod.ing`，`usd_exchange_rate=7.3`，TLS 通过）确认主域；公开 `/api/pricing`（26 模型，无 `tiered_expr` 与 `37.5` 占位）与 `/api/provider/pricing`（25 模型 CNY 报价按 `7.3` 换算一致）相互印证，采入全部 26 条报价 |
| `impact-relay.com` | `impact-relay.com`（Impact Relay） | `api.impact-relay.com` | New-API（`/api/status`、`/api/pricing`） | 49 | 官网（`canonical=https://impact-relay.com/`，`api.impact-relay.com` 首页跳转主域）、`/docs`（声明 SDK Base URL 为 `https://api.impact-relay.com/v1` 与 `https://api.impact-relay.com`）、`api.impact-relay.com/v1/models`（200）与公开 `/api/status`（兼容字段 `version=impact-relay`、`server_address=https://api.impact-relay.com`、`usd_exchange_rate=6.6997`，TLS 通过）确认主域与调用主机；公开 `/api/pricing`（49 模型，无 `tiered_expr` 与 `37.5` 占位）采入全部 49 条报价 |
| `interflow.lumemodo.com` | `interflow.lumemodo.com`（Interflow API） | `interflowapi.lumemodo.com` | Claude Relay Service（`/guide`、`/v1/models`） | 0 | 官网与公开 `/guide`（配置示例指定 `ANTHROPIC_BASE_URL=https://interflowapi.lumemodo.com/api`）指向服务主机 `interflowapi.lumemodo.com`（首页跳转 `/admin-next/api-stats` 控制台，`/api/v1/models` 返回 401，`/v1/models` 返回 200 含 9 个 Claude 模型，TLS 通过）确认主域与调用主机；公开页面未暴露标准报价 JSON 接口，主表记 `n_models=0` |
| `menghuan.si` | `menghuan.si`（梦幻AI） | — | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 197 | 官网（`canonical=https://menghuan.si/`）、`/docs`、`/v1/models`（401）与公开 `/api/v1/settings/public`（`2.4.55`，`api_base_url=https://menghuan.si`，TLS 通过）及 `/api/v1/model-plaza`（197 模型，标注充值 `1:1`）确认主域；与库内 `mhapi.net`（梦幻API，62 模型，Jaccard 0.311）及 `new.mhapi.net` 品牌与部署独立，采入全部 197 条报价 |
| `t7api.com` | `t7api.com`（T7 API） | `api.t7api.com` | New-API（`/api/status`、`/api/pricing`） | 12 | 官网（`www.t7api.com` 跳转主域）、`/guide/`、`/pricing`（明确 ¥1 = $1 额度、按官方价×1.4 计费）、`/v1/models`（401）与公开 `/api/status`（`v1.0.0-rc.51`，`server_address=https://t7api.com`，`api_info` 推荐 `https://api.t7api.com` 与 `https://api.t7api.com/v1`，`api.t7api.com/v1/models` 401，TLS 通过）确认主域与调用主机；公开 `/api/pricing`（12 模型，其中 4 项 `tiered_expr` 首档与 `model_ratio`/`completion_ratio` 及官网人民币价格页一致，无 `37.5` 占位）采入全部 12 条报价 |
| `token.3dpclub.com` | `token.3dpclub.com`（3DP TokenHub） | `cn.token.3dpclub.com` | 自定义接口（`/v1/models`、`/api/pricing`） | 0 | 官网（`canonical=https://token.3dpclub.com/`）、`/docs`（前端脚本明确主线路 `https://cn.token.3dpclub.com/v1` 与备用线路 `https://ovh.token.3dpclub.com/v1`，均在 `/v1/models` 返回 200）、`/pricing`、`/v1/models`（200，53 模型）与公开自定义 `/api/pricing`（53 模型，美元余额结算，TLS 通过）确认主域与主调用主机；非标准 New-API/Sub2API 报价接口，主表记 `n_models=0` |
| `totoapi.cc` | `totoapi.cc`（ToToAPI） | — | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 13 | 官网（`www.totoapi.cc` 亦可访问）、`/docs`、`/pricing`、`/v1/models`（401）与公开 `/api/v1/settings/public`（`0.2.29`，`api_base_url=https://totoapi.cc`，TLS 通过）及 `/api/v1/model-plaza`（13 模型）确认主域；与库内 `totokens.cc`（To-Tokens，模型广场未启用）品牌及部署独立，采入全部 13 条报价 |
| `www.gptapis.xyz` | `www.gptapis.xyz`（天才程序员） | — | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 69 | 官网（裸域 `gptapis.xyz` 跳转至 `https://www.gptapis.xyz/`，`api.gptapis.xyz` 同站部署且 `/v1/models` 返回 401）、`/docs`、`/pricing`、`/v1/models`（401）与公开 `/api/v1/settings/public`（`2.28.5`，`api_base_url=https://www.gptapis.xyz`，TLS 通过）及 `/api/v1/model-plaza`（69 模型，`usd_to_cny_rate=1`）与 `/api/provider/pricing`（CNY 计价一致）确认规范主域；与库内 `codexcli.club`、`www.aiapipay.com` 独立，采入全部 69 条报价 |

[逐域核查记录](directory-review.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,208 | 5,216 | +8（新增 8 家服务，其中 6 家含公开报价） |
| [别名表](../../../../relays/aliases.csv) | 4,333 | 4,333 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,312 | 29,312 | +0 个新键（8 域已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 273,865 | 274,231 | +366（`brocod.ing` +26、`impact-relay.com` +49、`menghuan.si` +197、`t7api.com` +12、`totoapi.cc` +13、`www.gptapis.xyz` +69） |
