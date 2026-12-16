# 2026-12-16：每日候选（PR #25）与社区 Issue #24 逐站核验

本批次合并并核验 [PR #25](https://github.com/ruruamour/ai-relay-atlas/pull/25) 新增的每日候选记录（队列新增 15 条，含 14 个未核验域名及再次上榜的前期暂缓域名 `pingcode.ai`），以及社区提交的 [Issue #24](https://github.com/ruruamour/ai-relay-atlas/issues/24)（既有主站 `api.linktoagi.com` 报价刷新与 `gpt-6.3-astra` 补录）。对各站公开页面、文档与只读公开接口完成核验，并在主表、别名表与全库报价中完成去重比对。最终新增 **12 家中转站**（其中 **6 家**合入 **472 条**公开报价，另有 **6 家**因 `tiered_expr` / 占位 `model_ratio=37.5`、报价接口需登录或无标准公开 JSON 接口暂记 `n_models=0`）、归并 **1 个别名**（`pingcode.ai → picode.ai`，写入[审核过的映射](../../../../relays/reviewed-aliases.csv)）、暂缓 **2 个**域名（`hold`：`api.208314.xyz`、`tokenworks.dev`）、排除 **1 个**单厂商站点（`out-of-scope`：`www.codeilab.com`），并刷新既有站点 `api.linktoagi.com` 报价（`58 → 47` 行，含 `gpt-6.3-astra`，净变化 `-11`）。未注册登录、未调用推理接口，也未引入任何密钥或个人联系方式。

## 核验明细

### 一、每日候选（PR #25）

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增并采价 | `api.tdcqcx.cn` | `api.tdcqcx.cn`（九歌） | — | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 24 | `tdcqcx.cn`/`www.tdcqcx.cn` 不可连，`/v1/models`（401）与公开 `/api/v1/settings/public`（`site_name=九歌`）及 `/api/v1/model-plaza`（57 组含 43 个点卡 0 倍率组与 14 个按量/按次组，共 24 个唯一模型；仅含 0 倍率组的 `kimi-k3` 由去重自动标 `zero`）确认独立部署，采入 24 条报价 |
| 新增并采价 | `chaselux.com` | `chaselux.com`（追光API） | — | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 85 | 官网（`www.chaselux.com` 跳转主域）、`/docs`、`/pricing`、`/v1/models`（401）与公开 `/api/v1/settings/public`（`0.2.28`）及 `/api/v1/model-plaza`（29 组 85 模型）确认主域，采入 85 条报价 |
| 新增并采价 | `key.x-dun.com` | `key.x-dun.com`（x-盾中转站） | — | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 15 | 官网（`canonical=https://key.x-dun.com/`；`x-dun.com` 为博客）、`/docs`、`/pricing`、`/v1/models`（401）与公开 `/api/v1/settings/public`（`0.2.28`）及 `/api/v1/model-plaza`（5 组 15 模型）确认主域，采入 15 条报价 |
| 新增并采价 | `niceai.dev` | `niceai.dev`（NiceAI） | `api.niceai.dev` | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 61 | 官网（`www.` 与 `api.` 首页跳转主域）、`/llms.txt`、`/docs`、`/pricing`、`api.niceai.dev/v1/models`（401）与公开 `/api/v1/settings/public`（`0.2.28-niceai`，`api_base_url=https://api.niceai.dev`）及 `/api/v1/model-plaza`（61 个有效报价模型，另 13 项无单价跳过）确认主域与调用主机，采入 61 条报价 |
| 新增并采价 | `superai.sbs` | `superai.sbs`（SuperAI） | `api.superai.sbs` | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 97 | 官网（`canonical=https://superai.sbs/`）、`/docs`、`/pricing`、`api.superai.sbs/v1/models`（401）与公开 `/api/v1/settings/public`（`0.2.28`，`api_base_url=https://api.superai.sbs/v1`）及 `/api/v1/model-plaza`（97 个有效报价模型，`usd_to_cny_rate=7.2`）确认主域与调用主机；与 `ruishiglobal.com` 独立，采入 97 条报价与汇率 `7.2` |
| 新增并采价 | `zxj1api.com` | `zxj1api.com` | — | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 190 | 官网、`/docs`、`/pricing`、`/v1/models`（401）与公开 `/api/v1/settings/public`（`0.2.28`）及 `/api/v1/model-plaza`（3 组 190 模型）确认主域；单价体系与 `ikuncode.top`、`mgoole.com` 独立，采入 190 条报价 |
| 新增（`n_models=0`） | `agentgate.cc` | `agentgate.cc`（AgentGate） | — | New-API（`/api/status`、`/api/pricing`） | 0 | 官网（`www.` 跳转主域）、`/docs`、`/pricing`、`/v1/models`（401）与 `/api/status`（`agentgate-opt-20261215-rc3.11.29`，`price=7.3`）确认主域；公开 `/api/pricing` 含 39 模型（全为 `tiered_expr`、24 项 `37.5` 占位、25 项与首档系数不一致），暂记 `n_models=0` |
| 新增（`n_models=0`） | `aiwmh.com` | `aiwmh.com`（WAMO） | — | New-API（`/api/status`、`/api/pricing`） | 0 | 官网（`www.` 跳转主域）、`/docs`、`/pricing`、`/v1/models`（401）与 `/api/status`（`wamo-v0.34.66-dev+newapi.v1.0.0-rc.52`，`price=6.7203`）确认主域；公开 `/api/pricing` 含 104 模型（全为 `tiered_expr`、95 项 `37.5` 占位、64 项与首档系数不一致），暂记 `n_models=0` |
| 新增（`n_models=0`） | `ramofio.com` | `ramofio.com`（RamoFio） | — | New-API（`/api/status`、`/api/pricing`） | 0 | 官网、`/docs`、`/pricing`、`/v1/models`（401）与 `/api/status`（`quota_display_type=CNY`，`price=1`）确认主域；公开 `/api/pricing` 含 89 模型（65 项 `tiered_expr`、17 项 `37.5` 占位、32 项与首档系数不一致），暂记 `n_models=0` |
| 新增（`n_models=0`） | `www.yituohub.si` | `www.yituohub.si`（易拓AI） | — | New-API（`/api/status`） | 0 | 官网（说明提供 GPT、Claude 等服务）、`/v1/models`（401）与 `/api/status`（`v1.0.0-rc.40-yituo-ops-20261212-r1`，`server_address=https://www.yituohub.si`，`price=7.3`）确认主域；`/api/pricing` 返回 401 需登录查看，记 `n_models=0` |
| 新增（`n_models=0`） | `qcode.cc` | `qcode.cc`（QCode.cc） | `api.qcode.cc` | 自定义网关（`/llms.txt`、`/models`、`/v1/models`） | 0 | 官网（`www.` 跳转主域）、`/llms.txt`、`/models` 与 `docs.qcode.cc` 确认多厂商按 token 计费服务，并列示 `api.qcode.cc`/`asia.qcode.cc`/`us.qcode.cc`（`/v1/models` 均 401）；无标准公开报价 JSON，记 `n_models=0` |
| 新增 + 别名归并 | `pingcode.ai` | `picode.ai`（PiCode AI） | `api.picode.ai` | 自定义网关（`/llms.txt`、`/pricing`、`/v1/models`） | 0 | `pingcode.ai`（2026-12-06 曾因 403 暂缓）2026-12-16 恢复 200 且页面 `canonical` 全部指向 `https://picode.ai/`；`/llms.txt`、`/docs`、`/pricing`（Claude/GPT/Gemini）与 `api.picode.ai/v1/models`（401）确认主域 `picode.ai`，`pingcode.ai` 记入 `reviewed-aliases.csv` |
| 暂缓（`hold`） | `api.208314.xyz` | — | — | Sub2API（`/api/v1/settings/public`） | 0 | 首页、`208314.xyz` 与 `/api/v1/settings/public`（`0.2.29`）仅给出通用接入入口说明，`/api/v1/model-plaza` `groups` 为空，未在站方公开页面披露具体上游厂商或模型定价 |
| 暂缓（`hold`） | `tokenworks.dev` | — | — | — | 0 | 根域有 DNS 解析但 HTTPS/HTTP 访问均出现 `SSLEOFError` 或超时（`www.`/`api.` 无解析），无法核验 |
| 排除（`out-of-scope`） | `www.codeilab.com` | — | — | 自定义网关（`/llms.txt`、`/pricing`） | 0 | `/llms.txt` 明确声明 `"It serves GPT models only"` 且 `/pricing` 仅含 GPT/Codex 模型，属单厂商服务，不纳入多厂商中转站主表 |

### 二、社区 Issue #24

| 类型 | 域名 | 主表主域 | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---:|---|
| 既有站点刷新（[Issue #24](https://github.com/ruruamour/ai-relay-atlas/issues/24)） | `api.linktoagi.com` | `api.linktoagi.com`（LinkAGI） | New-API（`/api/status`、`/api/pricing`） | 47（原 58，净减 11） | 不重复建站；重新采集公开 `/api/status`（`v1.0.0-rc.21-registration-20261216`，`quota_display_type=CNY`、`price=1`）与 `/api/pricing`（47 模型），全量替换 2026-11-19 旧报价并写入 `2026-12` 价格变更历史（+38 条 diff）。`gpt-6.3-astra` 已入库（接口当前返回 `model_ratio=4` 与 `billing_expr` 首档 `p*8+c*40+cr*0.4` 一致，在 `Codex \| Sale号池 0.08` 下按 CNY 1:1 记 `0.64 / 3.2 / 0.032`，较 Issue 附带 2026-12-15 表格 `0.32/0.016/1.60` 上调一倍）；`len>=272000` 超长文分档暂未拆行，5 项 `37.5` 占位模型由 `dedupe` 自动标为 `default` |

[每日候选逐域核查记录](directory-review.jsonl)与[社区 Issue 核查记录](directory-review-issues.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,217 | 5,229 | +12（新增 12 家服务，其中 6 家含公开报价；另刷新既有站点 `api.linktoagi.com`） |
| [别名表](../../../../relays/aliases.csv) | 4,333 | 4,334 | +1（`pingcode.ai → picode.ai`） |
| [候选索引](../../candidate-index.jsonl) | 29,327 | 29,328 | +1 个新键（`picode.ai`；另有 15 域已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 274,231 | 274,692 | +461（新增 6 站 +472 条，既有站点 `api.linktoagi.com` 刷新净减 11 条） |
