# 2026-12-24：每日候选（PR #39）逐站核验

本批次合并并核验 [PR #39](https://github.com/ruruamour/ai-relay-atlas/pull/39) 新增的 **3 个**每日候选域名（`88api.net`、`api.fengying.xin`、`kejicode.com`）。对各站公开页面、文档与只读公开接口完成核验，并在主表、别名表与全库报价中完成去重比对。最终归并 **1 个既有主站别名**（`88api.net → 88api.ai`，写入[审核过的映射](../../../../relays/reviewed-aliases.csv)并刷新主域探活，保留既有 109 条报价）、新增 **2 家中转站**（`api.fengying.xin` 采入 **60 条**公开报价与汇率 `6.7087`，同时将其加速入口 `api.fy-meow.com` 记为别名；`kejicode.com` 采入 **123 条**公开报价与汇率 `1`），累计新增别名 **2 个**、新增报价 **183 条**。未注册登录、未调用推理接口、未点击支付/推广链接、未绕过拦截页，也未引入任何密钥或个人联系方式。

另复核社区待审 [Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35)（`wzyp.cn/shop/SB9T68JP` AI账号乐园）与 [Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)（`wzyp.cn/shop/qyqy` 球音AI）：两者自回复 `hold` 说明所需结构化公开依据以来均暂无提交方新回复，本次维持 `hold` 开启状态，不做重复改动。

## 核验明细

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 别名归并（[PR #39](https://github.com/ruruamour/ai-relay-atlas/pull/39)） | `88api.net` | `88api.ai`（88API-Token聚合平台） | — | New-API（`/api/status`、`/api/pricing`） | 0（沿用主站既有 109 条） | `88api.net`（`www.88api.net`、`api.88api.net` 首页跳转至 `88api.net`）与既有已收录主域 `88api.ai` 的官网（113,744 字节完全一致，TLS 校验通过）、`/zh/docs/`（121,596 字节一致）、公开 `/api/status`（`v1.0.0-rc.46-88api.2`，`system_name=88API-Token聚合平台`，`server_address=https://88api.ai`，`start_time=1798085847`，`price=1`、`quota_display_type=CNY`，同 `api_info` 线路 `api.88api.net`/`us.88api.net`/`api.88api.ai`、`docs_link` 与 `logo`）及 `/api/pricing`（114 模型，sha256 `53d1d8cff89fc661`）字节级完全一致，两域及 `api.`/`us.` 线路 `/v1/models` 均返回 401 `无效的令牌`。归入 `88api.ai` 别名写入 `reviewed-aliases.csv` 不重复建站；因当前实时 `/api/pricing` 全部 114 项均采用 `billing_mode=tiered_expr` 且 `model_ratio` 填占位值 `37.5`，本次仅刷新主域探活并保留既有 109 条报价行 |
| 新增并采价（[PR #39](https://github.com/ruruamour/ai-relay-atlas/pull/39)） | `api.fengying.xin` | `api.fengying.xin`（枫莹 API） | — | New-API（`/api/status`、`/api/pricing`） | 60 | 官网（`fengying.xin` 跳转至个人主页 `www.fengying.xin`，不含 API 服务）、`/api/about` 接入指南（明确基础地址 `https://api.fengying.xin/v1`，覆盖 OpenAI Responses、Anthropic Messages 与 Gemini 原生协议及多厂商模型，最低充值 1 美元，按 1 美元兑 `6.7087` 元折算）、`/v1/models`（401 `Invalid token`）与公开 `/api/status`（`v1.0.0-rc.53+fy.dd3515640`，`system_name=fy-llmapi`，`server_address=https://api.fengying.xin`，`price=6.7087`、`usd_exchange_rate=6.7087`、`quota_display_type=USD`、`register_enabled=true`，TLS 校验通过；虽启 `self_use_mode_enabled=true` 但公开开放注册与自助充值）确认规范主域为 `api.fengying.xin`；其 `api_info` 列示的 Cloudflare 加速入口 `api.fy-meow.com` 返回一致的 `/api/status`、`/api/pricing` 与 401 `/v1/models`，同步写入 `reviewed-aliases.csv`。公开 `/api/pricing` 含 16 组 60 个模型，无 `37.5` 占位，59/60 项 `model_ratio` 与 `billing_expr` 标准/谷时档及 `/api/about` 价表一致（仅 `qwen3.8-flash` 基价略有偏差，DeepSeek 5 款含峰谷倍率及部分模型含 `272k` 长文档），按此采入全部 60 条报价与汇率 `6.7087`（严格剔除公告内个人联系方式） |
| 新增并采价（[PR #39](https://github.com/ruruamour/ai-relay-atlas/pull/39)） | `kejicode.com` | `kejicode.com`（KejiCode） | `api.kejicode.com` | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 123 | 官网（`kejicode.com`、`www.kejicode.com` 与 `api.kejicode.com` 均返回同站 200，TLS 校验通过）、`/docs`（跳转 `/guide/quickstart`）、`/pricing`、`/v1/models`（两域均返回 401 `API_KEY_REQUIRED`）与公开 `/api/v1/settings/public`（`3.2.5`，`site_name=KejiCode`，`api_base_url=https://api.kejicode.com`，`doc_url=https://kejicode.com/docs`，`registration_enabled=true`，`model_plaza_require_auth=false`）确认规范主域为 `kejicode.com`、推荐调用主机为 `api.kejicode.com`。公开 `/api/v1/model-plaza` 含 20 组 123 个有效标价模型（另 23 项无单价条目跳过），覆盖 GPT/Claude/Gemini/DeepSeek/GLM/Kimi 等多厂商；站方在 `model-plaza` `description` 中明确计费按 `1 人民币 / 1 美元` 折算并给出人民币示例（尽管默认 `usd_to_cny_rate` 字段为 `7`），据此按 `topup_cny_per_usd=1` 采入全部 123 条公开报价；与库内既有站点无重名或部署重叠 |

[每日候选逐域核查记录](directory-review.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,246 | 5,248 | +2（新增 `api.fengying.xin`、`kejicode.com`；另刷新既有主站 `88api.ai` 探活） |
| [别名表](../../../../relays/aliases.csv) | 4,342 | 4,344 | +2（`88api.net → 88api.ai`、`api.fy-meow.com → api.fengying.xin`） |
| [候选索引](../../candidate-index.jsonl) | 29,352 | 29,352 | +0 个新键（3 域已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 275,678 | 275,861 | +183（新增 `api.fengying.xin` +60 条、`kejicode.com` +123 条） |
