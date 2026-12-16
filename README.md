# scholar-api

基于真实开源项目 [`rudramercedesbgs-debug/navodaya-scholar-api`](https://github.com/rudramercedesbgs-debug/navodaya-scholar-api) 的 fork 改造，用于展示后端工程能力：读懂源码、定位问题、做可验证的改进、编写集成测试、生成文档与压测数据。

- 上游作者：rudramercedesbgs-debug
- 上游许可证：MIT（见 `LICENSE`）
- 本仓库保留上游 MIT 许可与版权声明
- 上游的架构与接口形态归功于原作者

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
