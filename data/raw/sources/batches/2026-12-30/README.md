# 2026-12-30：社区 Issue #58/#54/#55/#59 与待审 #31/#35/#48/#52 核验

本批次无待处理开放 PR；核验社区新提交的 [Issue #58](https://github.com/ruruamour/ai-relay-atlas/issues/58)（`tokenlynk.online` 飞梁API）、[Issue #54](https://github.com/ruruamour/ai-relay-atlas/issues/54)（`picode.ai` PiCode AI 复核）、[Issue #55](https://github.com/ruruamour/ai-relay-atlas/issues/55)（`www.16688.com.cn/shop/S833876` 数卡星球）与 [Issue #59](https://github.com/ruruamour/ai-relay-atlas/issues/59)（`wzyp.cn/shop/aoqrl3yd` & `www.16688.com.cn/shop/S903282` AI低价源头），并确认此前处于 `hold` 状态的 [Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)、[Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35)、[Issue #48](https://github.com/ruruamour/ai-relay-atlas/issues/48) 与 [Issue #52](https://github.com/ruruamour/ai-relay-atlas/issues/52) 自上次维护者回复后均无新补充评论。最终新增 **1 家中转站**（`tokenlynk.online` 采入 **60 条**公开报价，写入 **2 条**同站别名 `www.tokenlynk.online`、`api.tokenlynk.online` 至[审核过的映射](../../../../relays/reviewed-aliases.csv)），复核并刷新既有站点 `picode.ai` 探活与说明（维持 `n_models=0`），对发卡店铺 Issue #55、#59 记为 `hold`（保留开启），对其余 4 项 `hold` Issue 维持原判。未注册登录、未调用推理接口、未点击支付/推广链接、未绕过验证码/拦截页，也未引入任何密钥或个人联系方式。

## 核验明细

### 一、社区 Issue #58、#54（中转站收录与复核）

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增并采价（[Issue #58](https://github.com/ruruamour/ai-relay-atlas/issues/58)） | `tokenlynk.online` | `tokenlynk.online`（飞梁API） | — | Sub2API `0.2.25`（`/api/v1/settings/public`、`/api/v1/model-plaza`、自定义 `/api/pricing`） | 60 | 官网（`tokenlynk.online`、`www.tokenlynk.online`、`api.tokenlynk.online` 均返回 200 且 canonical 指向 `https://tokenlynk.online/home`，TLS 校验通过）、`/v1/models`（401 `API_KEY_REQUIRED`）、公开 Sub2API `/api/v1/settings/public`（`v0.2.25`，`site_name=飞梁API`，`api_base_url=https://tokenlynk.online`，`registration_enabled=true`，`model_plaza_enabled=true`）与 `/api/v1/model-plaza`（20 个分组、60 个唯一模型）确认规范主域为 `tokenlynk.online`，并将 `www.tokenlynk.online`、`api.tokenlynk.online` 写入 `reviewed-aliases.csv`。已通过 `scan.py` 与 `merge.py` 采入 60 条公开报价（含 43 条按量、17 条按次；另站方自定义 `/api/pricing` `schema_version=1.1` 列出 143 条同源分组报价），因未公开人民币充值汇率 `topup_cny_per_usd` 留空；站方 `/legal/supported-regions` 与 `/legal/service-specific-terms` 明确不面向中国大陆境内用户提供服务（主站部署于日本东京），已严格剔除条款中的联系邮箱并在主表 `notes` 保留地区限制；与库内既有站点无重复 |
| 已在库内复核（[Issue #54](https://github.com/ruruamour/ai-relay-atlas/issues/54)） | `picode.ai` | `picode.ai`（PiCode AI） | `api.picode.ai` | 自建官网 + `/v1/models`（无标准公开报价 JSON） | 0 | `picode.ai` 已于 `2026-12-16` 批次核验入库（`pingcode.ai` 已归并为其别名），本次不重复建站。`2026-12-30` 复测官网、`/pricing`、`/docs`、`/llms.txt` 均返回 200（TLS 校验通过），`api.picode.ai/v1/models` 返回 401（`用户验证未通过`），标准公开接口 `/api/status`、`/api/pricing` 等在 `picode.ai` 返回 405、在 `api.picode.ai` 返回 502。`/pricing` 页面 Nuxt SSR 数据（`__NUXT_DATA__` `public-model-pricing`）列出 4 个渠道 29 项模型，但全部为 `tiered_expr` 且 `model_ratio` 均为占位值 `37.5`，且未公开标准充值汇率接口；Issue 所提「支付宝」「上海团队」未在公开页面见到说明。主表维持 `n_models=0` 并刷新探活与核验备注 |

### 二、社区 Issue #55、#59 与既有 #31/#35/#48/#52（发卡店铺线索核验与复核）

| 结论 | 域名 / 店铺 | 状态 | 复核摘要 |
|---|---|---|---|
| 暂缓 `hold`（[Issue #55](https://github.com/ruruamour/ai-relay-atlas/issues/55)） | `www.16688.com.cn/shop/S833876`（数卡星球） | 200（SPA 空壳） | `www.16688.com.cn` 已在 `platforms.csv` 登记为 `16688` 宿主；库内 `shops.csv`、`products.csv` 及 5 个受支持原始聚合来源均无 `S833876`、`G36650209` 或「数卡星球」记录。`2026-12-30` 只读访问 `https://www.16688.com.cn/shop/S833876` 与 `https://www.16688.com.cn/goods/G36650209` 均返回 1,914 字节前端 SPA 加载空壳，静态响应不含店铺或商品明细。按[贡献指南](../../../../../CONTRIBUTING.md#提交发卡店铺)与[店铺归一输入](../../../../README.md#shop-inputs)，`shops.csv`/`products.csv` 仅由 `tools/normalize_shops.py` 从受支持聚合原始来源重建，不支持手工写入单店商品，暂记为 `hold`（保留开启）并留言说明（严格剔除联系邮箱） |
| 暂缓 `hold`（[Issue #59](https://github.com/ruruamour/ai-relay-atlas/issues/59)） | `wzyp.cn/shop/aoqrl3yd` & `www.16688.com.cn/shop/S903282`（AI低价源头） | 200（SPA 空壳） | `wzyp.cn`/`pay.ldxp.cn`（链动小铺）与 `www.16688.com.cn`（16688）均已在 `platforms.csv` 登记；仓库 `shops.csv` 仅在 `2026-10-16` OpenPrice 快照有同近名「AI低价源头店」（`wzyp.cn`，商品页未标明 `aoqrl3yd`），而 5 个受支持原始聚合来源与 `products.csv` 均无 `aoqrl3yd`、`S903282`、`dhgwkh`、`mgoxte` 或 `G11111916` 记录。`2026-12-30` 只读访问全部提交链接均仅返回 1,871/1,914 字节前端 SPA 空壳（`pay.ldxp.cn` 302 跳转 `wzyp.cn`），静态响应不含商品或价格明细。暂记为 `hold`（保留开启）并留言说明所需受支持聚合来源或公开结构化数据（严格剔除 QQ 号） |
| 维持 `hold`（[Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31) / [Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35) / [Issue #48](https://github.com/ruruamour/ai-relay-atlas/issues/48) / [Issue #52](https://github.com/ruruamour/ai-relay-atlas/issues/52)） | `wzyp.cn/shop/QQQQ` / `wzyp.cn/shop/SB9T68JP` / `wishtoapp.com/shop/` | 维持原判 | 四项此前 `hold` 的发卡店铺 Issue 自上次维护者回复后均无新补充评论，维持 `hold` 开启状态，不做重复改动 |

[社区 Issue 核查记录](directory-review-issues.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---|
| [中转站主表](../../../../relays/relays.csv) | 5,256 | 5,257 | +1（新增 `tokenlynk.online`；刷新 `picode.ai`） |
| [别名表](../../../../relays/aliases.csv) | 4,351 | 4,353 | +2（`api.tokenlynk.online`、`www.tokenlynk.online` → `tokenlynk.online`） |
| [候选索引](../../candidate-index.jsonl) | 29,362 | 29,364 | +2 个新键（`tokenlynk.online`、`www.16688.com.cn`；另更新 `picode.ai`、`wzyp.cn` 的 `directory-review` 记录） |
| [报价表](../../../../relays/relay-models.csv) | 277,585 | 277,645 | +60（新增 `tokenlynk.online` +60 条） |
