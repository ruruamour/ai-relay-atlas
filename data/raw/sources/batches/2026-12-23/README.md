# 2026-12-23：每日候选（PR #36）与社区 Issue #35/#37/#38 核验

本批次合并并核验 [PR #36](https://github.com/ruruamour/ai-relay-atlas/pull/36) 新增的每日候选队列记录（`flashrouter.one` 与既有主站 `token.3dpclub.com` 的补充目录出处），以及社区提交的 [Issue #38](https://github.com/ruruamour/ai-relay-atlas/issues/38)（`pickleportapi.com` 静态登记）、[Issue #37](https://github.com/ruruamour/ai-relay-atlas/issues/37)（`vooqi.xyz`）与 [Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35)（`wzyp.cn/shop/SB9T68JP` 发卡店铺线索）。对各站公开页面、文档与只读公开接口完成核验，并在主表、别名表、店铺表与全库报价中完成去重比对。最终归并 **1 个既有主站别名**（`flashrouter.one → vphone.aifamily.vip`，写入[审核过的映射](../../../../relays/reviewed-aliases.csv)并为主站刷新 **124 条**公开报价）、新增 **2 家中转站**（`pickleportapi.com` 按静态资料路径记 `n_models=0`；`vooqi.xyz` 采入公开 `/api/v1/model-plaza` **63 条**报价），累计新增报价 **187 条**；Issue #35 记为 `hold`（暂不关闭或强行更新店铺表）。未注册登录、未调用推理接口、未点击支付/推广链接、未绕过拦截页，也未引入任何密钥或个人联系方式。

另复核社区待审 [Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)（`wzyp.cn/shop/qyqy` 球音AI）：自 `2026-12-20` 记为 `hold` 并留言说明所需公开依据后暂无提交方新回复，本次维持 `hold` 开启状态，不做重复改动。

## 核验明细

### 一、每日候选（PR #36）

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 别名归并并刷新报价 | `flashrouter.one` | `vphone.aifamily.vip`（FlashRouter） | `flashrouter.one` | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 124（主站原 0） | `flashrouter.one` 与既有已收录主域 `vphone.aifamily.vip` 的公开 `/api/v1/settings/public`（`0.2.32`，`site_name=FlashRouter`，`site_subtitle=One Router, All Access.`，`api_base_url=https://flashrouter.one`，同 `site_logo` 与 Turnstile `site_key`）及 `/api/v1/model-plaza`（`Free` 单组 124 个 OpenAI/GPT 模型）完全一致；`www.flashrouter.one` 与 `api.flashrouter.one` TLS 握手异常，两域 `/v1/models` 均返回 401 `API_KEY_REQUIRED`。归入 `vphone.aifamily.vip` 别名写入 `reviewed-aliases.csv` 不重复建站，为主站补充调用主机 `flashrouter.one`、版本 `0.2.32` 与 124 条报价 |
| 重复队列来源（不建站） | `token.3dpclub.com` | `token.3dpclub.com`（3DP TokenHub） | `cn.token.3dpclub.com` | 自定义网关 | 0（维持） | PR #36 仅补录 `apizhongzhuanzhan.com` 出处；该站已于 [2026-12-14 批次](../2026-12-14/README.md)核验并收录于主表（`n_models=0`），无需重复建站或改写 |

### 二、社区 Issue #38、#37、#35

| 结论 | 域名 | 主表/平台 | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---:|---|
| 新增（静态登记，[Issue #38](https://github.com/ruruamour/ai-relay-atlas/issues/38)） | `pickleportapi.com` | `pickleportapi.com`（川行 PicklePort） | Sub2API（`/api/v1/settings/public`） | 0 | 官网（`pickleportapi.com` 200，TLS 校验通过；`www.pickleportapi.com` 与 `api.pickleportapi.com` TLS 握手异常）、`/pricing`（200，公开 HTML 价目表列 21 款 Claude/GPT/Gemini 模型，按人民币元/百万 token 计价）、`/help`（200）、`/v1/models`（401）与公开 `/api/v1/settings/public`（`0.2.25`，`site_name=川行`，`doc_url=https://pickleportapi.com/help`，`model_plaza_enabled=false`）确认服务与主域；`/api/v1/model-plaza`、`/api/status`、`/api/pricing` 均 404，且提交方仅申请静态登记，按[贡献指南](../../../../../CONTRIBUTING.md#metadata-only)记 `n_models=0`（不采入页脚联系方式） |
| 新增并采价（[Issue #37](https://github.com/ruruamour/ai-relay-atlas/issues/37)） | `vooqi.xyz` | `vooqi.xyz`（伍六七API） | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 63 | 官网（`vooqi.xyz` 与 `www.vooqi.xyz` 200，TLS 校验通过；`api.vooqi.xyz` TLS 异常）、`/docs/`、`/docs/guide.md`（明确 OpenAI `/v1`、Claude Messages 与 Gemini `/v1beta` 接入地址均为 `https://vooqi.xyz`，站内美元余额且未公布固定人民币汇率）与 `/v1/models`（401 `API_KEY_REQUIRED`）确认规范主域为 `vooqi.xyz`；只读核验 `/api/v1/settings/public`（`0.2.32-vooqi-20261222`，`model_plaza_enabled=true`，`model_plaza_require_auth=false`）与 `/api/v1/model-plaza`（200，16 组 63 个模型，无占位倍率异常）已公开免登录可读，采入全部 63 条报价（`topup_cny_per_usd` 留空） |
| 暂缓（`hold`，[Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35)） | `wzyp.cn` | `wzyp.cn`（链动小铺 · AI账号乐园） | SaaS 店铺（`https://wzyp.cn/shop/SB9T68JP`） | — | `wzyp.cn` 已在 [platforms.csv](../../../../shops/platforms.csv) 登记为链动小铺宿主，且店铺「AI账号乐园」（`SB9T68JP`）已通过 `2026-10-16` AI号探原始数据收录于[店铺表](../../../../shops/shops.csv)（`pay.ldxp.cn`，`0.46-295.9`）与[商品表](../../../../shops/products.csv)（8 款商品，`https://pay.ldxp.cn/shop/SB9T68JP`）。2026-12-23 只读核验：`pay.ldxp.cn/shop/SB9T68JP` 跳转至 `https://wzyp.cn/shop/SB9T68JP`，直接 HTTP 请求仅返回含 `captchaType="esa"` 的 Vue SPA 空壳，不含商品明细与标价；按不绕过拦截页且店铺表仅由 `normalize_shops.py` 从受支持聚合原始来源重建原则，记 `hold` 并留言说明所需结构化公开依据，不强行更新或关闭 |

[每日候选逐域核查记录](directory-review.jsonl)与[社区 Issue 核查记录](directory-review-issues.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,244 | 5,246 | +2（新增 `pickleportapi.com`、`vooqi.xyz`；另刷新既有主站 `vphone.aifamily.vip`） |
| [别名表](../../../../relays/aliases.csv) | 4,341 | 4,342 | +1（`flashrouter.one → vphone.aifamily.vip`） |
| [候选索引](../../candidate-index.jsonl) | 29,347 | 29,349 | +2 个新键（`pickleportapi.com`、`vooqi.xyz`；另为 `flashrouter.one` 与 `wzyp.cn` 补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 275,491 | 275,678 | +187（既有主站 `vphone.aifamily.vip` +124 条，新增 `vooqi.xyz` +63 条） |
| [店铺表](../../../../shops/shops.csv) · [商品表](../../../../shops/products.csv) | 430 / 16,786 | 430 / 16,786 | +0（Issue #35 `AI账号乐园` 已在库内，缺受支持新原始来源维持现状） |
