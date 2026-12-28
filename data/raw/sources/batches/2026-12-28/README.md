# 2026-12-28：每日候选（PR #47）与社区 Issue #49/#48/#31/#35 核验

本批次合并并核查 [PR #47](https://github.com/ruruamour/ai-relay-atlas/pull/47) 新增的 **1 个**每日候选域名（`anyapi.uk`），核验社区新提交的 [Issue #49](https://github.com/ruruamour/ai-relay-atlas/issues/49)（`tommyapi.com` TommyAPI）与 [Issue #48](https://github.com/ruruamour/ai-relay-atlas/issues/48)（`wishtoapp.com/shop/` 码愿 WishToApp 店铺聚合页），并复核社区待审 [Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)（`played104` 于 `2026-12-27` 更新为 `wzyp.cn/shop/QQQQ`「球音AI·低价源头」）与 [Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35)（`wzyp.cn/shop/SB9T68JP` AI账号乐园）。对各站公开页面、文档与只读公开接口完成核验，并在主表、别名表、店铺表与全库报价中完成去重比对。最终累计新增 **2 家中转站**（`www.anyapi.vip` 采入 **283 条**公开报价与汇率 `6.69152`；`tommyapi.com` 采入 **166 条**公开报价与汇率 `1`），归并 **2 个同站别名**（`anyapi.uk`、`anyapi.vip`）写入[审核过的映射](../../../../relays/reviewed-aliases.csv)，累计新增报价 **449 条**。未注册登录、未调用推理接口、未点击支付/推广链接、未绕过验证码/拦截页，也未引入任何密钥或个人联系方式。

## 核验明细

### 一、每日候选（PR #47）

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 归并别名并新增主站（[PR #47](https://github.com/ruruamour/ai-relay-atlas/pull/47)） | `anyapi.uk` | `www.anyapi.vip`（Anyapi.vip） | — | New-API（`/api/status`、`/api/pricing`） | 283 | 官网 `www.anyapi.vip`（200，TLS 校验通过；根域 `anyapi.vip` 301 重定向至 `https://www.anyapi.vip/`；`anyapi.uk` 同款 200；`www.anyapi.uk` 与 `api.anyapi.*` SSL 握手异常）、文档站 `docs.anyapi.vip`（200，官网链接指向 `https://www.anyapi.vip`）、`/v1/models`（401 `lab token denied`）与公开 `/api/status`（`20261228-094317`，`system_name=Anyapi.vip`，`agent_site_user_id=733601`，`api_info` 并列主线路 `https://www.anyapi.vip` 与备用线路 `https://anyapi.uk`，`price=1`、`usd_exchange_rate=6.69152`、`currency_type=USD`、`payment_currency_symbol=$`、`enable_online_topup=true`）确认规范主域与调用主机为 `www.anyapi.vip`，两域 `/api/pricing` 完全一致（283 模型，169 项 token 计价 + 114 项按次计价，无 `37.5` 占位倍率与 `tiered_expr`）；将 `anyapi.uk` 与 `anyapi.vip` 作为别名写入 `reviewed-aliases.csv`，并按 `scan.py` + `merge.py` 采入 `www.anyapi.vip` 全部 283 条报价与汇率 `6.69152`（与同汇率站点 `aihuber.xyz` 模型集与价格均独立无重复） |

### 二、社区 Issue #49（中转站收录）

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增并采价（[Issue #49](https://github.com/ruruamour/ai-relay-atlas/issues/49)） | `tommyapi.com` | `tommyapi.com`（TommyAPI） | — | New-API（`/api/status`、`/api/pricing`） | 166 | 官网（`tommyapi.com` 200，TLS 校验通过；`www.tommyapi.com` 301 重定向至 `https://tommyapi.com/`；`api.tommyapi.com` SSL 握手异常）、`/models/`、`/pricing/`、`/docs/`（明确 `base_url` 为 `https://tommyapi.com/v1`）、`/status/`、`/v1/models`（401 `Invalid token`）与公开 `/api/status`（`v1.0.0-rc.8`，`system_name=TommyAPI`，`server_address=https://tommyapi.com`，`price=1`、`quota_display_type=CNY`、`usd_exchange_rate=1`、`register_enabled=true`、`self_use_mode_enabled=false`）确认规范主域与调用主机为 `tommyapi.com`。交叉核对 `/api/pricing`（`group_ratio` `default`/`codexshim=2`，166 模型，无 `37.5` 占位倍率）与 `/catalog.json`（`currency=CNY`，166 模型）：154 个文本模型（含 8 项 `tiered_expr` Qwen 模型基准档）按 New-API 公式计算结果与 `/catalog.json` 人民币单价逐项一致，另 12 项图像/视频模型在 `/catalog.json` 标为按张/按秒/按规格人民币计价；站内 `/api/status` 与 `/pricing/` 均明确「充值 ¥1 = ¥1」（未见站内页面公布 `1 USD = 7.00 CNY`），故按 `topup_cny_per_usd=1` 采入全部 166 条报价以确保实付人民币折算准确（严格剔除 `/api/status` 页脚与 FAQ 联系方式）；与库内既有站点无重复 |

### 三、社区 Issue #48、#31、#35（发卡店铺线索复核）

| 结论 | 域名 / 店铺 | 状态 | 复核摘要 |
|---|---|---|---|
| 暂缓 `hold`（[Issue #48](https://github.com/ruruamour/ai-relay-atlas/issues/48)） | `wishtoapp.com/shop/`（码愿 WishToApp） | 200（自建聚合门户） | 同品牌 API 中转站 `sub2api.wishtoapp.com` 已于 [2026-12-26 批次](../2026-12-26/README.md)（Issue #42）收录于 `relays.csv`。`2026-12-28` 只读核验 `https://wishtoapp.com/shop/` 返回 200，页面内嵌 SSR JSON（`ldxp.meta.sources`）列出三家 SaaS 底层店铺共 1,210 款在售商品（链动 `wzyp.cn/shop/6YHGJOPN` 973 款、云猫 `catfk.com/shop/R94NH0EB` 155 款、16688 `www.16688.com.cn/shop/S505899` 82 款）及 26 项代充方案，但首屏 HTML 仅内嵌第 1 页 24 条商品；直访三处底层 SaaS 店铺均返回前端 SPA 空壳（`wzyp.cn` 含 `captchaType="esa"`）。当前仓库 `shops.csv`/`products.csv` 及 5 个受支持原始来源均无相关店铺记录，按[贡献指南](../../../../../CONTRIBUTING.md#提交发卡店铺)与[店铺归一输入](../../../../README.md#shop-inputs)不手工直写单店、需维护者评估是否将自建单商聚合页纳入 `normalize_shops.py`，故暂记 `hold` 并留言说明 |
| 维持 `hold`（[Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)） | `wzyp.cn/shop/QQQQ`（球音AI·低价源头） | 200（`esa` SPA 壳） | 提交方于 `2026-12-27` 两次跟帖停用原 `wzyp.cn/shop/qyqy`，更新为 `https://wzyp.cn/shop/QQQQ` 并更名为「球音AI·低价源头」。`2026-12-28` 只读核验确认 `data/shops/shops.csv`、`data/shops/products.csv` 及受支持原始聚合来源均无 `QQQQ` 或「球音AI·低价源头」记录；直接 HTTP 请求 `https://wzyp.cn/shop/QQQQ` 仍返回含 `captchaType="esa"` 与 `/ld/esa-captcha.js` 的前端 Vue SPA 空壳，静态响应不含店铺或商品明细。按不绕过验证码/拦截页原则且 `shops.csv`/`products.csv` 仅由 `normalize_shops.py` 从受支持原始来源重建，继续记为 `hold` 并在 Issue 留言说明（严格剔除评论中个人联系方式） |
| 维持 `hold`（[Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35)） | `wzyp.cn/shop/SB9T68JP`（AI账号乐园） | 200（`esa` SPA 壳） | 自 `2026-12-23` 回复 `hold` 说明所需结构化公开依据以来暂无提交方新回复；`2026-12-28` 只读访问 `https://wzyp.cn/shop/SB9T68JP` 仍返回 `captchaType="esa"` 前端 Vue SPA 空壳，维持 `hold` 开启状态，不做重复改动 |

[每日候选逐域核查记录](directory-review.jsonl)与[社区 Issue 核查记录](directory-review-issues.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---|
| [中转站主表](../../../../relays/relays.csv) | 5,251 | 5,253 | +2（新增 `www.anyapi.vip`、`tommyapi.com`） |
| [别名表](../../../../relays/aliases.csv) | 4,346 | 4,348 | +2（`anyapi.uk → www.anyapi.vip`、`anyapi.vip → www.anyapi.vip`） |
| [候选索引](../../candidate-index.jsonl) | 29,356 | 29,359 | +3 个新键（`www.anyapi.vip`、`tommyapi.com`、`wishtoapp.com`；另为 `anyapi.uk` 与 `wzyp.cn` 补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 276,679 | 277,128 | +449（新增 `www.anyapi.vip` +283 条、`tommyapi.com` +166 条） |
