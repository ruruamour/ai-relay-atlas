# 2026-12-20：每日候选（PR #30）与社区 Issue #31 核验

本批次合并并核查 [PR #30](https://github.com/ruruamour/ai-relay-atlas/pull/30) 新增的每日候选队列记录，以及社区提交的 [Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)（发卡店铺线索）。未注册登录、未调用推理接口、未点击购买/推广链接、未绕过拦截页，也未引入任何密钥或个人联系方式。

## 核验明细

### 一、每日候选（PR #30）

- PR #30 为 `daily-candidates.jsonl` 新增 1 条来源记录：`niceai.dev`（来源 `apizhongzhuanzhan.com`，`first_seen=2026-12-19`）。
- `niceai.dev` 已于 [2026-12-16 批次](../2026-12-16/README.md)完成核验并入库（主表已记录规范主域 `niceai.dev`、调用主机 `api.niceai.dev` 与 61 条报价）。运行 `tools/discover/prereview_candidates.py` 检出待核验新域名为 **0**，无需重复建站或改写主表。

### 二、社区 Issue #31（`hold`）

| 结论 | 宿主域名 | 提交店铺 | 核验来源 | 状态码 | 说明 |
|---|---|---|---|---:|---|
| 暂缓（`hold`） | `wzyp.cn`（链动小铺） | 球音AI | `https://wzyp.cn/shop/qyqy` | 403（浏览器）/ 200（SPA 壳） | `wzyp.cn` 已在 [platforms.csv](../../../../shops/platforms.csv) 登记为链动小铺 SaaS 宿主；库内受支持店铺原始来源及 `shops.csv`/`products.csv` 均无该店记录。2026-12-20 只读核验：直接 HTTP 请求仅返回含 `captchaType="esa"` 的 Vue SPA 空壳，只读无头浏览器访问被阿里云 ESA（`http_bot_simple`）返回 403 拦截；按只读不绕过拦截页原则停止抓取，且按[贡献指南](../../../../../CONTRIBUTING.md#提交发卡店铺)与[数据说明](../../../../README.md#shop-inputs)，`shops.csv`/`products.csv` 仅由 `normalize_shops.py` 从受支持的原始聚合来源重建，暂不支持仅凭被拦截的单店 SaaS 链接直接手工入库。已记 `hold` 并在 Issue #31 留言说明所需公开依据，暂不关闭。 |

[社区 Issue 核查记录](directory-review-issues.jsonl)保存公开链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,240 | 5,240 | +0 |
| [别名表](../../../../relays/aliases.csv) | 4,341 | 4,341 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,341 | 29,342 | +1（新增 `wzyp.cn` 核查记录） |
| [报价表](../../../../relays/relay-models.csv) | 275,332 | 275,332 | +0 |
| [店铺表](../../../../shops/shops.csv) · [商品表](../../../../shops/products.csv) | 430 / 16,786 | 430 / 16,786 | +0 |
