# 2026-12-22：每日候选（PR #34）与社区 Issue #33 逐站核验

本批次合并并核验 [PR #34](https://github.com/ruruamour/ai-relay-atlas/pull/34) 新增的 **2 个**每日候选域名（`imiss.site`、`mytk.lol`），以及社区提交的 [Issue #33](https://github.com/ruruamour/ai-relay-atlas/issues/33)（既有主站 `api.linktoagi.com` 报价纠错刷新）。对各站公开页面、文档与只读公开接口完成核验，并在主表、别名表与全库报价中完成去重比对。最终新增 **2 家中转站**（`imiss.site` 与 `mytk.lol` 均因占位 `model_ratio=37.5` / `billing_expr` 或自定义 `billing_display` 记 `n_models=0`），并刷新既有主站 `api.linktoagi.com` 报价（`47 → 46` 行，净变化 `-1`）。未注册登录、未调用推理接口、未点击支付/推广链接、未绕过拦截页，也未引入任何密钥或个人联系方式。

另复核社区待审 [Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)（`wzyp.cn/shop/qyqy` 球音AI）：自 `2026-12-20` 记为 `hold` 并留言说明所需公开依据后暂无提交方新回复，本次维持 `hold` 开启状态，不做重复改动。

## 核验明细

### 一、每日候选（PR #34）

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增（`n_models=0`） | `imiss.site` | `imiss.site`（iMiss） | — | New-API（`/api/status`、`/api/pricing`） | 0 | 官网（`imiss.site` 标题 `iMiss · 客户端接入指南`，TLS 校验通过；`www.imiss.site` 与 `api.imiss.site` 不可连接）、`/docs`、`/pricing`、`/v1/models`（401 `Invalid token`）与公开 `/api/status`（`imiss-20261216-client-gone-billing`，`system_name=iMiss`，`server_address=https://imiss.site`，`api_info` 指向 `https://imiss.site/v1`，`price=1`）确认规范主域为 `imiss.site`；公开 `/api/pricing` 含 31 组 106 个模型（覆盖 GPT/Claude/Gemini/DeepSeek/Kimi/GLM/Grok/Doubao/NAI），其中 88 项采用 `billing_expr` 阶梯/表达式计费且 `model_ratio` 占位 `37.5`，为避免写入失真报价，本次主表记 `n_models=0`（严格剔除群聊联系信息） |
| 新增（`n_models=0`） | `mytk.lol` | `mytk.lol`（MyToken API） | — | New-API（`/api/status`、`/api/pricing`） | 0 | 官网（`mytk.lol` 与 `www.mytk.lol`、`api.mytk.lol` 均返回同站 200，TLS 校验通过）、`/docs/`（Mytoken API 文档中心）、`/pricing`、`/v1/models` 与 `api2.mytk.lol/v1/models`（均返回 401 `AUTH_FAILED`）与公开 `/api/status`（`system_name=MyToken API`，`server_address=https://mytk.lol`，`api_info` 含主请求地址 `https://mytk.lol/v1` 与国内直连 `https://api2.mytk.lol/v1`，`price=1`、`custom_currency_symbol=¥`、`usd_exchange_rate=1`）确认规范主域为 `mytk.lol`；公开 `/api/pricing` 含 14 组 80 个模型，但全量 80 项在 `model_ratio` 填占位值 `37.5`（按次项 `model_price=0`）而将实际单价置于自定义 `billing_display` 字段（当前扫描器未解析），为避免写入失真报价，本次主表记 `n_models=0`；与库内 `mytok.vip`（Mytok，汇率 `7.3`）等独立 |

### 二、社区 Issue #33

| 类型 | 域名 | 主表主域 | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---:|---|
| 既有站点刷新（[Issue #33](https://github.com/ruruamour/ai-relay-atlas/issues/33)） | `api.linktoagi.com` | `api.linktoagi.com`（LinkAGI） | New-API（`/api/status`、`/api/pricing`） | 46（原 47，净减 1） | 不重复建站；只读重新采集公开 `/api/status`（`v1.0.0-rc.21-qq-signup-20261221`，`quota_display_type=CNY`、`price=1`、`usd_exchange_rate=1`，2026-12-19 公告明确 `Codex \| Sale 0.10`、`Codex \| Plus 0.16`，TLS 校验通过）、`/v1/models`（401 `Unauthorized`）与 `/api/pricing`（原始 47 项含 1 项空 `model_name`，有效 46 模型），全量替换 `2026-12-16` 旧报价并写入 `2026-12` 价格变更历史（+22 条 diff）。核对 `Codex \| Sale号池` 分组倍率已由 `0.08` 上调至 `0.10`（`gpt-6.3-astra` 标准档名义报价 `0.80 / 4.00 / 0.04` 元/百万 Token），`Codex \| Plus号池` 已由 `0.15` 上调至 `0.16`（扫描器按各模型最低可用付费组入表，故 `gpt-6.3-astra` 代表行采 `Sale号池` `0.10`）；`len>=272000` 超长文分档暂未拆行，其余 `37.5` 占位模型由 `dedupe` 标为 `default` |

[每日候选逐域核查记录](directory-review.jsonl)与[社区 Issue 核查记录](directory-review-issues.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,242 | 5,244 | +2（新增 `imiss.site`、`mytk.lol`；另刷新既有主站 `api.linktoagi.com`） |
| [别名表](../../../../relays/aliases.csv) | 4,341 | 4,341 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,346 | 29,346 | +0 个新键（3 域已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 275,492 | 275,491 | -1（既有主站 `api.linktoagi.com` 刷新 `47 → 46` 条） |
