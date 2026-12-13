# 2026-12-13：每日候选（PR #21）与社区 Issue #17–#20 逐站核验

本批次合并并核验 [PR #21](https://github.com/ruruamour/ai-relay-atlas/pull/21) 新增的 2 个每日候选域名（`logicbitapi.top`、`venustoria.com`），以及社区提交的 [Issue #17](https://github.com/ruruamour/ai-relay-atlas/issues/17)（`dunduntoken.com`）、[Issue #18](https://github.com/ruruamour/ai-relay-atlas/issues/18)（`coneverse.com` 改指 `infistar.cc`）与 [Issue #19](https://github.com/ruruamour/ai-relay-atlas/issues/19)/[Issue #20](https://github.com/ruruamour/ai-relay-atlas/issues/20)（`v1.apitokens.market`）。对各站公开页面、文档与只读公开接口完成核验，并在主表、别名表与全库报价中完成去重比对。最终新增 **3 家中转站**（`venustoria.com` 合入 **107 条**公开报价；`logicbitapi.top` 与 `v1.apitokens.market` 因 `tiered_expr` / 占位 `model_ratio=37.5` 暂记 `n_models=0`）、归并 **1 个既有重复站**（`coneverse.com → infistar.ai`，写入[审核过的映射](../../../../relays/reviewed-aliases.csv) 并净减重复报价 **215 条**），并复核更新既有站点 `dunduntoken.com`。未注册登录、未调用推理接口，也未引入任何密钥或个人联系方式。

## 核验明细

| 类型 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增中转站（[PR #21](https://github.com/ruruamour/ai-relay-atlas/pull/21)） | `logicbitapi.top` | `logicbitapi.top`（Logic Bit Api） | — | New-API（`/api/status`、`/api/pricing`） | 0 | 官网（`www.logicbitapi.top` 与 `api.logicbitapi.top` 首页均 301 跳转主域）、`/about`、`/docs`、`/v1/models`（401 鉴权）与公开 `/api/status`（`v1.0.0-rc.51-logicbit26`，`server_address=https://logicbitapi.top`，`api_info` 推荐主站并提供直连 `/v1` 线路 `https://api.logicbitapi.top`，`price=1`、`quota_display_type=CNY`，TLS 校验通过）确认主域与人民币 1:1 结算；公开 `/api/pricing` 含 33 模型（28 项 `tiered_expr` 含多段上下文及按时段表达式，6 项 `model_ratio` 为占位 `37.5`），为避免写入失真报价，本次主表记 `n_models=0` |
| 新增中转站（[PR #21](https://github.com/ruruamour/ai-relay-atlas/pull/21)） | `venustoria.com` | `venustoria.com`（Rui-AI） | `api.venustoria.com` | New-API（`/api/status`、`/api/pricing`） | 107 | 官网（`www.venustoria.com` 与 `docs.venustoria.com` TLS 握手异常）、`/docs/`（声明按 1:1 人民币额度口径计价）、`/v1/models`（401 鉴权）与公开 `/api/status`（`v1.0.0-rc.51`，`server_address=https://venustoria.com`，`api_info` 推荐直连专线 `https://api.venustoria.com/v1`，`price=1`、`usd_exchange_rate=1`，TLS 校验通过；`api.venustoria.com/v1/models` 401 鉴权）确认主域与调用主机；公开 `/api/pricing` 含 107 模型（无 `37.5` 占位，41 项 `tiered_expr` 首档与 `model_ratio`/`completion_ratio` 完全一致，含 25 项按次计费），采入全部 107 条报价 |
| 既有站点复核（[Issue #17](https://github.com/ruruamour/ai-relay-atlas/issues/17)） | `dunduntoken.com` | `dunduntoken.com`（DunDun · 吨吨） | — | New-API（`/api/status`、`/api/pricing`） | 0 | 站点已于 2026-12-08 批次入库，不重复建站。复测官网、`/zh-cn/pricing`、`/zh-cn/docs/quickstart` 与 `/api/status` 均 200（TLS 通过，`quota_display_type=CUSTOM`）；公开 `/api/pricing` 现含 141 模型（111 项 `tiered_expr`、140 项 `model_ratio` 占位 `37.5`），仍维持 `n_models=0` 并刷新探活状态 |
| 纠错归并（[Issue #18](https://github.com/ruruamour/ai-relay-atlas/issues/18)） | `coneverse.com` | `infistar.ai`（无限星河） | `www.infistar.ai` | New-API（`/api/status`、`/api/pricing`） | 0（沿用 `infistar.ai` 既有 216 条） | `coneverse.com`（含 `http://` 与 `www.`）均 301 重定向至 `https://infistar.cc/`；`coneverse.com` 与 `infistar.cc`（已作为 `infistar.ai` 镜像别名收录）及 `infistar.ai` 的 `/api/status` 共享 `system_name=无限星河`、`start_time=1797096821` 与 `usd_exchange_rate=6.692041`，实时 `/api/pricing`（211 模型）一致，主表既有报价高度重合（215/216，Jaccard 99.54%）。将 `coneverse.com` 归入 `infistar.ai` 别名并写入 `reviewed-aliases.csv`，清理重复 215 条报价并刷新 `infistar.ai` 探活 |
| 新增中转站（[Issue #19](https://github.com/ruruamour/ai-relay-atlas/issues/19)、[Issue #20](https://github.com/ruruamour/ai-relay-atlas/issues/20)） | `v1.apitokens.market` | `v1.apitokens.market`（APITokens Market） | — | New-API（`/api/status`、`/api/pricing`） | 0 | 官网（根域 `apitokens.market` 与 `www.apitokens.market` 无 DNS 解析）、GitHub 说明文档（由 `/api/status` 页脚指向）、`/v1/models`（401 鉴权）与公开 `/api/status`（`v1.0.0-rc.51`，`server_address=https://v1.apitokens.market`，`self_use_mode_enabled=false`，TLS 通过）确认主域为 `v1.apitokens.market`，提供 OpenAI 兼容多厂商接口（美元/USDT 计价，未附人民币汇率，`topup_cny_per_usd` 留空）；公开 `/api/pricing` 含 79 模型（公开 `group_ratio` 仅暴露 `default=0.35`，23 项 `tiered_expr` 与 `model_ratio` 不一致且 1 项占位 `37.5`），主表暂记 `n_models=0`（严格剔除 Issue 所附测试密钥与联系方式） |

[每日候选逐域核查记录](directory-review.jsonl)与[社区 Issue 核查记录](directory-review-issues.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,206 | 5,208 | +2（新增 3 家服务，归并 1 家重复服务 `coneverse.com → infistar.ai`） |
| [别名表](../../../../relays/aliases.csv) | 4,332 | 4,333 | +1（`coneverse.com → infistar.ai`，原 `h5.coneverse.com` 同步改指 `infistar.ai`） |
| [候选索引](../../candidate-index.jsonl) | 29,303 | 29,304 | +1 个新键（`v1.apitokens.market`；5 域已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 273,973 | 273,865 | -108（新增 `venustoria.com` +107 条，归并移除 `coneverse.com` 重复 215 条） |
