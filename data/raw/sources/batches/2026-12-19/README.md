# 2026-12-19：每日候选（PR #29）逐站核验

本批次合并并核验 [PR #29](https://github.com/ruruamour/ai-relay-atlas/pull/29) 新增的 **3 个**每日候选域名：`lanoapi.xyz`、`www.bullmodel.com` 与 `xmarch.xyz`。对站方公开页面、文档与只读公开接口完成核验，并在主表、别名表与全库报价中完成去重比对。最终新增 **3 家中转站**（其中 `lanoapi.xyz` 采入 **73 条**公开报价，`xmarch.xyz` 采入 **156 条**公开报价，`www.bullmodel.com` 因 `/api/pricing` 返回 403 不可公开拉取而记 `n_models=0`），累计新增报价 **229 条**。未注册登录、未调用推理接口，也未引入任何密钥或个人联系方式。

## 核验明细

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增并采价 | `lanoapi.xyz` | `lanoapi.xyz`（Lano API） | `api.lanoapi.xyz` | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 73 | 官网（`www.lanoapi.xyz` 与 `api.lanoapi.xyz` 亦同站返回 200，TLS 校验通过）、`/docs`、`/pricing`、`api.lanoapi.xyz/v1/models`（401 `API_KEY_REQUIRED`）与公开 `/api/v1/settings/public`（`0.2.30`，`site_name=Lano API`，`api_base_url=https://api.lanoapi.xyz`）及 `/api/v1/model-plaza`（28 组覆盖 OpenAI/Anthropic/Gemini/DeepSeek/Grok/MiniMax，73 个有价模型，另 25 项无单价跳过）确认规范主域与调用主机；与库内既有站点无重名或部署重叠，采入 73 条报价 |
| 新增（`n_models=0`） | `www.bullmodel.com` | `www.bullmodel.com`（BullModel） | `api.bullmodel.com` | New-API/One-API（`/api/status`） | 0 | 官网（`canonical=https://www.bullmodel.com/`，`bullmodel.com` 与 `api.bullmodel.com` 首页均跳转主域，TLS 校验通过）、`/docs/`（明确以 OpenAI/Anthropic 兼容协议提供多厂商聚合服务，官方接入域名 `https://api.bullmodel.com`）、`/models/`、`api.bullmodel.com/v1/models`（401 `Invalid token`）与公开 `/api/status`（`v1.0.0-rc.52-hardened`，`server_address=https://www.bullmodel.com`，`quota_display_type=USD`，`$1` 美元起充按实时汇率折算，主表不填固定人民币汇率）确认主域与调用主机；`/api/pricing` 返回 403（`/models/` 使用自定义静态清单），记 `n_models=0` |
| 新增并采价 | `xmarch.xyz` | `xmarch.xyz` | — | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 156 | 官网（`www.xmarch.xyz` 与 `api.xmarch.xyz` TLS 握手异常）、`/docs`、`/pricing`、`/v1/models`（401 `API_KEY_REQUIRED`）与公开 `/api/v1/settings/public`（`0.2.30-OL.1.1`，`site_name=xmarch.xyz`，`api_base_url=https://xmarch.xyz`，TLS 校验通过）及 `/api/v1/model-plaza`（20 组覆盖 OpenAI/Anthropic/Gemini/DeepSeek/Grok/Kimi/智谱，156 个有价模型，另 23 项无单价跳过）确认规范主域为 `xmarch.xyz`；与库内既有站点无重名或部署重叠，采入 156 条报价 |

[逐域核查记录](directory-review.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,231 | 5,234 | +3（新增 `lanoapi.xyz`、`www.bullmodel.com`、`xmarch.xyz`） |
| [别名表](../../../../relays/aliases.csv) | 4,335 | 4,335 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,334 | 29,334 | +0 个新键（3 域已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 274,891 | 275,120 | +229（`lanoapi.xyz` +73 条，`xmarch.xyz` +156 条） |

## 补充核验与人工标注（2026-12-19）

同日另对 8 个公开接口已核实的服务域名完成补录、迁址归并、新旧部署拆分与人工标注（详见[补充核查记录](directory-review-supplement.jsonl)）：

| 结论 | 域名 | 主表主域 | 系统 / 接口 | 报价行数 | 说明 |
|---|---|---|---|---:|---|
| 迁址归并并刷新报价 + 人工标注 | `a6api.cc` | `a6api.cc`（A6api-Token聚合站） | New-API（`/api/status`、`/api/pricing`） | 199（原 `a6api.com` 167） | 主域由 `a6api.com`（现为脚本跳转页）迁至 `a6api.cc`；`a6api.com`、`a6api666.top`、`cf.a6api.net`、`media.a6api.net` 等 8 域名归入别名；标注 `聚合站`（30% 抽水、匿名卷死、选择性执法）与 `掺水`（劣币驱逐良币市场，掺水造假严重） |
| 新增并人工标注 | `aittbb.com` | `aittbb.com`（淘淘AI） | New-API（`/api/status`、`/api/market/groups`） | 0 | 公开 `/api/pricing` 140 模型中 127 项为占位 `model_ratio=37.5` 且 `quota_display_type=CUSTOM`，暂记 `n_models=0`；`www.aittbb.com` 归入别名；标注 `聚合站`（平台抽水比例 30%） |
| 迁址归并并拆分 | `api.x6m6x.com` | `api.x6m6x.com`（SwiftAPI） | Sub2API（`/api/v1/settings/public`） | 0 | 自原 `us-api.x5m5x.com` 迁至 Sub2API 新主域 `api.x6m6x.com`（`us-api`/`api`/`cf-api`/`hk-api`/`vip.x5m5x.com` 归入别名）；未开 `/api/v1/model-plaza` |
| 拆分独立并刷新报价 | `new.x5m5x.com` | `new.x5m5x.com` | New-API（`/api/status`、`/api/pricing`） | 46（原归入 `us-api.x5m5x.com` 44） | 与 Sub2API 主站 `api.x6m6x.com` 为独立旧部署，已写入 `split.txt` 防重建误合并 |
| 新增（`n_models=0`） | `api.bujiabanai.cc` | `api.bujiabanai.cc` | Sub2API（`/api/v1/settings/public`） | 0 | `direct.bujiabanai.cc` 归入别名；未开 `/api/v1/model-plaza` |
| 新增（`n_models=0`） | `api.aijws.com` | `api.aijws.com`（我的贾维斯） | Sub2API（`/api/v1/settings/public`） | 0 | 首页与 `/api/v1/model-plaza` 返回 403（Cloudflare 质询），`/api/v1/settings/public` 200 且 `/v1/models` 401 确认服务 |
| 新增（`n_models=0`） | `api.zcapi.xyz` | `api.zcapi.xyz`（zc-api） | New-API/One-API（`/api/status`） | 0 | `zcapi.xyz` 归入别名；`/api/pricing` 返回 401 需登录访问 |
| 新增并采价 | `router.yy2img.ai` | `router.yy2img.ai`（YY2IMG） | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 178 | 根域 `yy2img.ai` 返回 502，子域 `router.yy2img.ai` 22 组 178 个有价模型正常公开 |

### 补充批次的净变化

| 表 | 补充前 | 补充后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,234 | 5,240 | +6（新增 5 站，迁址 1 站，拆分 +1 站） |
| [别名表](../../../../relays/aliases.csv) | 4,335 | 4,341 | +6（新增 8 别名，移除拆分的 `new.x5m5x.com`/`us-new.x5m5x.com` 2 条） |
| [候选索引](../../candidate-index.jsonl) | 29,334 | 29,341 | +7 个新键 |
| [报价表](../../../../relays/relay-models.csv) | 275,120 | 275,332 | +212（`a6api.cc` +32、`new.x5m5x.com` +2、`router.yy2img.ai` +178） |
| [人工标注](../../../../relays/annotations.csv) | 6 | 9 | +3（`a6api.cc` 2 条、`aittbb.com` 1 条） |
