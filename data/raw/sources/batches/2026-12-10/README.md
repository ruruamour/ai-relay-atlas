# 2026-12-10：每日候选（PR #11）逐站核验

本批次合并并核验 [PR #11](https://github.com/ruruamour/ai-relay-atlas/pull/11) 新增的 2 个每日候选域名（`laomiaoai.com`、`yanzhouapi.com`；当日无打开 Issue）。对两站公开页面、文档与公开接口完成只读核验，并在主表、别名表与全库报价集合中完成去重比对。最终新增 **2 家中转站**（其中 **1 家**合入 **12 条**公开报价，无新增别名）。未注册登录、未调用推理接口，也未引入任何密钥或联系方式。

## 核验明细

| 类型 | 域名 | 主表主域 | 调用主机（如有） | 系统 / 接口 | 报价行数 | 站方依据 |
|---|---|---|---|---|---:|---|
| 新增中转站（[PR #11](https://github.com/ruruamour/ai-relay-atlas/pull/11)） | `laomiaoai.com` | `laomiaoai.com`（老喵AI） | — | New-API（`/api/status`、`/api/pricing`） | 0 | 官网（`www.laomiaoai.com` 重定向至 `laomiaoai.com`，`api.laomiaoai.com` 同站镜像）、`/about`、`/faq`、`https://docs.laomiaoai.com/zh/` 与 `/api/status`（`server_address=https://laomiaoai.com`、`api_info=https://laomiaoai.com`、TLS 校验通过）确认主域与调用主机均为 `laomiaoai.com`，提供 OpenAI/Anthropic/Gemini 三协议多厂商中转，按人民币 `¥1=$1` 计价结算，与库内既有站点无重叠；公开 `/api/pricing` 含 66 模型，其中 55 项采用 `billing_mode=tiered_expr`、57 项 `model_ratio` 为统一占位值 `37.5`，为避免写入失真报价，本次主表记 `n_models=0` |
| 新增中转站（[PR #11](https://github.com/ruruamour/ai-relay-atlas/pull/11)） | `yanzhouapi.com` | `yanzhouapi.com`（砚舟API） | — | New-API（`/api/status`、`/api/pricing`、`/api/notice`） | 12 | 官网（`www.yanzhouapi.com` 重定向至 `yanzhouapi.com`；`api.yanzhouapi.com` 与 `docs.yanzhouapi.com` TLS 握手异常）、`/pricing`、`/docs` 与 `/api/status`（`v0.9.8`，`server_address=https://yanzhouapi.com`、`api_info=https://yanzhouapi.com`、`price=1`，TLS 校验通过）确认主域与调用主机均为 `yanzhouapi.com`，提供 OpenAI/Anthropic/Gemini 三协议中转，官网 `/pricing` 明确声明 `充值 1 元 = $1 额度`；公开 `/api/pricing` 的 12 模型虽标注 `billing_mode=tiered_expr`，但均为单档表达式且 `model_ratio`/`completion_ratio` 与官网价格页完全一致，按此采入全部 12 条报价；与库内「云舟API」（`yzapi.dev`、`www.yunzhouapi.com`、`cli.999554.xyz`）品牌及部署独立 |

[逐域核查记录](directory-review.jsonl)保存全部公开页面链接、状态码与核验摘要。

## 本批次的净变化

| 表 | 批次前 | 批次后 | 净增 |
|---|---:|---:|---:|
| [中转站主表](../../../../relays/relays.csv) | 5,198 | 5,200 | +2 家服务（1 家含 12 条公开报价，1 家 `n_models=0`） |
| [别名表](../../../../relays/aliases.csv) | 4,332 | 4,332 | +0 |
| [候选索引](../../candidate-index.jsonl) | 29,295 | 29,295 | +0 个新键（2 域已补录 `directory-review`） |
| [报价表](../../../../relays/relay-models.csv) | 273,936 | 273,948 | +12 条报价 |
