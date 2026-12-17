# 代码仓库与贡献清单 · Repositories & Contributions

> 数据源：GitHub REST API `/user/repos` + `/repos/{full_name}` + `/commits?per_page=100`，采集时间 2026-12-17。
> 复现：`python3 evidence/verify.py`（只读，不需要 token 也能跑公开部分）。

## 口径（先把话说清楚）

| 指标 | 数值 | 说明 |
| --- | --- | --- |
| 可见仓库总数 | 31 | `/user/repos` 返回，含协作者/其他 owner 仓库 |
| `sinyu1998-eng` 名下 | 28 | 账号主体 |
| 其中**自有非 fork** | 25 | 可作为本人原创代码陈述的对象 |
| 其中 fork | 3 | 提交历史多属上游作者，**不计入本人贡献** |
| 其他 owner | 3 | `Margueriteasbury` 名下，权属另计 |
| 自有仓库 star 合计 | **0** | 公开事实 |
| 自有仓库 fork 合计 | **0** | 公开事实 |
| 自有仓库 commit 合计 | **158** | `per_page=100` 上限内计数 |
| 有本人署名提交的仓库 | 18 | 作者名集合含 qianruhuang / Carol / 黄倩如 等 |

> **结论：不构成「GitHub 高星开源项目核心贡献者」。** 0 star / 0 fork 是公开可查的事实，不通过刷星、空提交、改作者名、把 fork 的上游提交算作自己来改变。可陈述的是「25 个自有仓库（其中 15 个公开）、158 次提交、18 个仓库有本人署名提交」。

> **访客视角口径**：`/users/sinyu1998-eng/repos` 只返回公开仓库，实测 **18 个**（15 个自有非 fork + 3 个 fork），star 合计 **1**、fork 合计 0。那 1 个 star 属于 fork 的 `qianruhuang.github.io`（上游 `qianruhuang/qianruhuang.github.io` 模板仓库），**不是自有成果的星标**。`/user/repos` 返回 31 个（含 7 个私有、3 个其他 owner）。审核人点开主页看到的是 18 个，不是 31 或 25；因此材料统一写「25 个自有仓库，其中 15 个公开」，避免与可见事实冲突。

## 一、本人自有仓库（非 fork，25 个，其中 15 个公开）

