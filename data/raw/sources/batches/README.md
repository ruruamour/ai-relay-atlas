# 证据批次

- [2027-01-02 社区 Issue #62（dodocode.top DODO Code）、Issue #63（链动小铺·商家6053）与待审 #31/#35/#48/#52/#55/#59 核验](2027-01-02/README.md) — 核验社区 Issue #62（新增 `dodocode.top` DODO Code，Sub2API `0.2.34` `/api/v1/settings/public` 与 `/api/v1/model-plaza` 采入 `DD029-国模官key（企业专用）` 分组 15 条按 Token 计价模型报价，未公开充值汇率故 `topup_cny_per_usd` 留空）；主表 +1，报价 +15 条，候选索引 +1。另核验发卡店铺 Issue #63（`wzyp.cn/shop/5GYJ0JZ9` 链动小铺·商家6053，页面仅返回 SPA 空壳，直读 `shopApi` 返回 200 但属于单店 SaaS 后端未接入 `normalize_shops.py`）记为 `hold`，其余 6 项既有 `hold` 发卡店铺 Issue（#31/#35/#48/#52/#55/#59）无新补充评论，维持原判。
- [2027-01-01 社区 Issue #61（llapi.org 灵链云）与待审 #31/#35/#48/#52/#55/#59 核验](2027-01-01/README.md) — 核验社区 Issue #61（新增 `llapi.org` 灵链云API，Sub2API `2.32.2.1` `/api/v1/settings/public` 与 `guide.llapi.org/model-pricing` 核实充值额度 1:1 显示为美元，记 `topup_cny_per_usd=1` 与 `n_models=0`，归并同站别名 `www.llapi.org` 至 `reviewed-aliases.csv`）；主表 +1，别名 +1，候选索引 +1。其余 6 项既有 `hold` 发卡店铺 Issue（#31/#35/#48/#52/#55/#59）无新补充评论，维持原判。
- [2026-12-30 社区 Issue #58/#54/#55/#59 与待审 #31/#35/#48/#52 核验](2026-12-30/README.md) — 核验社区 Issue #58（新增 `tokenlynk.online` 飞梁API，采入 `/api/v1/model-plaza` 60 条公开报价，归并 `www.tokenlynk.online` 与 `api.tokenlynk.online` 至 `reviewed-aliases.csv`，并保留不面向中国大陆境内用户提供服务的地区限制备注）、Issue #54（复核既有主站 `picode.ai`，刷新探活与 `__NUXT_DATA__` `tiered_expr` 说明并维持 `n_models=0`）；主表 +1，别名 +2，报价 +60 条，候选索引 +2。另核验发卡店铺 Issue #55（`www.16688.com.cn/shop/S833876` 数卡星球）与 Issue #59（`wzyp.cn/shop/aoqrl3yd` & `www.16688.com.cn/shop/S903282` AI低价源头，页面均仅返回 SPA 空壳且未在受支持聚合原始来源出现）记为 `hold`，其余既有 `hold` Issue（#31/#35/#48/#52）维持原判。
- [2026-12-29 每日候选（PR #51）与社区 Issue #53/#48/#52/#31/#35 核验](2026-12-29/README.md) — 合并并核验 PR #51 新增每日候选 `lifeup.top`（核实主域 `lifeup.top` 与调用主机 `api.lifeup.top`，因 56 项 token 模型全为 `tiered_expr` + `37.5` 且汇率待明确记 `n_models=0`）与 `openai-next.com`（Vectrust，核实主站 `openai-next.com`、按量通道 `api.openai-next.com` 与美国节点 `us.api.openai-next.com`，归并 3 条别名写入 `reviewed-aliases.csv`，采入 457 条公开报价与汇率 `5`），以及社区 Issue #53（新增 `moyunai.net` 魔云 MOYUN AI，记 `topup_cny_per_usd=7.2`，因全部 68 项采用 `tiered_expr` 且 63 项占位 `37.5` 记 `n_models=0`）；主表 +3，别名 +3，报价 +457 条，候选索引 +1。另核验发卡店铺 Issue #52（`wzyp.cn/shop/QQQQ`「球音AI·低价源头」，与 #31 同店，直读 `shopApi` 返回 200 但属于单店 SaaS 后端未接入 `normalize_shops.py`）与复核 Issue #48（`wishtoapp.com/shop/api/market/catalog` 返回 200 共 1,230 条结构化商品，待维护者评估新数据源适配），并与 #31/#35 一同记/维持 `hold`。
- [2026-12-28 每日候选（PR #47）与社区 Issue #49/#48/#31/#35 核验](2026-12-28/README.md) — 合并并核验 PR #47 新增每日候选 `anyapi.uk`（确认其为 **Anyapi.vip** 规范主域 `www.anyapi.vip` 备用路线并归并别名 `anyapi.uk`、`anyapi.vip` 写入 `reviewed-aliases.csv`，采入 283 条公开报价与汇率 `6.69152`），以及社区 Issue #49（新增 `tommyapi.com`，按 `/api/status` `price=1` 与 `/catalog.json` 人民币单价交叉核对采入 166 条公开报价与汇率 `1`）；主表 +2，别名 +2，报价 +449 条，候选索引 +3。另核验发卡店铺 Issue #48（`wishtoapp.com/shop/` 自建聚合门户，尚未进入 `normalize_shops.py` 受支持原始来源）并复核 Issue #31（`2026-12-27` 更新为 `wzyp.cn/shop/QQQQ`「球音AI·低价源头」，直读仍返回 `esa` SPA 壳）与 Issue #35（`wzyp.cn/shop/SB9T68JP` 无新回复），三项发卡店铺 Issue 均记/维持 `hold`。
- [2026-12-27 每日候选（PR #44）与社区 Issue #45/#46 核验](2026-12-27/README.md) — 合并 PR #44（`martllm.com` 重复目录出处，待核验新域 0），核验社区 Issue #46（既有主站 `api.wopally.cn` 刷新 `/api/v1/model-plaza` 51 条唯一模型报价，`83 → 51`）与 Issue #45（新增 `icodeeasy.ai`，调用主机 `api.icodeeasy.ai`，自定义 `/api/public/model-pricing` 暂记 `n_models=0`，归并别名 `icodeeasy.cc` 与 `jp.icodeeasy.cc`）；主表 +1，别名 +2，报价 -32 条，候选索引 +1。另复核 Issue #35、#31（`wzyp.cn` 仍返回 `esa` SPA 壳且无提交方新回复），维持 `hold`。
- [2026-12-26 每日候选（PR #41）与社区 Issue #42/#43 核验](2026-12-26/README.md) — 合并并核验 PR #41 新增每日候选 `aihuber.xyz`（采入 283 条报价与汇率 `6.69152`），以及社区 Issue #43（既有主站 `www.cscxigua.com` 补采 `/api/v1/model-plaza` 278 条报价）与 Issue #42（新增 `sub2api.wishtoapp.com`，采入 289 条报价与汇率 `1`）；主表 +2，报价 +850 条，候选索引 +1。另复核 Issue #35、#31（`wzyp.cn` 仍返回 `esa` SPA 壳且无提交方新回复），维持 `hold`。
- [2026-12-24 每日候选（PR #39）逐站核验](2026-12-24/README.md) — 合并并核验 PR #39 新增的 3 个每日候选域名（`88api.net` 归并入既有主站 `88api.ai` 写入 `reviewed-aliases.csv` 并保留既有 109 条报价；新增 `api.fengying.xin` 采入 60 条报价与汇率 `6.7087` 并归并加速入口 `api.fy-meow.com`；新增 `kejicode.com` 采入 123 条报价与汇率 `1`）；主表 +2，别名 +2，报价 +183 条。另确认 Issue #35、#31 暂无提交方新回复，维持 `hold`。
- [2026-12-23 每日候选（PR #36）与社区 Issue #35/#37/#38 核验](2026-12-23/README.md) — 合并并核验 PR #36 新增每日候选（`flashrouter.one` 归并入既有主站 `vphone.aifamily.vip` 并写入 `reviewed-aliases.csv`、刷新 124 条报价；`token.3dpclub.com` 重复出处不建站）及社区 Issue #38（`pickleportapi.com` 静态登记，`n_models=0`）、Issue #37（`vooqi.xyz` 采入 `/api/v1/model-plaza` 63 条报价）与 Issue #35（`wzyp.cn/shop/SB9T68JP` 已在库内且直读受 `esa` SPA 壳限制，记 `hold`）；主表 +2，别名 +1，报价 +187 条，候选索引 +2。另确认 Issue #31 暂无提交方新回复，维持 `hold`。
- [2026-12-22 每日候选（PR #34）与社区 Issue #33 核验](2026-12-22/README.md) — 合并并核验 PR #34 新增的 2 个每日候选域名（`imiss.site`、`mytk.lol`）及社区 Issue #33（既有主站 `api.linktoagi.com` 报价刷新）：新增 2 站（均因占位 `model_ratio=37.5` / `billing_expr` 或自定义 `billing_display` 记 `n_models=0`），刷新 `api.linktoagi.com`（`47 → 46` 行，核对 `Codex | Sale号池 0.08→0.10` 与 `Codex | Plus号池 0.15→0.16`）；主表 +2，报价 -1 条。另确认 Issue #31 暂无提交方新回复，维持 `hold`。
- [2026-12-21 每日候选（PR #32）逐站核验](2026-12-21/README.md) — 合并并核验 PR #32 新增的 2 个每日候选域名（`codecc.cc`、`imixai.xyz`）：新增 2 站（`codecc.cc` 采入 63 条报价，`imixai.xyz` 采入 97 条报价）；主表 +2，报价 +160 条。另确认 Issue #31 暂无提交方新回复，维持 `hold`。
- [2026-12-20 每日候选（PR #30）与社区 Issue #31 核验](2026-12-20/README.md) — 合并 PR #30（`niceai.dev` 重复线索，已在 `2026-12-16` 收录，待核验新域 0）；核验 Issue #31 发卡店铺线索 `wzyp.cn/shop/qyqy`，因前端页受阿里云 ESA `http_bot_simple` 拦截（403）且缺少受支持原始店铺来源与逐项商品明细，记 `hold` 待补充公开依据；主表 +0，报价 +0，候选索引 +1。
- [2026-12-19 每日候选（PR #29）与补充核验](2026-12-19/README.md) — 核验 PR #29 每日候选 3 域（主表 +3，报价 +229），并补充核验 8 域（`a6api.cc` 迁址并标注 `聚合站`/`掺水`、`aittbb.com` 标注 `聚合站`、`api.x6m6x.com`/`new.x5m5x.com` 迁址拆分、新增 `api.bujiabanai.cc`/`api.aijws.com`/`api.zcapi.xyz`/`router.yy2img.ai`）；当日累计主表 +9，别名 +6，报价 +441 条，标注 +3。
- [2026-12-18 每日候选（PR #27）逐站核验](2026-12-18/README.md) — 核验 PR #27 新增的 2 个每日候选域名（`8xh.pro`、`tokcoding.cc`）：归并 1 别名（`8xh.pro → ai.wfpromax.xyz`，刷新 73 条报价）、新增 1 站（`tokcoding.cc`，采入 63 条报价）；主表 +1，别名 +1，报价 +136 条。
- [2026-12-17 每日候选（PR #26）逐站核验](2026-12-17/README.md) — 核验 PR #26 新增的 1 个每日候选域名（`www.apaiai.com`）：新增 1 站（艾派API），采入 63 条公开报价；主表 +1，报价 +63 条。
- [2026-12-16 每日候选（PR #25）与社区 Issue #24 逐站核验](2026-12-16/README.md) — 核验 PR #25 每日候选（14 新域 + `pingcode.ai` 复核）与 Issue #24（`api.linktoagi.com` 报价刷新）：新增 12 站（6 站含 472 条公开报价，6 站 `n_models=0`）、归并 1 别名（`pingcode.ai → picode.ai`）、暂缓 2 域、排除单厂商 1 域，刷新 `api.linktoagi.com`（58 → 47 行，含 `gpt-6.3-astra`）；主表 +12，别名 +1，报价净增 +461 条。
- [2026-12-15 每日候选（PR #23）逐站核验](2026-12-15/README.md) — 核验 PR #23 新增的 1 个每日候选域名（`api.star-mc.top`）：新增 1 站（Sub2API/TokenRouter `/api/pricing` 暂不适配扫描器，记 `n_models=0`）；主表 +1，报价 +0 条。
- [2026-12-14 每日候选（PR #22）逐站核验](2026-12-14/README.md) — 核验 PR #22 新增的 8 个每日候选域名（`brocod.ing`、`impact-relay.com`、`interflow.lumemodo.com`、`menghuan.si`、`t7api.com`、`token.3dpclub.com`、`totoapi.cc`、`www.gptapis.xyz`）：新增 8 站（其中 6 站共合入 366 条公开报价，`interflow.lumemodo.com` 与 `token.3dpclub.com` 暂记 `n_models=0`）；主表 +8，报价 +366 条。
- [2026-12-13 每日候选（PR #21）与社区 Issue #17–#20 核验](2026-12-13/README.md) — 核验 PR #21 新增的 `logicbitapi.top`、`venustoria.com` 与社区 Issue #17（`dunduntoken.com` 复核）、Issue #18（`coneverse.com → infistar.ai` 归并）、Issue #19/#20（`v1.apitokens.market`）：新增 3 站（`venustoria.com` 合入 107 条公开报价，其余 2 站 `n_models=0`）、归并既有重复站 1 家（清理重复 215 条报价）；主表净增 +2，别名 +1，报价净变化 -108 条。
- [2026-12-12 每日候选（PR #15）与社区 Issue #16 核验](2026-12-12/README.md) — 核验 PR #15 新增的 `byterill.com`、`maodouapi.cc` 与社区 Issue #16（`www.cscxigua.com`）：新增 3 站（均因 `tiered_expr` / 占位 `model_ratio=37.5` 或自定义目录接口暂记 `n_models=0`）；主表 +3，报价 +0 条。
- [2026-12-11 每日候选（PR #13）与社区 Issue #12/#14 核验](2026-12-11/README.md) — 核验 PR #13 新增的 `ainb.plus` 与社区 Issue #12（`api.cingsi.xyz`）、Issue #14（`www.litehub.cc`）：新增 3 站（`api.cingsi.xyz` 合入 25 条公开报价，`ainb.plus` 与 `www.litehub.cc` 因 `tiered_expr` 暂记 `n_models=0`）；主表 +3，报价 +25 条。
- [2026-12-10 每日候选（PR #11）逐站核验](2026-12-10/README.md) — 核验 PR #11 新增的 2 域：新增 `yanzhouapi.com`（含 12 条公开报价）与 `laomiaoai.com`（`tiered_expr` 暂不采集报价、`n_models=0`）；主表 +2，报价 +12 条。
- [2026-12-09 每日候选（PR #10）逐站核验](2026-12-09/README.md) — 核验 PR #10 新增的 3 域：新增 `yzapi.dev`（含 106 条公开报价）与 `hajimi.men`（`tiered_expr` 暂不采集报价、`n_models=0`），并将 `555aiapi.com` 归入既有主站 `555codex.xyz` 别名；主表 +2，别名 +1，报价 +106 条。
- [2026-12-08 每日候选（PR #9）逐站核验](2026-12-08/README.md) — 核验 PR #9 新增的 `dunduntoken.com`，确认规范主域与公开文档/接口（`tiered_expr` 与 `CUSTOM` 展示暂不采集报价），主表新增 1 站（`n_models=0`）。
- [2026-12-07 社区收录 Issue #8（Giky API）核验](2026-12-07/README.md) — 核验 Issue #8 提交的 `gikyapi.com`，确认多厂商图像/视频 API 聚合服务及公开只读 `/api/catalog`，主表新增 1 站（`n_models=0`）。
- [2026-12-06 每日候选（PR #7）逐站核验](2026-12-06/README.md) — 核验 PR #7 新增 11 域，主表新增 9 站（7 站含公开报价），暂缓 2 域，报价净增 900 条。
- [2026-12-03 每日候选与北洛API 报价补录](2026-12-03/README.md) — 核验 PR #5 新增 2 域（主表 +2）并按 Issue #6 为既有主站 `beiluoxi.top` 补齐 104 模型报价，报价净增 306 条。
- [2026-12-01 每日候选首轮复核与社区 Issue 收录](2026-12-01/README.md) — 复核每日候选队列 24 个域名与社区收录 Issue #1/#2。主表合计新增 23 站（14 站含公开报价），别名新增 3 个，报价净增 1,213 条。
- [2026-11-23 中文目录复核](2026-11-23/README.md) — 141 条目录记录，24 个未匹配主机逐一核查，另查新站名称。主表新增 10 站，候选索引新增 34 个域名。
- [`2026-11-21-公开目录补录`](2026-11-21/README.md) — 抓取清单 940 个，实核记录 15 个，候选索引新增 497 个。
- [`legacy/README.md`](legacy/README.md) — 早期调查和验证记录。

批次按材料日期放在 `data/raw/sources/batches/YYYY-MM-DD/`。新批次可以把实际的抓取清单和实核记录直接放进自己的日期目录。

## 文件布局

```text
sources/
├── veridrop-directory-YYYY-MM-DD.txt       # 旧的平铺抓取清单
├── directory-review-YYYY-MM-DD.jsonl       # 旧的平铺实核记录
└── batches/
    └── YYYY-MM-DD/
        ├── README.md                       # 批次说明
        ├── veridrop-directory*.txt         # Veridrop 域名清单，可选
        ├── directory-listings.jsonl        # 其它目录明列的域名和出处，可选
        └── directory-review*.jsonl         # 实核记录，可选
```

索引器只读取上面三种直接放在日期目录里的数据文件。Veridrop 清单每行写一个域名。其它目录清单每行记录 `domain`、公开站名 `name`、来源目录 `source_site`、目录条目链接 `listing_page` 及日期 `checked`。同一域名在多个目录出现时分别保留出处，索引按域名合并，来源标为 `directory`。

逐站核实另写入 `directory-review*.jsonl`，至少给出 `domain`、`checked`、`category` 和判断依据。记录一次核查不代表确认营业或已经收录。

## 留下本批核实依据

每次整理新材料时，新建日期目录，保留域名清单或逐站记录，并在 `README.md` 说明来源、采集日期和核实标准。分别记录目录中看到多少个不同域名、实际核实多少站、站点主表净增多少。若候选索引也有变化，另列去重域名增量。可参考 [2026-11-21 批次](2026-11-21/README.md)。

[`index_candidates.py`](../../../../tools/discover/index_candidates.py) 同时读取旧的平铺文件和日期目录，每个域名只输出一行。多次核实以 `checked` 较新的记录为准，缺少日期时使用文件或批次日期。2026-11-21 批次沿用原文件路径，说明页直接链接到清单和核实记录，无需复制。
