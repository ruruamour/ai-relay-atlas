# 2027-01-01：社区 Issue #61（llapi.org 灵链云）与待审 #31/#35/#48/#52/#55/#59 核验

本批次无待处理开放 PR；核验社区新提交的 [Issue #61](https://github.com/ruruamour/ai-relay-atlas/issues/61)（`llapi.org` 灵链云），并确认此前处于 `hold` 状态的发卡店铺 [Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)、[Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35)、[Issue #48](https://github.com/ruruamour/ai-relay-atlas/issues/48)、[Issue #52](https://github.com/ruruamour/ai-relay-atlas/issues/52)、[Issue #55](https://github.com/ruruamour/ai-relay-atlas/issues/55) 与 [Issue #59](https://github.com/ruruamour/ai-relay-atlas/issues/59) 自上次维护者回复后均无新补充评论。最终新增 **1 家中转站**（`llapi.org` 按已核实但未采集报价路径记 `n_models=0`，`topup_cny_per_usd=1`，归并 **1 条**同站别名 `www.llapi.org` 至[审核过的映射](../../../../relays/reviewed-aliases.csv)），对其余 6 项 `hold` Issue 维持原判。未注册登录、未调用推理接口、未点击支付/推广链接、未绕过验证码/拦截页，也未引入任何密钥或个人联系方式。

## 核验明细

### 一、社区 Issue #61（中转站收录）

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增并归并别名（`n_models=0`、[Issue #61](https://github.com/ruruamour/ai-relay-atlas/issues/61)） | `llapi.org` | `llapi.org`（灵链云API） | — | Sub2API `2.32.2.1`（`/api/v1/settings/public`） | 0 | 官网（`llapi.org` 与 `www.llapi.org` 均返回 200 且 canonical 指向 `https://llapi.org/`，TLS 校验通过；`api.llapi.org` TLS 握手异常）、`/v1/models`（401 `API_KEY_REQUIRED`）、公开 Sub2API `/api/v1/settings/public`（`v2.32.2.1`，`site_name=灵链云API`，`api_base_url=https://llapi.org`，`registration_enabled=true`，`model_plaza_enabled=false`，`custom_endpoints` 指向 `https://llapi.org/v1`）与接入指南 `guide.llapi.org`（200）确认规范主域与调用主机均为 `llapi.org`，并将 `www.llapi.org` 写入 `reviewed-aliases.csv`。标准公开报价接口 `/api/status`、`/api/pricing`、`/api/provider/pricing` 及 `/api/v1/model-plaza`（`Model plaza is not enabled`）均返回 404；`guide.llapi.org/model-pricing`（200）展示 4 家模型厂商 13 个分组 75 个模型并注明「本站价格按充值额度 1:1 显示为美元」（记 `topup_cny_per_usd=1`），其配套 `guide.llapi.org/api/pricing` 为 `status=partial`（7 模型）的自定义部分快照 JSON 且非 `scan.py` 支持格式，按[贡献指南](../../../../../CONTRIBUTING.md#metadata-only)已核实但未采集报价路径入库（`n_models=0`，严格剔除副标题与指南中的群聊/联系方式）；与库内既有站点（含 `api.relaylink.cloud`）无重复 |

### 二、既有 `hold` 发卡店铺 Issue 复核

| 结论 | 域名 / 店铺 | 状态 | 复核摘要 |
|---|---|---|---|
| 维持 `hold`（[Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31) / [Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35) / [Issue #48](https://github.com/ruruamour/ai-relay-atlas/issues/48) / [Issue #52](https://github.com/ruruamour/ai-relay-atlas/issues/52) / [Issue #55](https://github.com/ruruamour/ai-relay-atlas/issues/55) / [Issue #59](https://github.com/ruruamour/ai-relay-atlas/issues/59)） | `wzyp.cn/shop/QQQQ` / `wzyp.cn/shop/SB9T68JP` / `wishtoapp.com/shop/` / `www.16688.com.cn/shop/S833876` / `wzyp.cn/shop/aoqrl3yd` & `www.16688.com.cn/shop/S903282` | 维持原判 | 六项此前 `hold` 的发卡店铺 Issue 自上次维护者回复后均无新补充评论，维持 `hold` 开启状态，不做重复改动 |

[社区 Issue 核查记录](directory-review-issues.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---|
| [中转站主表](../../../../relays/relays.csv) | 5,257 | 5,258 | +1（新增 `llapi.org`） |
| [别名表](../../../../relays/aliases.csv) | 4,353 | 4,354 | +1（`www.llapi.org → llapi.org`） |
| [候选索引](../../candidate-index.jsonl) | 29,364 | 29,365 | +1 个新键（`llapi.org`） |
| [报价表](../../../../relays/relay-models.csv) | 277,645 | 277,645 | +0 |
