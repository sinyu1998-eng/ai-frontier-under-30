# Research & Build Evidence · Qianru (Carol) Huang

> 为「AI Frontier Under 30 · 12.22 杭州」审核准备的一份**公开、可核验、不夸大**的证据包。
> 整理日期 2026-12-17 · 数据来自本人工作区真实文件、GitHub REST API 与活动官方推文。

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Evidence: verifiable](https://img.shields.io/badge/evidence-verifiable-blue.svg)](evidence/EVIDENCE_STATUS.md)

---

## 这是什么

把真实有过的**研究文本、代码实现、仓库贡献**集中到一个地方，并逐条标注证据等级。审核人不需要相信自述，点开链接或用 `evidence/verify.py` 就能自己核。

**不是**：顶会论文合集、高星开源项目、融资证明、学位证书。这些不存在，也不在此处包装。

## 三条真实基线

| 维度 | 可陈述的事实 | 证据 |
| --- | --- | --- |
| **Under 30** | 28 岁（2026-10 蚂上加速器报名方案登记） | 本地材料，属自述口径，如需硬证明由本人提供证件 |
| **研究** | 4 次国际会议**第一作者**报告（IAMCR 2023 / AEJMC 2024 / Athens Global Studies 2024 / 中国公共传播学术会议 2022）、1 篇中文期刊**第二作者**发表《声屏世界》2020；另有 2 篇在审（明确标「在审」，非已刊） | [`papers/PUBLICATIONS.md`](papers/PUBLICATIONS.md) · 元数据齐全，**多数原件待补（B 级）** |
| **工程** | ASU M.Eng. Computer Science (AI) 在读；Texas A&M PhD coursework；25 个自有仓库（其中 15 个公开）、158 次提交、18 个仓库有本人署名提交；**0 star / 0 fork** | [`code/REPOSITORIES.md`](code/REPOSITORIES.md) · GitHub API 可复现（A 级） |

最贴合「AI 前沿」的两条实证/研究主线：

1. **AI 用户与社区的实证研究**：Reddit GPT 社区沉浸式用户体验（Python 采集 + 情感分析 + 主题编码，Athens 2024 现场报告）；Instagram/微博图像无监督聚类与编码信度（Cohen's Kappa）；ANOVA / GLM 建模。属于计算社会科学 / 人机交互，**不是机器学习顶会论文**。
2. **可验证履约事件（VTEP）**：把可信第三方产生的标准化贸易事件转成可验证付款条件，研究 DCSA Track & Trace → TEE 验证 → USDC Escrow，明确区分「数据来源认证 ≠ TEE 远程证明 ≠ ZKP」。全文 242 行已搬运到 [`papers/RESEARCH_VTEP.md`](papers/RESEARCH_VTEP.md)，MIT 协议，[原仓库](https://github.com/sinyu1998-eng/verifiable-trade-events) 公开。

## 与官方 5 类画像逐条对照

官方推文原文列的 5 类，如实对照（不把「接近」写成「符合」）：

| 官方画像 | 对照结果 |
| --- | --- |
| 标杆 Founder：30 岁以下、已拿结果（机构融资 / Under30 榜单 / 爆款产品 / 出海收入） | **不符合**：未融资、无榜单、无经审计出海收入；可陈述的是已上线可点开的产品与站点 |
| 实验室转化线：江浙沪 PhD、独立带组青年学者、**AI 顶会一作** | **不符合**：无 NeurIPS/ICML/ICLR 论文；Texas A&M 为 PhD coursework，非学位；无独立带组 |
| 海归与连续创业者：北美回流、海外名校 / 常春藤背景 | **部分接近**：浙大本硕（排名 1/69、1/4）→ Texas A&M 博士课程 → ASU 工程硕士（AI），有海外研究训练；非常春藤、无头部美元基金 |
| 大厂出走 builder：独角兽 / AI 2.0 大厂核心业务 | **不符合** |
| 开源与社区黑马：**GitHub 高星**、Product Hunt 榜首、**双创大赛** | **高星不符合（0 star）**；**双创大赛接近**：德邻杯报名 BP、浙大校友大赛路演、梦想小镇金钥匙评审报名、ETH Shenzhen 一页纸、蚂上加速器 03 期报名（DuoDuoLand 渠道）等真实材料，但**无获奖/入选证明**，报名不等于入选 |

> 一句诚实的话：**这是一份「研究者转创始人」中间态的档案**，不是任何一类画像的标准样本。官方推文自己把「从 Researcher 到 Founder，哪一步是真正跨过去的门槛」列为饭局话题——这个中间态恰好是可讨论的位置，而不是需要伪装掉的位置。

## 一个口径说明（访客视角）

`/users/sinyu1998-eng/repos` 只返回**公开**仓库，实测 **18 个**（15 个自有非 fork + 3 个 fork），star 合计 1、fork 合计 0；那 1 个 star 属于 fork 的 `qianruhuang.github.io`（上游模板仓库），不是自有成果。而 `/user/repos`（当前 token 有权限的全部）返回 31 个，其中 7 个私有、3 个属另一账号。审核人点开 GitHub 主页看到的是 **18 个**，所以材料统一写「25 个自有仓库，其中 15 个公开」，不写「25 个公开仓库」。

## 证据等级

| 等级 | 含义 | 本包占比 |
| --- | --- | --- |
| **A** | 公开可点开、可独立验证（GitHub 仓库/API、线上 Pages、搬运全文） | 仓库清单、VTEP 研究文档、代码样本、线上站点 |
| **B** | 有完整元数据（题目/会议/年份/作者位次），**原件不在工作区** | 大部分会议论文与期刊发表 |
| **C** | 未发表草稿、研究计划、笔记、在审稿件 | 明确标注，不计入成果 |

详见 [`evidence/EVIDENCE_STATUS.md`](evidence/EVIDENCE_STATUS.md)。**把 B 升成 A 只需要本人把 PDF/证书/会议手册拖进对话**，我会生成带 SHA-256 的核验清单并同步上线。

## 目录

| 路径 | 内容 |
| --- | --- |
| [`courses/`](courses/index.html) | 课程与训练页：ASU 工程课、证书课、暑校、方法工具箱，逐条标出处与证据等级（2026-12-18 新增） |
| [`courses/COURSEWORK.md`](courses/COURSEWORK.md) | 完整课程清单与 B→A 升级规则；无成绩单原件，不写成绩/学分 |
| [`papers/PUBLICATIONS.md`](papers/PUBLICATIONS.md) | 论文与研究文本索引，逐条标作者位次与证据等级 |
| [`papers/RESEARCH_VTEP.md`](papers/RESEARCH_VTEP.md) | VTEP 研究文档全文（242 行，从公开 MIT 仓库搬运） |
| [`code/REPOSITORIES.md`](code/REPOSITORIES.md) | 31 个可见仓库的真实权属/star/fork/commit/作者清单 |
| [`code/`](code/README.md) | 5 个真实代码样本（状态机 / 账本 / 报价 / 连接器基座 / Solidity 原型） |
| [`APPLICATION.md`](APPLICATION.md) | 报名表填写稿，可直接复制，含「不能填什么」 |
| [`GAP_ANALYSIS.md`](GAP_ANALYSIS.md) | 差距与 5 天内真实可做的补齐动作 |
| [`evidence/verify.py`](evidence/verify.py) | 零依赖只读核验脚本 |
| [`index.html`](index.html) | 对外展示页 |

## 边界声明

本证据包**没有**：刷 star / fork、空提交、修改作者名、把 fork 的上游提交算作本人贡献、冒用顶会一作、伪造证书或录用通知、编造融资与榜单、代登录或代提交审核申请。

数据来源与复现命令写在各文件内；涉及推测的地方明确标注不确定。若主办方要求某项证明而本包标为 B 级，正确动作是补原件，不是改措辞。

---

*Research first, then build. · 先弄明白，再动手。*
