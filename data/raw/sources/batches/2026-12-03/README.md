# 2026-12-03：每日候选（PR #5）与北洛API 报价补录（Issue #6）

本批次核验了 [PR #5](https://github.com/ruruamour/ai-relay-atlas/pull/5) 合入的 2 个每日候选域名，并按 [Issue #6](https://github.com/ruruamour/ai-relay-atlas/issues/6) 为主表既有站点 `beiluoxi.top`（北洛API）通过其公开只读 `/api/provider/pricing` 接口补齐报价，未改变既有别名合并关系。

## 核验明细

| 类型 | 域名 | 主表主域 | 系统 | 报价行数 | 站方依据 |
|---|---|---|---|---:|---|
| 新增中转站（PR #5） | `router.aionclaw.ai` | `router.aionclaw.ai`（AionRouter） | New-API | 153 | 官网介绍统一 AI API 网关，公开 `/api/status` 与 `/api/pricing` 覆 12 个家族，公开充值价 `7.3 元/美元` |
| 新增中转站（PR #5） | `sub.yunhuai.sbs` | `sub.yunhuai.sbs` | Sub2API | 49 | 公开 `/api/v1/settings/public`（`0.2.244`）与 `/api/v1/model-plaza` 覆 Claude、OpenAI、Kimi、GLM、DeepSeek、Gemini |
| 已有站补报价（Issue #6） | `beiluoxi.xyz`（别名） | `beiluoxi.top`（北洛API，`api_host=beiluoxi.xyz`） | Sub2API | 104 | 保持既有别名映射不变；公开 `/api/provider/pricing`（`schema 1.1`，CNY 计价）含 104 个模型（含 17 条按次生图价及缓存读价），按 `topup_cny_per_usd=1` 保留实付人民币原值 |

[逐域核查记录](directory-review.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,183 | 5,185 | +2 家服务（另有 1 家既有主站补齐报价） |
| [别名表](../../../../relays/aliases.csv) | 4,331 | 4,331 | +0（保持 `beiluoxi.xyz → beiluoxi.top` 既有映射） |
| [候选索引](../../candidate-index.jsonl) | 29,277 | 29,277 | +0 个新键（3 域已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 272,624 | 272,930 | +306 条报价 |
