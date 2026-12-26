# 2026-12-26：每日候选（PR #41）与社区 Issue #42/#43 核验

本批次合并并核验 [PR #41](https://github.com/ruruamour/ai-relay-atlas/pull/41) 新增的 **1 个**每日候选域名（`aihuber.xyz`），并核验社区提交的 [Issue #43](https://github.com/ruruamour/ai-relay-atlas/issues/43)（既有主站 `www.cscxigua.com` 补采模型广场报价）与 [Issue #42](https://github.com/ruruamour/ai-relay-atlas/issues/42)（`sub2api.wishtoapp.com`）。对各站公开页面、文档与只读公开接口完成核验，并在主表、别名表、店铺表与全库报价中完成去重比对。最终新增 **2 家中转站**（`aihuber.xyz` 采入 **283 条**公开报价与汇率 `6.69152`；`sub2api.wishtoapp.com` 采入 **289 条**公开报价与汇率 `1`），并为既有主站 `www.cscxigua.com`（接口主机 `api.cscxigua.com`）补采 **278 条**公开报价，累计新增报价 **850 条**。未注册登录、未调用推理接口、未点击支付/推广链接、未绕过拦截页，也未引入任何密钥或个人联系方式。

另复核社区待审 [Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35)（`wzyp.cn/shop/SB9T68JP` AI账号乐园）与 [Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)（`wzyp.cn/shop/qyqy` 球音AI）：两处 `wzyp.cn` 页面只读访问仍返回含 `captchaType="esa"` 的前端 Vue SPA 空壳，且自回复 `hold` 说明所需结构化公开依据以来均暂无提交方新回复，本次维持 `hold` 开启状态，不做重复改动。

## 核验明细

### 一、每日候选（PR #41）

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增并采价（[PR #41](https://github.com/ruruamour/ai-relay-atlas/pull/41)） | `aihuber.xyz` | `aihuber.xyz`（智枢AI） | — | New-API（`/api/status`、`/api/pricing`） | 283 | 官网（`aihuber.xyz` 200，TLS 校验通过；`www.aihuber.xyz` 与 `api.aihuber.xyz` TLS 握手异常）、`/docs`、`/pricing`、`/v1/models`（401 `lab token denied`）与公开 `/api/status`（`20261226-002257`，`system_name=智枢AI`，`server_address=https://aihuber.xyz`，`docs_link=https://api.aifast.hk/`，`price=1`、`usd_exchange_rate=6.69152`、`currency_type=USD`、`payment_currency_symbol=$`、`enable_online_topup=true`）确认规范主域为 `aihuber.xyz`；虽复用同源文档链接但品牌名、服务地址与 `/api/pricing` 分组及价格独立，无 `37.5` 占位与 `tiered_expr`，按此采入全部 283 条报价与汇率 `6.69152` |

### 二、社区 Issue #43、#42

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 补采报价（[Issue #43](https://github.com/ruruamour/ai-relay-atlas/issues/43)） | `www.cscxigua.com` | `www.cscxigua.com`（水果 AI 中转站） | `api.cscxigua.com` | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 278（原 0） | 既有主站（原 [Issue #16](https://github.com/ruruamour/ai-relay-atlas/issues/16) 收录）主域 `www.cscxigua.com`、`/pricing`、`/hub-api/catalog`（`cny_per_usd=6.8`）与调用主机 `api.cscxigua.com`（`/v1/models` 401 `API_KEY_REQUIRED`）不变；只读核验 `api.cscxigua.com/api/v1/settings/public`（`0.2.22`，`model_plaza_enabled=true`，`model_plaza_require_auth=false`）及 `/api/v1/model-plaza`（3 组 `low-balance`/`smart-lowest`/`trial`，`rate_multiplier=1.2`），按 `scan.py` 采入 278 条公开报价（含 275 条 token 计价与 3 条按次模型；另 2 项仅 `intervals` 分档生图跳过，`B1/`/`B2/`/`c/`/`ol/` 等前缀由 `dedupe.py` 归一 `model_base`） |
| 新增并采价（[Issue #42](https://github.com/ruruamour/ai-relay-atlas/issues/42)） | `sub2api.wishtoapp.com` | `sub2api.wishtoapp.com`（码愿 WishToApp） | — | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 289 | 官网（`sub2api.wishtoapp.com` 200，TLS 校验通过；`wishtoapp.com` 跳转 `/shop/` 店铺页并标注 `data-relay-host=sub2api.wishtoapp.com`；`api.wishtoapp.com` 为单模型端点而非本网关）、`/docs`、`/model-plaza`、`/v1/models`（401 `API_KEY_REQUIRED`）与公开 `/api/v1/settings/public`（`0.2.32-rn67`，`site_name=码愿 WishToApp`，`api_base_url=https://sub2api.wishtoapp.com`，`registration_enabled=true`，`model_plaza_require_auth=false`）确认规范主域与调用主机为 `sub2api.wishtoapp.com`；`/api/public/transit/v1/snapshot` 确认 `1 CNY = 1 USD balance`，`/api/v1/model-plaza` 含 33 个分组，按 `scan.py` 采入 289 个有效标价模型（238 个 token 计价 + 51 个按次/生图计价；3 条仅 `intervals` 分档视频跳过）与汇率 `1`（严格剔除联系方式） |

[每日候选逐域核查记录](directory-review.jsonl)与[社区 Issue 核查记录](directory-review-issues.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,248 | 5,250 | +2（新增 `aihuber.xyz`、`sub2api.wishtoapp.com`；另刷新既有主站 `www.cscxigua.com`） |
| [别名表](../../../../relays/aliases.csv) | 4,344 | 4,344 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,353 | 29,354 | +1 个新键（`sub2api.wishtoapp.com`；另为 `aihuber.xyz` 与 `www.cscxigua.com` 补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 275,861 | 276,711 | +850（新增 `aihuber.xyz` +283 条、`sub2api.wishtoapp.com` +289 条，既有主站 `www.cscxigua.com` +278 条） |
