# 2026-12-27：每日候选（PR #44）与社区 Issue #45/#46 核验

本批次合并并核查 [PR #44](https://github.com/ruruamour/ai-relay-atlas/pull/44) 新增的每日候选队列来源记录（既有主站 `martllm.com` 的补充目录出处），并核验社区提交的 [Issue #46](https://github.com/ruruamour/ai-relay-atlas/issues/46)（既有主站 `api.wopally.cn` 报价刷新）与 [Issue #45](https://github.com/ruruamour/ai-relay-atlas/issues/45)（`icodeeasy.ai` 及同站别名 `icodeeasy.cc`、`jp.icodeeasy.cc`）。对各站公开页面、文档与只读公开接口完成核验，并在主表、别名表、店铺表与全库报价中完成去重比对。最终新增 **1 家中转站**（`icodeeasy.ai` 按已核实但未采集报价路径记 `n_models=0`，归并 **2 个同站别名** `icodeeasy.cc`、`jp.icodeeasy.cc` 写入[审核过的映射](../../../../relays/reviewed-aliases.csv)），并刷新既有主站 `api.wopally.cn` 的公开模型广场报价（`83 → 51` 条，净变化 `-32` 条）。未注册登录、未调用推理接口、未点击支付/推广链接、未绕过拦截页，也未引入任何密钥或个人联系方式。

另复核社区待审 [Issue #35](https://github.com/ruruamour/ai-relay-atlas/issues/35)（`wzyp.cn/shop/SB9T68JP` AI账号乐园）与 [Issue #31](https://github.com/ruruamour/ai-relay-atlas/issues/31)（`wzyp.cn/shop/qyqy` 球音AI）：两处 `wzyp.cn` 页面只读访问仍返回含 `captchaType="esa"` 的前端 Vue SPA 空壳，且自回复 `hold` 说明所需结构化公开依据以来均暂无提交方新回复，本次维持 `hold` 开启状态，不做重复改动。

## 核验明细

### 一、每日候选（PR #44）

- [PR #44](https://github.com/ruruamour/ai-relay-atlas/pull/44) 为 `daily-candidates.jsonl` 新增 1 条来源记录：`martllm.com`（来源 `apizhongzhuanzhan.com`，`first_seen=2026-12-26`）。
- `martllm.com` 已于 [2026-12-06 批次](../2026-12-06/README.md)完成核验并入库（主表已记录规范主域 `martllm.com`、调用主机 `api.martllm.com` 与 `n_models=0`）。`2026-12-27` 复查其首页（`200`）及标准中转接口仍未变动，运行 `tools/discover/prereview_candidates.py` 检出待核验新域名为 **0**，无需重复建站或改写主表。

### 二、社区 Issue #46、#45

| 结论 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 刷新报价（[Issue #46](https://github.com/ruruamour/ai-relay-atlas/issues/46)） | `api.wopally.cn` | `api.wopally.cn`（wopally） | — | Sub2API（`/api/v1/settings/public`、`/api/v1/model-plaza`） | 51（原 83） | 既有 `veridrop` 主站；官网（`api.wopally.cn` 200，TLS 校验通过；companion 平台 `wopally.cn` 亦指向 `api.wopally.cn`）、`/model-plaza`、`/help/` 与 `/v1/models`（401 `API_KEY_REQUIRED`）确认主域与接口主机为 `api.wopally.cn`；只读核验 `/api/v1/settings/public`（`0.2.32-wopally-img4k012-20261226`）与 `/api/v1/model-plaza`（15 组 112 项配置），通过 `scan.py` 刷新采入 51 条唯一模型公开报价（48 条 token 计价 + 3 条 `grok-imagine-image` 按次计价；7 项仅分档 `intervals` 的生图模型跳过）；站内采用卡密兑换且未公开固定人民币汇率，故 `topup_cny_per_usd` 留空；所附 Veridrop 外链直访返回 403 Cloudflare 拦截页，按不绕过拦截页原则未采入评分（严格剔除联系方式） |
| 新增并归并别名（[Issue #45](https://github.com/ruruamour/ai-relay-atlas/issues/45)） | `icodeeasy.ai` | `icodeeasy.ai`（I Code Easy (ICE)） | `api.icodeeasy.ai` | 自定义网关（`/api/public/model-pricing`） | 0 | 官网（`icodeeasy.ai` 200，TLS 校验通过；`www.icodeeasy.ai`、`icodeeasy.cc` 与 `www.icodeeasy.cc` 均跳转至 `https://icodeeasy.ai/`）、`/docs/`（明确默认接入域名 `https://api.icodeeasy.ai`，备用 `jp`/`us`/`sg.icodeeasy.ai`）、`/pricing/`、`/models/gpt-6-1-sol/` 与 `api.icodeeasy.ai/v1/models`（200，133 模型）确认规范主域为 `icodeeasy.ai`、调用主机为 `api.icodeeasy.ai`；旧域 `icodeeasy.cc` 与既有关联候选 `jp.icodeeasy.cc`（`/v1/models` 与 `api.icodeeasy.ai` 完全一致）均作为同站别名写入 `reviewed-aliases.csv`。标准接口 `/api/status`、`/api/pricing`、`/api/v1/settings/public`、`/api/v1/model-plaza` 与 `/api/provider/pricing` 均返回 404；公开 `/api/public/model-pricing` 为自定义人民币报价 JSON（含 28 项文本/生图、141 项按秒视频及语音/3D 报价，部分项无 `model_id` 且含峰时倍率与 500K 长输入分档），按[贡献指南](../../../../../CONTRIBUTING.md#metadata-only)已核实但未采集报价路径记 `n_models=0` |

[社区 Issue 核查记录](directory-review-issues.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,250 | 5,251 | +1（新增 `icodeeasy.ai`；另刷新既有主站 `api.wopally.cn`） |
| [别名表](../../../../relays/aliases.csv) | 4,344 | 4,346 | +2（`icodeeasy.cc → icodeeasy.ai`、`jp.icodeeasy.cc → icodeeasy.ai`） |
| [候选索引](../../candidate-index.jsonl) | 29,354 | 29,355 | +1 个新键（`icodeeasy.ai`；另为 `api.wopally.cn` 补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 276,711 | 276,679 | -32（刷新既有主站 `api.wopally.cn`：`83 → 51` 条） |
