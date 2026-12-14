---
name: verify-regression
description: 分开复核丽映旧 Python 母本、物理网表复现和实际科学实验的资格。
---

# 回归顺序

从仓库根执行。源文件身份、网表和无求解测试可直接核对。

```sh
python -B tools/check_sources.py
python -B -m reconstruction verify
python -B -m unittest discover -s tests -v
```

涉及旧接口时再按范围启动独立 Python 进程。输出路径必须是新目录。

```sh
python -B tools/legacy_identity.py
python -B tools/legacy_baseline.py artifacts/old-check
```

历史回归入口包含 TSS 配对、Vital、治理、旧合同、变体、审计、主回归与 TSS 快速及集成组。`--only tss` 自动补配对。未运行的长程用例另列。保留 stdout、退出码、耗时、散列与逐项结果。出现失败时整轮返回非零，报告中区分已知失败、新失败和封装异常。审计输出只有完成状态。

静态匹配只说明构造一致。新电路获科学资格需要对应运行、完整窗口和原观察器结果。缺失向量列为未测，不能以离线反演填补原生测量。

## B1 物理工程复核

在项目根目录执行 python -B -m reconstruction regress --evidence /workspace/output --out artifacts/b1-review-01。使用新输出目录。每次修改元件或接线核查静态身份，修改观察器回放受影响的接受点，修改进程保护复核缓冲写盘、密步及异常退出反例。静息工况引用 run246、247 的原生轨迹。历史失败需逐门复现。缺少整包的工况仅复核已归档的积分值。

每次选定真实受激验证前按 docs/B1_FUNCTION_CONTRACT.md 核查输入和启动条件。运行后保存完整原始列、实际窗口、各项资格和归档散列。物理耦合新增时补做相互加载及退化对照。