| 仓库 | 语言 | 公开 | commits | 主要提交者 | 最近推送 | Pages |
| --- | --- | --- | --- | --- | --- | --- |
| [`sinyu1998-eng.github.io`](https://github.com/sinyu1998-eng/sinyu1998-eng.github.io) | HTML | 是 | 12 | qianruhuang | 2026-12-17 | ✓ |
| [`qianru-huang-bio`](https://github.com/sinyu1998-eng/qianru-huang-bio) | HTML | 是 | 6 | qianruhuang | 2026-12-17 | ✓ |
| [`cloudsail-products`](https://github.com/sinyu1998-eng/cloudsail-products) | HTML | 是 | 17 | qianruhuang | 2026-12-17 | ✓ |
| [`kite-x402-paywall-guard`](https://github.com/sinyu1998-eng/kite-x402-paywall-guard) | JavaScript | 是 | 5 | qianruhuang | 2026-12-15 | — |
| [`sellerpilot`](https://github.com/sinyu1998-eng/sellerpilot) | HTML | 是 | 7 | qianruhuang | 2026-12-13 | ✓ |
| [`marguerite-asbury-38d4e2ea`](https://github.com/sinyu1998-eng/marguerite-asbury-38d4e2ea) | Python | 否 | 10 | Carol,guojun21,qianruhuang | 2026-12-03 | — |
| [`sellerpilot-os`](https://github.com/sinyu1998-eng/sellerpilot-os) | CSS | 否 | 5 | Carol,guojun21,oasmet | 2026-11-30 | — |
| [`CloudSail`](https://github.com/sinyu1998-eng/CloudSail) | Python | 否 | 17 | CloudSail,qianruhuang,sinyu1998 | 2026-11-30 | — |
| [`robot-dog-music-app`](https://github.com/sinyu1998-eng/robot-dog-music-app) | HTML | 是 | 2 | qianruhuang | 2026-11-30 | ✓ |
| [`burger-shop`](https://github.com/sinyu1998-eng/burger-shop) | HTML | 是 | 19 | Carol,sinyu1998-eng,黄倩如 | 2026-11-28 | ✓ |
| [`sellerpilot-stack`](https://github.com/sinyu1998-eng/sellerpilot-stack) | HTML | 否 | 3 | sinyu1998-eng | 2026-11-26 | — |
| [`existential-space`](https://github.com/sinyu1998-eng/existential-space) | JavaScript | 是 | 5 | Carol,Existential Space | 2026-11-24 | — |
| [`ai-steam`](https://github.com/sinyu1998-eng/ai-steam) | HTML | 否 | 1 | qianruhuang | 2026-11-24 | — |
| [`chengxing-landing`](https://github.com/sinyu1998-eng/chengxing-landing) | HTML | 是 | 13 | qianruhuang,黄倩如 | 2026-11-24 | ✓ |
| [`uzeruo-site`](https://github.com/sinyu1998-eng/uzeruo-site) | HTML | 是 | 1 | UZËRUO Site | 2026-11-22 | ✓ |
| [`cloudcell`](https://github.com/sinyu1998-eng/cloudcell) | JavaScript | 是 | 14 | qianruhuang | 2026-11-18 | ✓ |
| [`cloudsail-portal`](https://github.com/sinyu1998-eng/cloudsail-portal) | HTML | 否 | 1 | oasmet | 2026-11-17 | — |
| [`cloudsail-crm`](https://github.com/sinyu1998-eng/cloudsail-crm) | Shell | 否 | 1 | oasmet | 2026-11-17 | — |
| [`site-sellerpilot-demo`](https://github.com/sinyu1998-eng/site-sellerpilot-demo) | JavaScript | 否 | 1 | oasmet | 2026-11-17 | — |
| [`site-diglab`](https://github.com/sinyu1998-eng/site-diglab) | HTML | 否 | 1 | oasmet | 2026-11-17 | — |
| [`site-dropshiplab`](https://github.com/sinyu1998-eng/site-dropshiplab) | HTML | 否 | 1 | oasmet | 2026-11-17 | — |
| [`site-linglink`](https://github.com/sinyu1998-eng/site-linglink) | HTML | 否 | 1 | oasmet | 2026-11-17 | — |
| [`verifiable-trade-events`](https://github.com/sinyu1998-eng/verifiable-trade-events) | HTML | 是 | 4 | Qianru (Carol Qianru Huang),qianruhuang | 2026-11-06 | ✓ |
| [`CloudSail-Fideight`](https://github.com/sinyu1998-eng/CloudSail-Fideight) | HTML | 是 | 10 | qianruhuang | 2026-11-05 | ✓ |
| [`-theconcierge`](https://github.com/sinyu1998-eng/-theconcierge) | — | 是 | 1 | qianruhuang | 2026-10-10 | — |

## 二、fork 仓库（3 个，提交历史归上游）

| 仓库 | 上游 | commits | 提交者 | 说明 |
| --- | --- | --- | --- | --- |
| [`powercontext`](https://github.com/sinyu1998-eng/powercontext) | `oceanbase/powercontext` | 0 | — | fork 自 oceanbase/powercontext，本轮 API 未取到提交列表 |
| [`kite-x402-hono`](https://github.com/sinyu1998-eng/kite-x402-hono) | `BrKDDD/kite-x402-hono` | 100 | Anyi-zheng,BrK,Lukeknow0 | 上游 100 提交全为他人作者（Anyi-zheng / BrK / Lukeknow0），不得计作本人贡献 |
| [`qianruhuang.github.io`](https://github.com/sinyu1998-eng/qianruhuang.github.io) | `qianruhuang/qianruhuang.github.io` | 100 | qianruhuang,王鹏 | 上游为 `qianruhuang/qianruhuang.github.io`，作者含 qianruhuang、王鹏；属 fork 历史 |

## 三、其他 owner 名下（3 个，权属另计）

- [`Margueriteasbury/boli-home`](https://github.com/Margueriteasbury/boli-home) · HTML · commits=7 · 作者 qianruhuang
- [`Margueriteasbury/cloudsail-glasses`](https://github.com/Margueriteasbury/cloudsail-glasses) · Ink · commits=10 · 作者 sinyu1998-eng
- [`Margueriteasbury/sinyu1998-eng.github.io`](https://github.com/Margueriteasbury/sinyu1998-eng.github.io) · HTML · commits=100 · 作者 qianruhuang,sinyu1998-eng

## 四、本仓库搬运的真实代码样本

来自本人工作区、已人工复核**无硬编码密钥/密码/token**，逐文件可查：

| 文件 | 行数 | 原路径 | 内容 |
| --- | --- | --- | --- |
| [`code/nine_stage.py`](nine_stage.py) | 144 | `sellerpilot-demo/app/domain/nine_stage.py` | 外贸九段状态机：严格单向推进、非法迁移拒绝、每次迁移写事件流水，作为经验转移矩阵与 ETA 预测的数据地基 |
| [`code/ledger.py`](ledger.py) | 55 | `sellerpilot-demo/app/domain/ledger.py` | 单一成本账本：六项成本逐单过账，真实利润=营收−六项成本，逐单可追溯可回测 |
| [`code/pricing.py`](pricing.py) | 60 | `sellerpilot-demo/app/domain/pricing.py` | 保本报价引擎：确定性公式而非概率模型，可复现可审计 |
| [`code/core.py`](core.py) | 77 | `cloudsail-connectors/cloudsail_connectors/core.py` | 连接器统一数据模型与基座，把多平台数据归一化供内核消费 |
| [`code/TradeEventProof.sol`](TradeEventProof.sol) | 46 | `verifiable-trade-events/contracts/TradeEventProof.sol` | VTEP 研究原型合约，来自已公开的 MIT 研究仓库 |

设计共同点：**确定性优先、事件留痕、可审计**——与 VTEP 白皮书「可验证履约事件」是同一条研究主线，不是零散 demo。

## 五、可复现命令

```bash
# 只读列出账号仓库与公开指标（无需 token）
curl -s https://api.github.com/users/sinyu1998-eng/repos?per_page=100 | \
  python3 -c "import sys,json; [print(r['name'], r['stargazers_count'], r['forks_count']) for r in json.load(sys.stdin)]"

# 查看研究仓库全文目录
curl -s https://api.github.com/repos/sinyu1998-eng/verifiable-trade-events/git/trees/main?recursive=1
```
