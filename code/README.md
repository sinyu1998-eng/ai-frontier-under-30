# code/ · 真实代码样本

本目录只放**本人工作区真实存在过**的文件，逐一人工复核过没有硬编码密钥、密码、token 或第三方凭据。

- 来源路径、行数、设计意图见 [`REPOSITORIES.md`](REPOSITORIES.md) 第四节。
- 全文研究文档在 [`../papers/RESEARCH_VTEP.md`](../papers/RESEARCH_VTEP.md)。
- 这些是**样本**，不是全部代码；全量资产索引见仓库清单。

本地运行（无需外部服务）：

```bash
python3 -c "from code.nine_stage import Stage, ORDER; print([s.value for s in ORDER])"
python3 -m py_compile code/*.py
```

`nine_stage.py` / `ledger.py` / `pricing.py` 的共同设计立场是「确定性关键路径不使用 AI」：报价、过账、状态迁移必须可复现、可审计，AI 只用在非确定性环节。这是一条可以被审核人当场验证的工程判断。
