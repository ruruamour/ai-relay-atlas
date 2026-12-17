# 2026-12-17：每日候选（PR #26）逐站核验

本批次合并并核验 [PR #26](https://github.com/ruruamour/ai-relay-atlas/pull/26) 新增的 **1 个**每日候选域名：`www.apaiai.com`。对站方公开页面、文档与只读公开接口完成核验，并在主表、别名表与全库报价中完成去重比对。最终新增 **1 家中转站**（`www.apaiai.com`，艾派API），采入 **63 条**公开报价。未注册登录、未调用推理接口，也未引入任何密钥或个人联系方式。

## 核验明细

| 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---:|---|
| `www.apaiai.com` | `www.apaiai.com`（艾派API） | — | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 63 | 官网（`apaiai.com` 亦同站部署，`api.apaiai.com` TLS 握手异常）、`/docs`、`/pricing`、`/v1/models`（401 `API_KEY_REQUIRED`）与公开 `/api/v1/settings/public`（`0.2.26-bb82be63546-userstats-modules`，`api_base_url` 留空，TLS 校验通过）及 `/api/v1/model-plaza`（28 分组 63 个模型）确认规范主域为 `www.apaiai.com`；与库内既有站点无重名或部署重叠，采入 63 条报价 |

[逐域核查记录](directory-review.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,229 | 5,230 | +1（新增 1 家服务，含公开报价） |
| [别名表](../../../../relays/aliases.csv) | 4,334 | 4,334 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,329 | 29,329 | +0 个新键（`www.apaiai.com` 已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 274,692 | 274,755 | +63 |
