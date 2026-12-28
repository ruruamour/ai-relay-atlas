# 2026-12-28：每日候选（PR #47）与社区 Issue #31/#35 复核

本批次合并并核查 [PR #47](https://github.com/ruruamour/ai-relay-atlas/pull/47) 新增的 **1 个**每日候选域名（`anyapi.uk`），并复核社区待审 [Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)（`played104` 于 `2026-12-27` 更新店铺链接与名称为 `wzyp.cn/shop/QQQQ`「球音AI·低价源头」）与 [Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35)（`wzyp.cn/shop/SB9T68JP` AI账号乐园）。对各站公开页面、文档与只读公开接口完成核验，并在主表、别名表、店铺表与全库报价中完成去重比对。最终确认 `anyapi.uk` 为 **Anyapi.vip**（规范主域 `www.anyapi.vip`）的备用路线，新增 **1 家中转站**（`www.anyapi.vip`，采入 **283 条**公开报价与汇率 `6.69152`），归并 **2 个同站别名**（`anyapi.uk`、`anyapi.vip`）写入[审核过的映射](../../../../relays/reviewed-aliases.csv)。未注册登录、未调用推理接口、未点击支付/推广链接、未绕过验证码/拦截页，也未引入任何密钥或个人联系方式。

## 核验明细

### 一、每日候选（PR #47）

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 归并别名并新增主站（[PR #47](https://github.com/ruruamour/ai-relay-atlas/pull/47)） | `anyapi.uk` | `www.anyapi.vip`（Anyapi.vip） | — | New-API（`/api/status`、`/api/pricing`） | 283 | 官网 `www.anyapi.vip`（200，TLS 校验通过；根域 `anyapi.vip` 301 重定向至 `https://www.anyapi.vip/`；`anyapi.uk` 同款 200；`www.anyapi.uk` 与 `api.anyapi.*` SSL 握手异常）、文档站 `docs.anyapi.vip`（200，官网链接指向 `https://www.anyapi.vip`）、`/v1/models`（401 `lab token denied`）与公开 `/api/status`（`20261228-094317`，`system_name=Anyapi.vip`，`agent_site_user_id=733601`，`api_info` 并列主线路 `https://www.anyapi.vip` 与备用线路 `https://anyapi.uk`，`price=1`、`usd_exchange_rate=6.69152`、`currency_type=USD`、`payment_currency_symbol=$`、`enable_online_topup=true`）确认规范主域与调用主机为 `www.anyapi.vip`，两域 `/api/pricing` 完全一致（283 模型，169 项 token 计价 + 114 项按次计价，无 `37.5` 占位倍率与 `tiered_expr`）；将 `anyapi.uk` 与 `anyapi.vip` 作为别名写入 `reviewed-aliases.csv`，并按 `scan.py` + `merge.py` 采入 `www.anyapi.vip` 全部 283 条报价与汇率 `6.69152`（与同汇率站点 `aihuber.xyz` 模型集与价格均独立无重复） |

### 二、社区 Issue #31、#35 复核

| 结论 | 域名 / 店铺 | 状态 | 复核摘要 |
|---|---|---|---|
| 维持 `hold`（[Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)） | `wzyp.cn/shop/QQQQ`（球音AI·低价源头） | 200（`esa` SPA 壳） | 提交方于 `2026-12-27` 两次跟帖停用原 `wzyp.cn/shop/qyqy`，更新为 `https://wzyp.cn/shop/QQQQ` 并更名为「球音AI·低价源头」。`2026-12-28` 只读核验确认 `data/shops/shops.csv`、`data/shops/products.csv` 及受支持原始聚合来源均无 `QQQQ` 或「球音AI·低价源头」记录；直接 HTTP 请求 `https://wzyp.cn/shop/QQQQ` 仍返回含 `captchaType="esa"` 与 `/ld/esa-captcha.js` 的前端 Vue SPA 空壳，静态响应不含店铺或商品明细。按不绕过验证码/拦截页原则且 `shops.csv`/`products.csv` 仅由 `normalize_shops.py` 从受支持原始来源重建，继续记为 `hold` 并在 Issue 留言说明新链接仍需补充可直读的结构化公开依据或受支持聚合来源（严格剔除评论中个人联系方式） |
| 维持 `hold`（[Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35)） | `wzyp.cn/shop/SB9T68JP`（AI账号乐园） | 200（`esa` SPA 壳） | 自 `2026-12-23` 回复 `hold` 说明所需结构化公开依据以来暂无提交方新回复；`2026-12-28` 只读访问 `https://wzyp.cn/shop/SB9T68JP` 仍返回 `captchaType="esa"` 前端 Vue SPA 空壳，维持 `hold` 开启状态，不做重复改动 |

[每日候选逐域核查记录](directory-review.jsonl)与[社区 Issue 核查记录](directory-review-issues.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---|
| [中转站主表](../../../../relays/relays.csv) | 5,251 | 5,252 | +1（新增 `www.anyapi.vip`） |
| [别名表](../../../../relays/aliases.csv) | 4,346 | 4,348 | +2（`anyapi.uk → www.anyapi.vip`、`anyapi.vip → www.anyapi.vip`） |
| [候选索引](../../candidate-index.jsonl) | 29,356 | 29,357 | +1 个新键（`www.anyapi.vip`；另为 `anyapi.uk` 与 `wzyp.cn` 补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 276,679 | 276,962 | +283（新增 `www.anyapi.vip` +283 条） |
