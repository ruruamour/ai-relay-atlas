# 2027-01-02：社区 Issue #62（dodocode.top DODO Code）、Issue #63（链动小铺·商家6053）与待审复核

本批次无待处理开放 PR；核验社区新提交的 [Issue #62](https://github.com/ruruamour/ai-relay-atlas/issues/62)（`dodocode.top` DODO Code）与 [Issue #63](https://github.com/ruruamour/ai-relay-atlas/issues/63)（`wzyp.cn/shop/5GYJ0JZ9` 链动小铺·商家6053），并确认此前处于 `hold` 状态的发卡店铺 [Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)、[Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35)、[Issue #48](https://github.com/ruruamour/ai-relay-atlas/issues/48)、[Issue #52](https://github.com/ruruamour/ai-relay-atlas/issues/52)、[Issue #55](https://github.com/ruruamour/ai-relay-atlas/issues/55) 与 [Issue #59](https://github.com/ruruamour/ai-relay-atlas/issues/59) 自上次维护者回复后均无新补充评论。最终新增 **1 家中转站**（`dodocode.top` 采入 `/api/v1/model-plaza` 15 条公开报价），将发卡店铺 Issue #63 记为 `hold`（保留开启），其余 6 项既有 `hold` Issue 维持原判。未注册登录、未调用推理接口、未点击支付/推广链接、未绕过验证码/拦截页，也未引入任何密钥或个人联系方式。

## 核验明细

### 一、社区 Issue #62（中转站收录）

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增并采入报价（[Issue #62](https://github.com/ruruamour/ai-relay-atlas/issues/62)） | `dodocode.top` | `dodocode.top`（DODO Code） | — | Sub2API `0.2.34`（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 15 | 官网（`dodocode.top` 跳转 `/login` 返回 200 且 TLS 校验通过；`www.dodocode.top` 证书校验失败；`api.dodocode.top` 为 `AI 模型检测 · DODO Code` 工具页且 `/v1/models`、`/api/v1/settings/public` 返回 404）、`/tools/api-example`（200，`canonical=https://dodocode.top/tools/api-example`，示例调用地址 `https://dodocode.top/v1`）、`/v1/models`（401 `API_KEY_REQUIRED`）与公开 Sub2API `/api/v1/settings/public`（`v0.2.34`，`site_name=DODO Code`，`api_base_url=https://dodocode.top/`，`registration_enabled=true`，`model_plaza_enabled=true`）确认规范主域与调用主机均为 `dodocode.top`。实测 `/api/v1/model-plaza`（200）当前仅见 `DD029-国模官key（企业专用）` 分组（`rate_multiplier=0.3`，`peak_rate_enabled=false`）共 15 个按 Token 计价模型（`intervals` 均为空数组），已通过 `scan.py` 与 `merge.py` 采入 15 条报价；未公开标准人民币充值汇率故 `topup_cny_per_usd` 留空；与库内既有站点（含 `dia.dodo-ya.com`）无重复 |

### 二、社区 Issue #63 与既有 `hold` 发卡店铺 Issue 复核

| 结论 | 域名 / 店铺 | 状态 | 复核摘要 |
|---|---|---|---|
| 暂记 `hold`（[Issue #63](https://github.com/ruruamour/ai-relay-atlas/issues/63)） | `wzyp.cn/shop/5GYJ0JZ9`（链动小铺·商家6053） | `hold`（保留开启） | `wzyp.cn` 已在 `platforms.csv` 登记为链动小铺宿主；库内 `shops.csv`、`products.csv` 及 5 个受支持原始聚合来源均无 `5GYJ0JZ9`、`2ji1a0` 或「商家6053」记录。直访 `https://wzyp.cn/shop/5GYJ0JZ9` 与 `https://wzyp.cn/item/2ji1a0` 仅返回含 `esa` 标识的 2,108 字节前端 SPA 空壳；只读调用 `POST /shopApi/Shop/info`（200，`nickname=商家6053`，`goods_count=1`，`deposit_money=300`）与 `POST /shopApi/Shop/goodsList`（200，`total=1`，`price=69`）可读取 JSON，但属于单店 SaaS 后端接口而非 `normalize_shops.py` 受支持聚合原始来源，按[贡献指南](../../../../../CONTRIBUTING.md#提交发卡店铺)暂记为 `hold` 并留言说明所需公开聚合依据（严格剔除 Issue 及接口返回中的 QQ 号与手机号） |
| 维持 `hold`（[Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31) / [Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35) / [Issue #48](https://github.com/ruruamour/ai-relay-atlas/issues/48) / [Issue #52](https://github.com/ruruamour/ai-relay-atlas/issues/52) / [Issue #55](https://github.com/ruruamour/ai-relay-atlas/issues/55) / [Issue #59](https://github.com/ruruamour/ai-relay-atlas/issues/59)） | `wzyp.cn/shop/QQQQ` / `wzyp.cn/shop/SB9T68JP` / `wishtoapp.com/shop/` / `www.16688.com.cn/shop/S833876` / `wzyp.cn/shop/aoqrl3yd` & `www.16688.com.cn/shop/S903282` | 维持原判 | 六项此前 `hold` 的发卡店铺 Issue 自上次维护者回复后均无新补充评论，维持 `hold` 开启状态，不做重复改动 |

[社区 Issue 核查记录](directory-review-issues.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---|
| [中转站主表](../../../../relays/relays.csv) | 5,258 | 5,259 | +1（新增 `dodocode.top`） |
| [别名表](../../../../relays/aliases.csv) | 4,354 | 4,354 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,365 | 29,366 | +1 个新键（`dodocode.top`） |
| [报价表](../../../../relays/relay-models.csv) | 277,645 | 277,660 | +15 |
