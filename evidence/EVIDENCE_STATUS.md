# 证据等级与复现说明

## 分级

| 等级 | 定义 | 本包中的例子 |
| --- | --- | --- |
| **A · 公开可核验** | 第三方可独立点开或调用 API 验证，不依赖本人自述 | 15 个公开自有仓库及 25 个自有仓库的 star/fork/commit、VTEP 公开研究仓库与白皮书全文、5 个代码样本、线上 Pages |
| **B · 元数据齐全，原件待补** | 题目、会议/期刊、年份、作者位次都明确，但工作区里没有 PDF / 证书 / 手册 | 4 次一作会议报告、IAMCR 2025 两项、《声屏世界》期刊二作 |
| **C · 未发表 / 在审 / 自述** | 草稿、研究计划、在审稿件、年龄与 base 地等自述信息 | CUHK PhD proposal、硕士论文草稿、2 篇在审、年龄 28 |

## 本轮做过的核验（可复现）

| 核验项 | 方法 | 结果 |
| --- | --- | --- |
| 活动要求 | 官方公众号推文全文提取 | 5 类画像、12.22 18:00–21:30、50–70 人、邀请制+审核制、飞书扫码报名、活动免费 |
| 仓库权属 | `/user/repos` 后用 `full_name` 逐仓调 `/repos/{full_name}`，区分 fork 与其他 owner | 31 个可见；`sinyu1998-eng` 28、`Margueriteasbury` 3；自有非 fork 25、fork 3 |
| 贡献指标 | `/commits?per_page=100` 取作者集合 | 自有 158 commits；18 个仓库有本人署名；star/fork 合计 0 |
| fork 归属 | 检查 `parent.full_name` 与提交作者 | `kite-x402-hono` 100 commits 全为上游作者（Anyi-zheng / BrK / Lukeknow0），不入本人贡献 |
| 论文元数据 | 读取 `个人主页_2026-11/papers.html`、`全站重建_v2/qianruhuang/papers.html`、两份 CV PDF | 4 次一作报告、1 篇二作期刊、2 篇在审；**论文原件 PDF 均不在工作区** |
| 研究全文 | GitHub Contents API 取 `docs/RESEARCH.md` | 242 行，已原样搬运到 `papers/RESEARCH_VTEP.md` |
| 代码敏感性 | 逐个 grep 密钥/密码/token 模式 + 人工看头部 | 5 个样本均无硬编码凭据 |

## 一处必须说明的口径陷阱

`/user/repos` 会返回**当前 token 有权限的所有仓库**，不只 `sinyu1998-eng` 名下。本轮第一次盘点直接用 `sinyu1998-eng/{name}` 拼 URL，导致两个同名 `sinyu1998-eng.github.io` 被混在一起、fork 归属也可能错。已改用 `full_name` 重拉并修正。任何「31 个仓库都是我的」的说法都不成立。

同理，`kite-x402-hono` 的 100 次提交、`powercontext` 的上游代码、`qianruhuang.github.io` 的 fork 历史，都不是本人原创贡献，材料里不引用这些数字撑场面。

## 复现命令

```bash
# 本仓库文件清单与 SHA-256
python3 evidence/verify.py

# 账号公开仓库（无需 token）
curl -s "https://api.github.com/users/sinyu1998-eng/repos?per_page=100" \
  | python3 -c "import sys,json;d=json.load(sys.stdin);print(len(d),'repos;',sum(r['stargazers_count'] for r in d),'stars')"

# 研究仓库文件树
curl -s "https://api.github.com/repos/sinyu1998-eng/verifiable-trade-events/git/trees/main?recursive=1"
```

## 口径与补充

> **口径与限流说明**：访客视角公开仓库 18 个（15 自有 + 3 fork），star 合计 1，该星属于 fork 上游模板仓库，非自有成果。2026-12-17 首次跑 `verify.py` 时 VTEP 文件树 API 返回 `403 rate limit exceeded`（并发采集触发限流），属**临时不可用**而非证据缺失；随后用带 token 的 tree API 复核到 17 个文件全量在线。脚本对失败项降级为「跳过」，不写成「无证据」。

## 升级规则

B → A 只接受**原件**：论文全文 PDF、会议手册/议程、收录证书、期刊刊文 PDF、合作发表证明。拿到后放进 `papers/`，在 `PUBLICATIONS.md` 改等级，并生成带哈希的核验清单。**不接受**用更漂亮的措辞替代原件。
