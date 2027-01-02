# 原始来源与验证证据

[候选域名索引](candidate-index.jsonl)按域名汇总线索，也包含已收录站点。[中转站主表](../../relays/relays.csv)只列核实过的服务。新资料的文件格式见[批次说明](batches/README.md)。

## 核实批次

| 批次 | 抓取清单 | 收录依据 | 变化 |
|---|---|---|---|
| [2027-01-02 Issue #62/#63 与待审 #31/#35/#48/#52/#55/#59 核验](batches/2027-01-02/README.md) | Issue #62/#63 | [2 条 Issue 记录](batches/2027-01-02/directory-review-issues.jsonl) | 站点主表 +1，报价 +15 条，候选索引 +1（Issue #63 记 `hold`；既有 `hold` Issue #31/#35/#48/#52/#55/#59 维持原判） |
| [2027-01-01 Issue #61（llapi.org 灵链云）与待审 #31/#35/#48/#52/#55/#59 核验](batches/2027-01-01/README.md) | Issue #61 | [1 条 Issue 记录](batches/2027-01-01/directory-review-issues.jsonl) | 站点主表 +1（`n_models=0`），别名 +1，候选索引 +1（既有 `hold` Issue #31/#35/#48/#52/#55/#59 维持原判） |
| [2026-12-30 Issue #58/#54/#55/#59 与待审 #31/#35/#48/#52 核验](batches/2026-12-30/README.md) | Issue #58/#54/#55/#59 | [4 条 Issue 记录](batches/2026-12-30/directory-review-issues.jsonl) | 站点主表 +1，别名 +2，报价 +60 条，候选索引 +2（`picode.ai` 已在库内刷新；Issue #55/#59 记 `hold`） |
| [2026-12-29 每日候选（PR #51）与 Issue #53/#48/#52/#31/#35 核验](batches/2026-12-29/README.md) | [每日候选队列增量 2 域](daily-candidates.jsonl) + Issue #53/#48/#52/#31/#35 | [2 条队列记录](batches/2026-12-29/directory-review.jsonl) · [3 条 Issue 记录](batches/2026-12-29/directory-review-issues.jsonl) | 站点主表 +3，别名 +3，报价 +457 条，候选索引 +1（Issue #48/#52/#31/#35 记/维持 `hold`） |
| [2026-12-28 每日候选（PR #47）与 Issue #49/#48/#31/#35 核验](batches/2026-12-28/README.md) | [每日候选队列增量 1 域](daily-candidates.jsonl) + Issue #49/#48/#31/#35 | [2 条队列记录](batches/2026-12-28/directory-review.jsonl) · [3 条 Issue 记录](batches/2026-12-28/directory-review-issues.jsonl) | 站点主表 +2，别名 +2，报价 +449 条，候选索引 +3（Issue #48/#31/#35 记/维持 `hold`） |
| [2026-12-27 每日候选（PR #44）与 Issue #45/#46 核验](batches/2026-12-27/README.md) | [每日候选队列增量 1 条](daily-candidates.jsonl) + Issue #45/#46 | [2 条 Issue 记录](batches/2026-12-27/directory-review-issues.jsonl) | 站点主表 +1，别名 +2，报价 -32 条（`api.wopally.cn` 刷新），候选索引 +1（Issue #35/#31 维持 `hold`） |
| [2026-12-26 每日候选（PR #41）与 Issue #42/#43 核验](batches/2026-12-26/README.md) | [每日候选队列增量 1 域](daily-candidates.jsonl) + Issue #42/#43 | [1 条队列记录](batches/2026-12-26/directory-review.jsonl) · [2 条 Issue 记录](batches/2026-12-26/directory-review-issues.jsonl) | 站点主表 +2，报价 +850 条，候选索引 +1（Issue #35/#31 维持 `hold`） |
| [2026-12-24 每日候选（PR #39）核验](batches/2026-12-24/README.md) | [每日候选队列增量 3 域](daily-candidates.jsonl) | [3 条队列记录](batches/2026-12-24/directory-review.jsonl) | 站点主表 +2，别名 +2，报价 +183 条 |
| [2026-12-23 每日候选（PR #36）与 Issue #35/#37/#38 核验](batches/2026-12-23/README.md) | [每日候选队列增量 2 条](daily-candidates.jsonl) + Issue #35/#37/#38 | [1 条队列记录](batches/2026-12-23/directory-review.jsonl) · [3 条 Issue 记录](batches/2026-12-23/directory-review-issues.jsonl) | 站点主表 +2，别名 +1，报价 +187 条，候选索引 +2（Issue #35 `hold`） |
| [2026-12-22 每日候选（PR #34）与 Issue #33 核验](batches/2026-12-22/README.md) | [每日候选队列增量 2 域](daily-candidates.jsonl) + Issue #33 | [2 条队列记录](batches/2026-12-22/directory-review.jsonl) · [1 条 Issue 记录](batches/2026-12-22/directory-review-issues.jsonl) | 站点主表 +2（`n_models=0`），报价 -1 条（`api.linktoagi.com` 刷新） |
| [2026-12-21 每日候选（PR #32）核验](batches/2026-12-21/README.md) | [每日候选队列增量 2 域](daily-candidates.jsonl) | [2 条队列记录](batches/2026-12-21/directory-review.jsonl) | 站点主表 +2，报价 +160 条 |
| [2026-12-20 每日候选（PR #30）与 Issue #31 核验](batches/2026-12-20/README.md) | [每日候选队列增量 1 条](daily-candidates.jsonl) + Issue #31 | [1 条 Issue 暂缓记录](batches/2026-12-20/directory-review-issues.jsonl) | 站点主表 +0（`niceai.dev` 已于 2026-12-16 收录；Issue #31 `hold`），候选索引 +1 |
| [2026-12-19 每日候选（PR #29）与补充核验](batches/2026-12-19/README.md) | [每日候选队列增量 3 域](daily-candidates.jsonl) + 补充核验 8 域 | [3 条队列记录](batches/2026-12-19/directory-review.jsonl) · [8 条补充记录](batches/2026-12-19/directory-review-supplement.jsonl) | 站点主表 +9，别名 +6，报价 +441 条，候选索引 +7，标注 +3 |
| [2026-12-18 每日候选（PR #27）核验](batches/2026-12-18/README.md) | [每日候选队列增量 2 域](daily-candidates.jsonl) | [2 条队列记录](batches/2026-12-18/directory-review.jsonl) | 站点主表 +1，别名 +1，报价 +136 条 |
| [2026-12-17 每日候选（PR #26）核验](batches/2026-12-17/README.md) | [每日候选队列增量 1 域](daily-candidates.jsonl) | [1 条队列记录](batches/2026-12-17/directory-review.jsonl) | 站点主表 +1，报价 +63 条 |
| [2026-12-16 每日候选（PR #25）与 Issue #24 核验](batches/2026-12-16/README.md) | [每日候选队列增量 15 条](daily-candidates.jsonl) + Issue #24 | [16 条队列记录](batches/2026-12-16/directory-review.jsonl) · [1 条 Issue 记录](batches/2026-12-16/directory-review-issues.jsonl) | 站点主表 +12，别名 +1，报价 +461，候选索引 +1 |
| [2026-12-15 每日候选（PR #23）核验](batches/2026-12-15/README.md) | [每日候选队列增量 1 域](daily-candidates.jsonl) | [1 条队列记录](batches/2026-12-15/directory-review.jsonl) | 站点主表 +1（`n_models=0`） |
| [2026-12-14 每日候选（PR #22）核验](batches/2026-12-14/README.md) | [每日候选队列增量 8 域](daily-candidates.jsonl) | [8 条队列记录](batches/2026-12-14/directory-review.jsonl) | 站点主表 +8，报价 +366 条 |
| [2026-12-13 每日候选（PR #21）与 Issue #17–#20 核验](batches/2026-12-13/README.md) | [每日候选队列增量 2 域](daily-candidates.jsonl) + Issue #17–#20 | [2 条队列记录](batches/2026-12-13/directory-review.jsonl) · [3 条 Issue 记录](batches/2026-12-13/directory-review-issues.jsonl) | 站点主表 +2（新增 3、归并 1），别名 +1，报价 -108，候选索引 +1 |
| [2026-12-12 每日候选（PR #15）与 Issue #16 核验](batches/2026-12-12/README.md) | [每日候选队列增量 2 域](daily-candidates.jsonl) + Issue #16 | [2 条队列记录](batches/2026-12-12/directory-review.jsonl) · [1 条 Issue 记录](batches/2026-12-12/directory-review-issues.jsonl) | 站点主表 +3（`n_models=0`），候选索引 +1 |
| [2026-12-11 每日候选（PR #13）与 Issue #12/#14 核验](batches/2026-12-11/README.md) | [每日候选队列增量 1 域](daily-candidates.jsonl) + Issue #12/#14 | [1 条队列记录](batches/2026-12-11/directory-review.jsonl) · [2 条 Issue 记录](batches/2026-12-11/directory-review-issues.jsonl) | 站点主表 +3，报价 +25 条，候选索引 +2 |
| [2026-12-10 每日候选（PR #11）逐站核验](batches/2026-12-10/README.md) | [每日候选队列增量 2 域](daily-candidates.jsonl) | [2 条逐域记录](batches/2026-12-10/directory-review.jsonl) | 站点主表 +2，报价 +12 条 |
| [2026-12-09 每日候选（PR #10）逐站核验](batches/2026-12-09/README.md) | [每日候选队列增量 3 域](daily-candidates.jsonl) | [3 条逐域记录](batches/2026-12-09/directory-review.jsonl) | 站点主表 +2，别名 +1，报价 +106 条 |
| [2026-12-08 每日候选（PR #9）逐站核验](batches/2026-12-08/README.md) | [每日候选队列增量 1 域](daily-candidates.jsonl) | [1 条逐域记录](batches/2026-12-08/directory-review.jsonl) | 站点主表 +1（`n_models=0`） |
| [2026-12-07 社区收录 Issue #8（Giky API）核验](batches/2026-12-07/README.md) | Issue #8 | [1 条逐域记录](batches/2026-12-07/directory-review.jsonl) | 站点主表 +1（`n_models=0`），候选索引 +1 |
| [2026-12-06 每日候选（PR #7）逐站核验](batches/2026-12-06/README.md) | [每日候选队列增量 11 域](daily-candidates.jsonl) | [11 条逐域记录](batches/2026-12-06/directory-review.jsonl) | 站点主表 +9，暂缓 2，报价 +900 条 |
| [2026-12-03 每日候选与北洛API 报价补录](batches/2026-12-03/README.md) | [每日候选队列增量 2 域](daily-candidates.jsonl) + Issue #6 | [3 条逐域记录](batches/2026-12-03/directory-review.jsonl) | 站点主表 +2，既有主站补报价 1 站，报价 +306 条 |
| [2026-12-01 每日候选首轮复核与社区 Issue 收录](batches/2026-12-01/README.md) | [每日候选队列 24 域](daily-candidates.jsonl) + Issue #1/#2 | [24 条队列记录](batches/2026-12-01/directory-review.jsonl) · [2 条 Issue 记录](batches/2026-12-01/directory-review-issues.jsonl) | 站点主表 +23，别名 +3，报价 +1,213 条 |
| [2026-11-23 中文目录复核](batches/2026-11-23/README.md) | [141 条记录，140 个域名](batches/2026-11-23/directory-listings.jsonl) | [30 条逐域记录](batches/2026-11-23/directory-review.jsonl) | 站点主表 +10，别名 +2，候选索引 +34 个域名 |
| <a id="2026-11-21-公开目录补录"></a>[2026-11-21 公开目录补录](batches/2026-11-21/README.md) | [940 个目录域名](veridrop-directory-2026-11-21.txt) | [15 条逐站核实记录](directory-review-2026-11-21.jsonl) | 站点主表 +15，候选索引 +497 个域名 |

早期调查见[历史核实记录](batches/legacy/README.md)。

<a id="来源收集"></a>
## 来源注册表

| 文件 | 来源 | 规模 | 含义 |
|---|---|---:|---|
| `veridrop-domains.json` | Veridrop 历史目录 | 6,060 | 历史种子清单，也用于重建发现来源 |
| [`veridrop-directory-2026-11-21.txt`](veridrop-directory-2026-11-21.txt) | Veridrop 最近活跃列表 | 940 | 2026-11-21 的去重域名抓取清单 |
| [`directory-review-2026-11-21.jsonl`](directory-review-2026-11-21.jsonl) | 目录与服务方页面交叉核实 | 15 | 每站一条的实核记录 |
| `github-list-domains.json` | 固定 GitHub 名单 | 358 | 公开名单域名 |
| `github-harvest.jsonl` | GitHub 仓库、README、名单 | 13,735 | 保留仓库和文件来源的线索 |
| `github-code-harvest.jsonl` | GitHub 代码搜索 | 5,504 | 小型文本文件中的线索 |
| `gitlab-harvest.jsonl` | GitLab 公共项目 | 2,274 | 公共项目线索，不执行项目代码 |
| `urlscan-candidates.jsonl` | urlscan 公共搜索索引 | 660 | 被动索引线索，不提交扫描 |
| `npm-harvest.jsonl` | npm 公共包元数据 | 1,215 | 包描述和 README 线索，不安装包 |
| `docker-hub-harvest.jsonl` | Docker Hub 公共镜像描述 | 219 | 描述元数据线索，不拉取容器 |
| `huggingface-harvest.jsonl` | Hugging Face 公共 Spaces README | 388 | README 线索，不运行 Space |
| `sourcegraph-candidates.jsonl` | Sourcegraph 公共文档索引 | 4 | README 和文本匹配线 |
| `bing-candidates.jsonl` | Bing 公共搜索结果 | 65 | 低频、噪声较高的候选来源 |
| `directory-harvest.jsonl` | 公开目录和比价页 | 958 | 目录域名线索，不保存正文或购买路径 |
| [2026-11-23 目录清单](batches/2026-11-23/directory-listings.jsonl) | 公益站导航、API中转站 | 141 | 每个条目记录目录、站名、明列域名和详情页，不自动确认 |
| `crtsh-domains.json` | crt.sh 证书透明日志 | 3,527 | 被动 SAN 和根域候选，不等于在售站 |
| `certspotter-domains.json` | Certspotter 备用 CT | 100 | 免费接口的批次结果 |
| `prefix-expansion-candidates.txt` | 定向前缀和后缀扩展 | 8,894 | 组合候选，不是全网扫描 |
| `contact-harvest.jsonl` | 联系人和邮件清单 | 130 | 只保留域名及分类，不保存邮箱地址 |
| [`daily-candidates.jsonl`](daily-candidates.jsonl) | [每日自动拉取](../../../tools/discover/README.md#daily-candidates) | 按新线索累积 | 保留域名、来源、公开证据页和首次发现日期；合入候选不等于确认服务 |
| [`candidate-index.jsonl`](candidate-index.jsonl) | 多路统一索引 | 见[首页快照计数](../../../README.md#stats) | 汇总来源、探活、接口、主表和卡网候选状态 |

<a id="验证证据"></a>
## 如何读证据

`*-probe.jsonl` 是首页访问记录，含状态、标题、延迟和最终主机。`*-scan.json` 保存公开状态、价格和模型目录接口的结构化结果。`contact-browser-verify.jsonl` 和 `directory-review*.jsonl` 保存页面类别及核实摘要。

确认服务需要公开接口或服务方说明，还要核对主域、别名和品牌。卡网首页的指纹线索另列在[店铺候选审核表](../../shops/candidates.csv)，不计入已收录店铺。
