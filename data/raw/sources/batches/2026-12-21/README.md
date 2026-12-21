# 2026-12-21：每日候选（PR #32）逐站核验

本批次合并并核验 [PR #32](https://github.com/ruruamour/ai-relay-atlas/pull/32) 新增的 **2 个**每日候选域名：`codecc.cc` 与 `imixai.xyz`。对站方公开页面、文档与只读公开接口完成核验，并在主表、别名表与全库报价中完成去重比对。最终新增 **2 家中转站**（`codecc.cc` 采入 **63 条**公开报价，`imixai.xyz` 采入 **97 条**公开报价），累计新增报价 **160 条**。未注册登录、未调用推理接口、未点击支付/推广链接、未绕过拦截页，也未引入任何密钥或个人联系方式。

另复核社区待审 [Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)（`wzyp.cn/shop/qyqy` 球音AI）：自 `2026-12-20` 记为 `hold` 并留言说明所需公开依据后暂无提交方补充，本次维持 `hold` 开启状态，不做重复改动。

## 核验明细

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增并采价 | `codecc.cc` | `codecc.cc`（codeCC） | — | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 63 | 官网（`www.codecc.cc` 跳转至 `https://codecc.cc/`，`api.codecc.cc` TLS 握手异常，TLS 校验通过）、`/docs/handbook.html`、`/docs/home/index.html`（明确展示 `API 地址：https://codecc.cc` 与 `/v1/models` 调用示例，支持 GPT/Claude/Gemini/Grok/DeepSeek）、`/pricing`、`/v1/models`（401 `API_KEY_REQUIRED`）与公开 `/api/v1/settings/public`（`0.2.30`，`site_name=codeCC`，`api_base_url=https://codecc.cc`）及 `/api/v1/model-plaza`（13 组 72 个去重模型，其中 63 个有价模型，另 9 项无单价跳过）确认规范主域为 `codecc.cc`；与库内既有站点无重名或部署重叠，采入 63 条报价 |
| 新增并采价 | `imixai.xyz` | `imixai.xyz`（MixAI） | — | New-API/One-API（`/api/status`、`/api/pricing`） | 97 | 官网（`www.imixai.xyz` 返回 525，`api.imixai.xyz` TLS 握手异常，`imixai.xyz` TLS 校验通过）、`/docs`、`/pricing`、`/v1/models`（401 `Invalid token`）与公开 `/api/status`（`pi-threads-20261220`，`system_name=MixAI`，`server_address=https://imixai.xyz`，`price=1`）及 `/api/pricing`（`cny_per_credit=1`，18 个可用分组共 97 个模型）确认规范主域为 `imixai.xyz`；库内既有失效站 `zahirl.xyz`（`urlscan` 来源，502/SSL 异常，29 模型）虽同名 MixAI，但无跳转、域名品牌或公告归并依据且分组与报价结构不同，不作强制合并，独立采入 97 条报价 |

[逐域核查记录](directory-review.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,240 | 5,242 | +2（新增 `codecc.cc`、`imixai.xyz`） |
| [别名表](../../../../relays/aliases.csv) | 4,341 | 4,341 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,344 | 29,344 | +0 个新键（2 域已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 275,332 | 275,492 | +160（`codecc.cc` +63 条，`imixai.xyz` +97 条） |
