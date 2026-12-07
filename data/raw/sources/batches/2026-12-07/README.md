# 2026-12-07：社区收录 Issue #8（Giky API）核验

本批次处理社区提交的 [Issue #8](https://github.com/ruruamour/ai-relay-atlas/issues/8)（当日无打开 PR），对 `gikyapi.com`（Giky API）完成只读公开页面、OpenAPI 规范、`/api/catalog` 目录及标准中转接口核验，并在主表与别名表中完成去重比对。未注册登录、未调用 `/v1/tasks` 等推理/计费接口，也未引入任何密钥或联系方式。

## 核验明细

| 类型 | 域名 | 主表主域 | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---:|---:|---|
| 新增中转站（Issue #8） | `gikyapi.com` | `gikyapi.com`（Giky API） | 自定义 REST / MCP（`/api/catalog`） | 0 | 官网、`/docs/`、`/pricing/` 与 `/openapi.json` 说明聚合 OpenAI、Google、Alibaba、ByteDance、Kuaishou、MiniMax、xAI 等 7 家厂商 20 个图像/视频生成模型；公开只读 `GET /api/catalog`（USD 计价，按张/按秒计费，含 19 个已列价模型，如 `wan-3-0` rev.4 480p/720p/1080p 为 `$0.071429`/`$0.142858`/`$0.285715` 每秒，`seedance-2-5` rev.3 为 `$0.2439`/`$0.4878`/`$1.2195` 每秒）；无标准 `/api/status`、`/api/pricing`、`/api/v1/settings/public`、`/api/v1/model-plaza`、`/api/provider/pricing`（均 404），且当前报价表暂不表示按秒计费，主表暂记 `n_models=0`；无明确 CNY 充值换算率故 `topup_cny_per_usd` 留空 |

[逐域核查记录](directory-review.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,194 | 5,195 | +1 家服务（`n_models=0`） |
| [别名表](../../../../relays/aliases.csv) | 4,331 | 4,331 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,288 | 29,289 | +1 个新键（`gikyapi.com`） |
| [报价表](../../../../relays/relay-models.csv) | 273,830 | 273,830 | +0 条报价 |
