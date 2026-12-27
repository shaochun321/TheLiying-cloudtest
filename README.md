# 丽映 · 方向链路与 B1 的统一构建

这里保留历史母本、现行物理模块和同一个装配入口。独立复核可以从下方三个命令开始。它们只读源文件，不调用 ngspice。

```sh
python -B tools/check_sources.py
python -B -m reconstruction verify
python -B -m unittest discover -s tests -v
```

本次实测环境为 Linux CPython 3.12.14。依赖版本写在 `requirements-integration.txt`。如需本地复现，进入含本文件的项目根目录，在独立 Python 环境中执行 `python -m pip install -r requirements-integration.txt`。构建过程只读取 Linux OSDI 的字节，不能据此推断其他平台原生可运行。

## 一个入口，十四个固定目标

```sh
python -B -m reconstruction list
python -B -m reconstruction build --out artifacts/build-01
python -B -m reconstruction build full --out artifacts/dual-01
python -B -m reconstruction build full-positive --out artifacts/positive-01
```

使用新目录。每个子目录有网表、激励、模型卡、OSDI、端口绑定和构建记录。B1 同时带原 World 状态、运动来源和观测合同。`INDEX.json` 汇总本批身份。`verify` 逐项核对冻结来源，`build` 只在整批通过后发布到新目录。这里没有实验队列启动命令。

| 目标 | 电路和输入来源 | 资格范围 |
|---|---|---|
| full-quiet、full-common、full-positive、full-negative、full-reversal、full-mixed | run284–289 的双站 B 持续入口、历史 G0、B1 与 recb 带载网络 | 静息和五项运动功能通过。原电荷门在后四项运动中失败。详见 [双站回归](docs/B1_FULL_RECB.md) |
| paired-yaw、paired-plane | run232、233，分别引用 run229、230 的两点比力和陀螺解调激励 | 旧台架已有配对结果。本轮核对路径迁移和完整构造 |
| quiet-246、quiet-247 | 同一 B1，共模完整输入的 0.5 ms、10 ms 静息截段 | 已有短窗工程证据 |
| b1-common、b1-positive、b1-negative、b1-mixed | 沿用 run237–240 对应的运动历史，采用恢复后 B1 观测 | 全程仅完成构建，科学未测 |

## 一份物理定义的归属

- `THERMAL-G3_actual_host/vestibular_rebuild` 保留原物理前端。新入口复用其中的刚体站点投影、质量块方程和电容桥。`reconstruction/cells/stone.json` 显式保存 run213 的台架几何和读出参数。
- `reconstruction/cells` 存元件，`circuits` 存接线，`compose.py` 装配两族电路。`protocols` 存采集、分析卡和工作点就绪条件。`cases.json` 仅描述输入和协议。`verify.py` 负责端口展开与对照。
- `reconstruction/origins.json` 保存旧身份及窗口。`frozen.json` 来自历史原件。工况目标、散列和历史成败均不参与元件计算。
- `legacy` 是从三个原包核对恢复的旧 Python 源码。运行集中在临时副本。它的治理、学习、熵指标没有接入新电路。`skills/*/SKILL.md` 是四份适配后的工程指南，同目录保存历史参考，未安装到全局代理。
- `docs/INTEGRATION.md` 解释证据范围和冲突。`docs/ASSET_INDEX.json` 提供原包及文件级散列。归档包可独立复现静态构建和所列 Python 验证。双站目标使用 native/b1_klu 中固定的 Linux x86-64 后端。原始轨迹与旧实验环境独立保存。

## JOINT_ZX 设计文档索引

- [母本分化与元件构建原则（融合版）](docs/MOTHER_PRINCIPLES.md) · 分化层级、连接预算和复用次序
- [母本分化与补偿元件的设计、实现、缺陷、演化](docs/MOTHER_EVOLUTION.md) · 局部补偿和实例隔离的历史案例
- [JOINT_ZX 母本分化登记、连接级预算与设计差异裁决书](docs/JOINT_ZX_DECISION.md) · [关键接口与能力继承矩阵](docs/JOINT_ZX_INTERFACES.md)

## 双站离线回归

在项目根目录运行以下命令。将 EVIDENCE 替换为含 run-284 至 run-289 子目录的证据根目录，每项需含完整 archive。程序依次恢复六份原始数据，复算历史评分和实际 Gear 阶次。命令成功表示复现原裁决，具体的功能与电荷结论分别见 REPLAY.json。

```sh
python -B -m reconstruction regress-full --evidence EVIDENCE --out artifacts/replay-01
```

## 复核旧母本

```sh
python -B tools/legacy_identity.py
python -B tools/legacy_baseline.py artifacts/old-01
```

第二条命令按顺序启动九组旧 Python 检查，生成 `results.json` 和每组日志。可用 `--only tss` 只做版本配对和 TSS 非长程组。旧合同或变体门存在失败时进程返回非零，按项目查看报告。组件清点只能说明可见性。顶层 pytest 默认仅发现 `tests/`，避免自动收集旧长程实验。

## 双侧复合站离线候选

`python -B -m reconstruction bilateral --out artifacts/bilateral-01` 生成安装地址、负载接线、石耳激励和音叉局部机械输入。详见 [双侧设计及验证边界](docs/BILATERAL.md)。该入口独立于十四个冻结目标，不生成音叉测量结果。若已有 `artifacts/full-final/REPLAY.json`，一并列出历史窗口覆盖。

### 三感受器组装配

在仓库根执行 `python -m reconstruction build-triads --mechanics ../output/fork_triad_20261214 --out /tmp/triads-new`。输入为 MOUNTS.json 与 36 个机械 NPZ，输出须为新目录。命令校验右 Y 石耳冻结文件并生成左右 X 音叉台架，不调用 SPICE。冻结依据见 reconstruction/protocols/triad_freeze.json。原生结果复核入口为 reconstruction.triad_review.review(root, baseline, out)，参数分别为三石耳原生目录、N=1 评分目录及新 JSON 路径。原实验归档不覆写。

## 阶段 D 后续研究

- [RECOVERY-01 · 物理组织的恢复状态、活动容量与再次发生条件](docs/RECOVERY_STATE.md) · [实际 RAW 列映射](docs/RECOVERY_COLUMNS.csv)。议题已登记，限既有数据只读分析。下一次评审从四项可分辨边界和证据缺口开始。
