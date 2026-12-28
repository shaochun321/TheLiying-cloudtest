# SH1-REVIEW-314 — POST-FIRING RESET PATH / CHARGE ACCOUNTING / RECOVERY

工程封账。累计原生启动 314 次。本项只索引既有离线证据，不更新原评分和母本。未经新的单项授权，不重开精度或再触发试验。

原件为工作区 `output/SH1_REVIEW/SH1_REVIEW.zip`，SHA-256 为 `5b0ce6068dbae083206583992f6edc2a2498a05aa7f3159c9403b6819082d9b8`。已核对包内 HASHES.json、16 份载荷、111 份缓存块的对象散列。归档包不包含全量 RAW。各场实验、冻结、模型、网表、评分、RAW 散列见 identity.csv，块索引见 blocks.csv。

| 实验 | 范围 |
|---|---|
| D3_X_THETA_A200_R2_f · #311 / D3_X_THETA_A200_R2_r · #312 | 音叉各自主方向 ab 与 restored 发放，含其余四臂对照 |
| D4_Z_THETA_G270_f · #313 / D4_Z_THETA_G270_f_ctrl · #314 | 石耳正向与第二动作撤除匹配窗，撤除场无相应发放 |

## 三项分别封存

1. **复位路径**。发放场的 tq 上升、负载跨 10 mV、tq 回落、qb 回升，随后 sh1 沟道电流幅值首次达到 1 nA。此量级标记迟于负载跨越至少 232.6 µs。支持 rec 控 sh1、qb 控 sh2 经 vms 串联参与发放后的膜放电。1 nA 仅描述量级，不能界定精确导通起点。sh1 对首发是否必要、sh2 独立沟道电流均为 UNMEASURED。见 summary.csv、controls.csv。
2. **电荷计量**。#311、#312、#313 工作臂读窗左右矩形积分差绝对值分别约 145.028、145.023、123.917 pC，超过 max(10 pC, 绝对积分的 1%)。复接臂同类超差，保留 consistent=false。主要差值在退流段累积。稀疏抽点不能证明步长收敛，同轨迹膜残差未含全部寄生位移电流。严格物理电荷守恒尚不能判定。见 phases.csv、step_bins.csv、decimation.csv。
3. **恢复与历史**。rec 的特征衰减约 41.00 ms，与 8.2 MΩ × 5 nF 吻合。三个发放场终点 h2 仍约 0.145–0.152 V。完整复位时间、再次发放能力、rec / qb / vms / tm / h2 / op_aqb 的共同再触发条件未验证。原 history_necessity=UNMEASURED 继续保留，与电荷超差分列。见 recovery.csv。

## 数值诊断附注

历史 run189 在 5–20.1 ms 内记录 42,938 次拒步，其中 42,936 次由 80 nF 的 hn_c1 直接限步。run190 的局部行复算、run191 的供电边界对照和矩阵证据支持局部线性残差经历史电荷的非等距 Gear 高阶差分放大。run192 在 run191 同一网表上加入 KLU 残差校正，20–60 ms 恢复到 333 个接受点，中位步长 125 µs。末点为 66.1636833 ms，整段 1,602 行，完整 5.6 s 功能与物理评分 UNMEASURED。

出处为 output/thermal-g3-gyro-{limits-run189,root-run190,supply-run191,refine-run192}-20261203 下的报告和 run192 的 RESULT.json、accepted_time.f64。仅继承区分物理过程、原生求解精度、采样与离线积分误差的方法。当前 sh1 没有被证实同源。原电源域、求解器和历史档案不变。
