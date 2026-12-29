# 2026-12-29：每日候选（PR #51）与社区 Issue #53/#48/#52/#31/#35 核验

本批次合并并核查 [PR #51](https://github.com/ruruamour/ai-relay-atlas/pull/51) 新增的 **2 个**每日候选域名（`lifeup.top`、`openai-next.com`），核验社区新提交的 [Issue #53](https://github.com/ruruamour/ai-relay-atlas/issues/53)（`moyunai.net` 魔云 MOYUN AI）与 [Issue #52](https://github.com/ruruamour/ai-relay-atlas/issues/52)（`wzyp.cn/shop/QQQQ` 球音AI·低价源头），并复核社区待审 [Issue #48](https://github.com/ruruamour/ai-relay-atlas/issues/48)（`wishtoapp.com/shop/` 码愿 WishToApp 补充公开目录接口）、[Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)（与 #52 指向同一店铺）与 [Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35)（`wzyp.cn/shop/SB9T68JP` AI账号乐园）。对各站公开页面、文档与只读公开接口完成核验，并在主表、别名表、店铺表与全库报价中完成去重比对。最终累计新增 **3 家中转站**（`openai-next.com` 采入 **457 条**公开报价与汇率 `5`；`lifeup.top` 与 `moyunai.net` 因 token 模型全部采用 `tiered_expr` 且主要占位 `37.5` 暂记 `n_models=0`），归并 **3 个同站别名**（`api.openai-next.com`、`us.api.openai-next.com`、`www.openai-next.com`）写入[审核过的映射](../../../../relays/reviewed-aliases.csv)，累计新增报价 **457 条**。未注册登录、未调用推理接口、未点击支付/推广链接、未绕过验证码/拦截页，也未引入任何密钥或个人联系方式。

## 核验明细

### 一、每日候选（PR #51）

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增（`n_models=0`、[PR #51](https://github.com/ruruamour/ai-relay-atlas/pull/51)） | `lifeup.top` | `lifeup.top`（Life Up —— 拥抱未来·无限进步） | `api.lifeup.top` | New-API（`/api/status`、`/api/pricing`） | 0 | 官网（`lifeup.top`、`www.lifeup.top`、`api.lifeup.top` 均返回 200，TLS 校验通过）、`/v1/models`（401 `Invalid token`）与公开 New-API `/api/status`（`dev-d71d30d3fdc8`，`system_name=Life Up —— 拥抱未来·无限进步`，`server_address=https://lifeup.top`，`passkey_rp_id=lifeup.top`，`api_info` 指向主力路线 `https://api.lifeup.top/v1`，`self_use_mode_enabled=false`、`demo_site_enabled=false`）确认规范主域为 `lifeup.top`、调用主机为 `api.lifeup.top`。公开 `/api/pricing` 含 79 个模型，其中全部 56 项 token 计价模型采用 `tiered_expr` 且 `model_ratio` 占位 `37.5`（其余 23 项为 `quota_type=1` 图像按次计价），且 `/api/status` 仅含 `price=1`、`quota_display_type=USD`、`usd_exchange_rate=7.3` 未附收款符号，充值汇率尚待明确，按已核实但未采集报价路径入库（`n_models=0`）；与库内既有站点无重复 |
| 新增并采价（[PR #51](https://github.com/ruruamour/ai-relay-atlas/pull/51)） | `openai-next.com` | `openai-next.com`（Vectrust） | `api.openai-next.com` | New-API/One-API（`/api/status`、`/api/pricing`） | 457 | 官网（`openai-next.com` 与 `www.openai-next.com` 均返回 200，TLS 校验通过，标题 `Vectrust · 所有大模型，一个 API`）明确控制台与 API 主站为 `openai-next.com`、默认按量通道为 `api.openai-next.com`、美国长请求节点 `us.api.openai-next.com` 与主站路由和密钥一致（实测 `/api/pricing` 与 `api.openai-next.com` 完全一致），另注明 `draw.openai-next.com` 为独立按次站点（账号/密钥不互通，不予合并）。`api.openai-next.com/v1/models` 返回 401 `Invalid token`、公开 `/api/status`（`v36.3.3`，`system_name=Vectrust`，`server_address=https://api.openai-next.com`，`price=5`，`usd_exchange_rate=7.3`，`RegisterEnabled=true`）与 `/api/pricing`（457 模型，13 分组；31 项 `37.5` 占位模型由 `dedupe` 自动标为 `default` 排除排名）已通过 `scan.py` 与 `merge.py` 采入 457 条公开报价与汇率 `5`，并将 `api.openai-next.com`（既有关联候选）、`us.api.openai-next.com` 与 `www.openai-next.com` 写入 `reviewed-aliases.csv`（严格剔除联系邮箱信息）；与库内既有站点无重复 |

### 二、社区 Issue #53（中转站收录）

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增（`n_models=0`、[Issue #53](https://github.com/ruruamour/ai-relay-atlas/issues/53)） | `moyunai.net` | `moyunai.net`（魔云 MOYUN AI） | — | New-API（`/api/status`、`/api/pricing`） | 0 | 官网（`moyunai.net` 与 `www.moyunai.net` 均返回 200，TLS 校验通过）、`/gpt-pojia.html`（200）、`/v1/models`（401 `无效的令牌`）与公开 `/api/status`（`v1.0.0-rc.53`，`system_name=魔云 MOYUN AI`，`server_address=https://moyunai.net`，`api_info` 指向 `https://moyunai.net/v1`，`price=7.2`，`quota_display_type=CNY`，`usd_exchange_rate=1`，`register_enabled=true`、`self_use_mode_enabled=false`）确认规范主域与调用主机均为 `moyunai.net`，记 `topup_cny_per_usd=7.2`。公开 `/api/pricing` 返回 68 个模型，但全部 68 项均采用 `billing_mode=tiered_expr`（其中 63 项 `model_ratio` 为占位值 `37.5`，且部分非 `37.5` 项如 `gpt-5.6-terra` 的 `model_ratio` 与 `tiered_expr` 口径不一致），为避免写入失真报价，按已核实但未采集报价路径入库（`n_models=0`）；与库内既有站点无重复 |

### 三、社区 Issue #48、#52、#31、#35（发卡店铺线索核验与复核）

| 结论 | 域名 / 店铺 | 状态 | 复核摘要 |
|---|---|---|---|
| 维持 `hold`（[Issue #48](https://github.com/ruruamour/ai-relay-atlas/issues/48)） | `wishtoapp.com/shop/`（码愿 WishToApp） | 200（`catalog` JSON 接口） | 提交方于 `2026-12-28` 补充免登录公开只读接口 `GET https://wishtoapp.com/shop/api/market/catalog` 与脱敏快照说明。`2026-12-29` 只读访问该接口返回 HTTP 200 JSON（共 1,230 条在售商品：链动 995、云猫 152、16688 83，结构含 `id`/`name`/`price`/`currency`/`stock`/`category`/`brand`/`warranty_summary`/`platform`/`source_id`/`snapshot_at` 等字段，另含 `checkout_url`/`buy_path` 需剥离）。按[贡献指南](../../../../../CONTRIBUTING.md#提交发卡店铺)与[店铺归一输入](../../../../README.md#shop-inputs)，`shops.csv`/`products.csv` 仅由 `tools/normalize_shops.py` 从受支持聚合原始来源重建，接入单商自建聚合门户需维护者评估新数据源适配与去重规范，维持 `hold`（保留 Issue 开启）并留言反馈接口已复核通过、待数据源适配评估 |
| 暂缓 `hold`（[Issue #52](https://github.com/ruruamour/ai-relay-atlas/issues/52)） | `wzyp.cn/shop/QQQQ`（球音AI·低价源头） | 200（`shopApi` JSON / `esa` SPA 壳） | 社区新提交店铺 `wzyp.cn/shop/QQQQ`（与未关闭的 [Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31) 指向同一店铺）。`wzyp.cn` 已在 `platforms.csv` 与 `normalize_shops.py` 登记为链动小铺宿主，库内 `shops.csv`/`products.csv` 及 5 个受支持原始来源均无 `QQQQ` 记录。`2026-12-29` 只读核验：访问 `https://wzyp.cn/shop/QQQQ` 仍返回含 `captchaType="esa"` 的前端 SPA 空壳；只读请求提交方提供的 `POST /shopApi/Shop/info`（200，`nickname=球音AI·低价源头`，`goods_count=155`，附带外链 `api.auash.com` 已归属于库内既有主站 `ai.auash.com`）与 `POST /shopApi/Shop/goodsList`（200，`total=154`）。因单店 SaaS 后端接口尚未纳入 `normalize_shops.py` 受支持聚合原始来源且不手工写入单店商品，记为 `hold` 并留言说明（严格剔除公告与按钮中的群号及邀请链接，并提示与 #31 重复） |
| 维持 `hold`（[Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31) / [Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35)） | `wzyp.cn/shop/QQQQ` / `wzyp.cn/shop/SB9T68JP` | 维持原判 | Issue #31（与 #52 同店）及 Issue #35（`AI账号乐园`）自上次 `hold` 回复后均无新补充评论，维持 `hold` 开启状态，不做重复改动 |

[每日候选逐域核查记录](directory-review.jsonl)与[社区 Issue 核查记录](directory-review-issues.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---|
| [中转站主表](../../../../relays/relays.csv) | 5,253 | 5,256 | +3（新增 `lifeup.top`、`openai-next.com`、`moyunai.net`） |
| [别名表](../../../../relays/aliases.csv) | 4,348 | 4,351 | +3（`api.openai-next.com`、`us.api.openai-next.com`、`www.openai-next.com` → `openai-next.com`） |
| [候选索引](../../candidate-index.jsonl) | 29,361 | 29,362 | +1 个新键（`moyunai.net`；另更新 `lifeup.top`、`openai-next.com`、`wishtoapp.com`、`wzyp.cn` 的 `directory-review` 记录） |
| [报价表](../../../../relays/relay-models.csv) | 277,128 | 277,585 | +457（新增 `openai-next.com` +457 条） |
