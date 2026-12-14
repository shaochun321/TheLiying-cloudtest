# 双站石耳 B、历史 G0 和 recb 联合网络

2026-12-13 已将 run284–289 的装配、端口、求解后端与回归接入项目本体。六项共用 `reconstruction/b1_full.py` 中的 `assemble_full`，使用原电压源和串联 200 Ω 拾取。诺顿候选只在显式请求时生成。历史 run274 在旧求解器上中止，run283 关闭校正写回时复现。两个失败记录独立保留。

## 构建和核对

```sh
python -B -m reconstruction list
python -B -m reconstruction verify full
python -B -m reconstruction build full --out artifacts/dual-01
python -B -m reconstruction regress-full --evidence EVIDENCE --out artifacts/replay-01
```

构建和回归各用一个新目录。默认 build 和 verify 覆盖全部十四个目标。full 只选择六个双站目标，也可使用 full-mixed 等单项名称。旧 build-full 仅复现 run274–279 的历史构建目录，旧 tools/full_series.py 读取当时的后端合同。现行工程使用 build full。

每项都有实际端子表 PORT_BINDINGS.json、几何和运动来源、观测列与模型域范围、输入文件散列和 BACKEND.json。完整网表、激励、World 数据、模型卡与 OSDI 的身份取自历史构建。协议窗和几何取自对应 BUILD.json。参考文件为 reconstruction/protocols/full_reference.json，构造时先生成电路再核对身份。装配函数不读取历史评分。

## 两条并行信号路径

两站在体轴 X 的 ±0.1 m，敏感轴同为 +Y。冻结刚体状态经站点投影、质量块和电容桥产生各站 sensed。站点本地参考为 zero，共同负载参考为 relation_mid。bridge_center 经两个 100 kΩ 电阻连接到两站 tap。拾取与读出采用行为源等效。

| 路径 | 输入和物理连接 | 终点 |
|---|---|---|
| 共同 | sensed 与 480 ms 基线的差经限幅、200 Ω 输出到 hist，接本地正负两组各十个 G0 单元及收集胞体。两站合计四组 | 各站 p_at、n_at 驱动增益 0.4 的差分源，两路经各 200 kΩ 接入 100 kΩ 并联 100 nF 的共同负载 |
| 差异 | 持续拾取端 tap 与 bridge_center 经限幅读出至 port。B1 同时接收本地 port 和 zero，电流交换后经共模适配送入双向 Σ | 保留 p、aqb，两臂分别从 rec 经缓冲形成 recb，驱动对应实际负载 |

hist 和 port 各有 2 MΩ 负载。G0 参与共同路径，差异路径直接取传感端。方向反转按原协议分别验收反转前、后两个窗口，过渡区记录双臂交叠。当前构造覆盖平面双站，陀螺和 Θ 另属旧配对台架。

## 后端接续

`THERMAL-G3_actual_host/native/b1_klu` 保存 run284–289 实际使用的 Linux x86-64 ngspice、构建身份和补丁。构建过程将后端复制到同批次共享的 backend 目录，核对二进制、补丁和模型身份。后续执行器可调用 `reconstruction.full_integration.runtime(folder, os.environ)` 获得命令参数和子进程环境。folder 取导出目录下的单项目录，使用该目录作为工作目录，保留其与 backend 的相对位置。运行前还需具备兼容的 Linux 动态库和执行权限。

B1_SHADOW_ONLY 按环境变量是否存在判断，哪怕写成 0 也会禁用残差写回。runtime 从子进程环境中移除该变量，按冻结记录启用观测和单线程设置。校正仅在试算降低残差时写回。电路使用原 Gear、125 µs 最大步长、原容差和科学门限。工程入口只构建和离线回归，启动计数由原生驱动管理。

## 复现数据与裁决

将 run284 所在证据包与 run285–289 证据包中的相应 run 目录置于同一个 EVIDENCE 下。五份运动轨迹的分片需按编号从 0 开始拼成各自的 `run-N/archive/native-columns.zstpack`，保留同目录索引。regress-full 逐项核对原输入、求解器身份、写回状态、原始工作点、日志、阶次和评分文件。归档按块还原并验证原始行序及 RAW 整体 SHA-256。评分直接读取恢复的全部原生接受点。独立运行回归需要足够内存容纳最大一项约 1.64 GB 的轨迹及评分数组。

| 目标 | 运行 | 时长 | 功能 | 原 5 pC 电荷门 | 共同负载 KCL |
|---|---|---:|---|---|---|
| full-quiet | 284 | 10 ms | PASS | PASS | 低于计量下限 |
| full-common | 285 | 1.15 s | PASS | PASS | PASS |
| full-positive | 286 | 1.15 s | PASS | FAIL | PASS |
| full-negative | 287 | 1.15 s | PASS | FAIL | PASS |
| full-reversal | 288 | 1.60 s | PASS | FAIL | PASS |
| full-mixed | 289 | 1.35 s | PASS | FAIL | PASS |

回归匹配要求原评分逐项相同，包括失败项。原电荷门用梯形法积分。另用 accepted_order.bin 的原步长和阶次对实测膜电容电流递推，端点误差单列为 gear_endpoint_pC。两项结果用途不同。完整独立膜端电流账缺 21 路观测，整网能量未测。模型域覆盖 1664 只 MOS 中的 134 只非 G0 器件。
