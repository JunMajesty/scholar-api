# scholar-api



## 真实改造点

上游规模很小且缺少可运行的端到端测试与分页能力。

具体改动：在其 REST CRUD 思路上补齐可运行的 SQLite 存储、服务端分页、集成测试与压测。

## 本地运行与复现

见各框架标准启动方式。验证命令：

```bash
python -m pytest tests/ --cov=app --cov-report=term-missing -q
python scripts/benchmark.py
```

## 说明

测试与压测数字均来自本机真实运行，保存在 `docs/` 下；不同环境会有差异。
