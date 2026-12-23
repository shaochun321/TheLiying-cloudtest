# 温感 / 石耳 / 音叉 G0 继承与可用端口矩阵

**用途**　按真实父端核对四条模态内基础边。`引出` 表示冻结定义有外部引脚或构造器返回此节点。`内观` 表示层级观测可见，不能直接作为外部接线。`缺支` 表示本站没有这套物理支路。`可取` 只判断现有父端及逻辑极性，接入后的工作点、驱动与科学资格另计。[跨代裁决和历史合同](G0_LINEAGE_AUDIT.md)

## 1　按模态和站址登记

|项目|温感 G3 · N-RC 母本与 RUN179 暖边|石耳 · JOINT_ZX 左右 Z|半规管 · JOINT_ZX 左右 X 音叉|
|---|---|---|---|
|感受器到前放|热环境经双向热 RC、NTC 与下拉得到 s，含自热。前放比较 s 与本地均值 m，再经限流差分对|各地址的 +Z 比力 m/s² → 质量块、差容、sensed → 扣本单元 480 ms 基线 → 有界 hist 驱动。前放比较站 hist 与站 zero|两侧安装法向相反。各叉实际机械历史 → 独立解调 rad/s → 相对站 zero 的 `(vsrc/6)×demod` → 站 port。前放比较站 port 与站 zero|
|单感受器|常规每站一个热换能前端，按极性派生 G0。镜接选项改变来源地址|N=1 时一路换能驱动一个站入口。早期 paired 用正支，B1 版本有正负扩展。不同版本的 `port` 含义须按实例核对|早期 paired 一路陀螺端通过 200 Ω、2 MΩ 回零负载进入一个正支 G0|
|三元与群体|构造器可建四站、多极性，RUN179 取暖感 1、2 站。未见同型三元前端。每支十单元属于神经群|每站 3 个独立换能器，各 200 Ω 输出、2 MΩ 回本站 zero，各经 10 kΩ 汇到一个站 hist。每站共用一套 765 管 G0，正负各十单元及各自收集端|每侧 3 个独立解调源，各 200 Ω 输出、2 MΩ 回本站 zero，各经 10 kΩ 汇到一个站 port。每站一个十单元正支及收集端，两站共 790 管|
|正负覆盖|暖通道源/汇 `dA/nB`，冷通道 `dB/nA`。构造器支持两路，RUN179 仅暖边|正支 `ya/zb`，负支 `yb/za`，同一前放、独立膜与整形。两侧均为 +Z。`xy_xplus` 是右站，`xy_xminus` 是左站，地址后缀与活动正负独立|解调有正负，每侧只实现 `ya/zb` 正支。左右正支的先后与转换可测。每侧负支缺失，左右活动可能重叠|
|能直接选的活动端|构造器按 `G[(pol,site)]` 返回 `a=op_aq`、`ab=op_aqb`、`p=op_p`、`pb=op_pb`、`trace=op_at`，N-RC 另返 `qb=col_qb`|每站正支 `p`、`aqb`，另有 `p_at`、`n_at` 两个模拟端。无负支 p 或 aqb 外脚|每站仅正支 `p`、`aqb`。`gyro_port` 为连续输入，不能当 G0 输出|
|未引出的状态|十路膜压、恢复态、束迹、收集膜压、`op_ad` 等未进入返回字典。平铺网表能命名的内部节点不自动成为承诺输出|内观正负 `e1…e10_vm/q`、`col_vm/q`、`op_aq/ad` 及负支 `op_p/aqb` 等。`front_x_m` 与前放内部参考、复位、偏置及延迟节点均留在本地|内观正支膜、收集端、`op_at/aq/ad`、`front_x_m` 等。本站负支无相应物理状态|
|端口已有消费者|温感 Θ 以先站 `col_qb` 写历史，后站 `op_aq` 读出。Σ 用各站 `op_aqb` 注入空间网络。该例的三种信号应分别追踪|正支 p 已接共享 `z_positive`。正负 at 进入本站差分受控源。正支 aqb 设有监测负载。独立连续拾取见第 4 节|`aqb` 驱动同侧 both、fork 两个 Θ 写入栅及监测支路。`p` 已出脚并保存，未见其在现版顶层驱动关系栅或外置的同款监测电阻|

**命名核对。** `op_p` 的末尾 p 指高有效进入脉冲，`front_p` 中的 p 指正支。`aqb` 是同一活动的低有效表示，不能当负极性感受器。`p_at` 是正支模拟迹，非 p 的第二份逻辑输出。三元两模态共十二个物理感受器，组合后只有四个站级 G0 实例。单元地址可以追溯，无法从站级事件唯一反演三路来源。

## 2　冻结端子和供电回流

以下按 `/workspace/output/joint_zx/JOINT.inc` 实际引脚顺序，文件 SHA-256 为 `dd3fade1820d73bd88114ad18049b40e118ad06e6f3217c45c48164850a712bb`。`Z` 代入 `xy_xplus` 或 `xy_xminus`，`X` 代入 `r_fork_x_gyro` 或 `l_fork_x_gyro`。

|引脚号|石耳 `Xg_Z`|音叉 `Xg_X`|物理角色与负载|
|---|---|---|---|
|1|`Z_hist`|`X_port`|入口。两者各保留 2 MΩ 与 2 µF 的内部 4 s 慢支路，前放第二栅接 10 脚。三路汇聚须按支路压差核流，理想均值仅供参照|
|2|`Z_p`|`X_p`|正支高有效进入事件。Z 有 2 MΩ 与 50 fF 对地，另有 200 kΩ 至公共 B。X 只按原实际连接计载|
|3、4|`Z_vsrc / Z_rail`|`X_vsrc / X_rail`|每站独立 DC 3 V 源，1 Ω 至本轨，10 µF 对 0。源端与负载轨分开，三单元共享本站电源边界|
|5、6、7|`Z_rest / Z_thr / Z_por`|`X_rest / X_thr / X_por`|静息参考、`vthr` 和 `por_hold`。内部 `vthe`、`por_ok`、`iref_n`、`irefp_n` 未在该 G0 声明中引出。`thr` 不能代替所有动态比较阈值|
|8|`Z_aqb`|`X_aqb`|正支低有效保持。各 2 MΩ 上拉到本轨、50 fF 对地。X 另有写入栅。新扇出会改变动态负载|
|9、10|`Z_mid / Z_zero`|`X_mid / X_zero`|mid 为本站 rail 分压中点。zero 由本站 `1.9×vsrc/3` 给出，供前放比较和换能回流。两者均区别于电气地 0|
|11、12|`Z_p_at / Z_n_at`|无|Z 各为 5 nF 储能迹，现有差分源感测，未加专门监测负载。其高阻感测不证明另接电阻或栅仍不扰动|

- **温感供电。** RUN179 的 `bench.cir` 用共用 0–20 ms 升至 3 V 的 vsrc、1 Ω、10 µF，站与对照支路共享 vdd、vrest、vthe、vthr、vmid、偏置及 0。构造器 `params.py` 的默认 `R_INT=10 Ω` 不可覆盖该实跑卡值。热回路必须另认热流与电功率。
- **关系供电。** JOINT_ZX 四站独立，`Xbias_relation` 供 B1 和空间接收侧，八套 Θ 每臂各有 `isolated_bias`。参考栅由对应偏置实例接入。Θ 的负载回各臂 mid，Σ 两负载和共同负载回 relation_mid，公共 Z 的 RC 回 0。源、轨、偏置、输出和返回路径须成对追溯。共地及行为源仍在，独立源不等于能量账闭合或无串扰。
- **跨版反例。** RUN218 的 G0 只引出 p 与部分电源参考。RUN224 增加了 aqb、mid，主臂负载参考栅仍缺来源。RUN226 局部接回参考后恢复负载响应。不能仅凭子电路同名推定引脚齐全，更不能将任一站 zero 或 mid 代接电流参考。

## 3　脉冲、保持和限幅所处的位置

|档案或实例|脉冲及储能时间尺度|证据口径|
|---|---|---|
|温感 RUN179 暖边|均值 2 MΩ × 1 µF = 2 s。膜 100 nF、漏阻 1 MΩ。输出迹 10 kΩ × 100 nF ≈ 1 ms 充电，22 MΩ × 100 nF = 2.2 s 泄放。延迟 1 MΩ × 0.33 µF = 330 ms|母本参数注释的进入脉冲约 0.23 s 属设计值。未从 RUN179 报告取得实测脉宽。其两站 G0 首事件为 12.630402、15.605097 s，不能代作宽度|
|两种前庭母本共同正支|5 nF × 1 MΩ 膜漏时间约 5 ms。束迹与输出 at 的名义充电 50 µs、泄放 110 ms。aq 到 ad 的延迟 RC 为 16.5 ms|`col_qb` 打开充电，`at` 整形成 `aq` 与 `aqb`，`aq` 和延迟反相信号生成 p。多拍续充、阈值、MOS 导通和负载决定实际宽度。RC 值不直接等于活动时长|
|RplusZ 两站 Z|各站 p 高窗 408.884851–419.052358 ms，宽 10.167507 ms。aqb 低窗 408.884702–1138.672131 ms，约 729.787 ms|每站正负收集端分别 33、49 拍，正支 p 各 1 次。TplusZ 同样各有 1 次正支 p。Rp、Tp 两站正支 p 均无事件。Tp 的模拟 tap 仍有变化|
|RplusZ 右 X|p 高窗 362.756536–372.924489 ms。aqb 低窗 362.756388–908.774336 ms，约 546.018 ms|本侧收集 24 拍、十单元均参与，正支 p 仅 1 次|
|RplusZ 左 X|p 高窗 830.843990–841.011662 ms。aqb 低窗 830.843843–1376.712167 ms，约 545.868 ms|本侧亦收集 24 拍。左右保持重叠约 77.9305 ms。独立音叉 RUN297 的 77.961 ms 留在原工况|

时间取既有 `front_events.json`，低有效端按活动开始与结束解释。右 X 先写、左 X 以 p 到达的候选配对中，左 p 在右 aqb 释放前约 77.930 ms 已开始，且在释放前结束。即使用现存时序也只能看到重叠条件。两站 Z 正支同刻进入，缺少独立可辨先后。负支收集发放不提供负支外脚的进入时间。

## 4　石耳三条路径分账

|路径|源、接线、终点|可认定的事实|
|---|---|---|
|G0 后的有符号活动|站 hist → 双极性 G0 → `0.4×(p_at−n_at)` 对 relation_mid 的受控源。两站各经 200 kΩ 至 common_load，100 kΩ 并 100 nF 回 relation_mid|加 Z 工况约 −0.5651 至 +0.5652 V。两种极性可见，汇聚后失去单站归因。受控源承担驱动，迹电容直接带载能力未测|
|G0 后的正支进入事件|两站正支 p 各经 200 kΩ → `z_positive`，100 kΩ 并 100 nF 回 0 → 两侧 both、stone 的 b，四个栅共用|RplusZ 实测峰 1.282014 V，另一站保持低且仍接入时单站同形峰估计约 0.641 V。公共 B 不能定位触发站|
|**绕过 G0 的连续 B1**|sensed → 对本站 mid 的拾取 → 200 Ω 到 tap。每单元以 100 kΩ 到本站中心，局部 port 读相对差。**从 tap** 再各经 10 kΩ 汇到站 tap，站 tap 各经 100 kΩ 接跨站中心。站 port 相对本站 zero 读出，经 200 Ω、2 MΩ 至 B1 信号栅，另有 zero 栅|右信号漏端 space_minus、左信号漏端 space_plus，零参考相反。`Xs_edge` 内 `Xcm` 取 space_plus 与 space_div，适配后双向接收，recb 各自带载。本批见局部变化、跨站近似对消，未见正反差模 p、q。主动差模 UNMEASURED|

局部 port 只报告单元相对本站的偏差。无论局部 port、站 port 或桥中心怎样变化，都不能据此计作 G0 事件。右 Y 的 RUN295 是独立例证，三路连续 port 峰峰值约 81.37、40.71、40.71 mV，而组 hist 仅约 14.84 µV 峰峰值，收集端零发放。

## 5　四类模态内基础边的父端裁决

先按 [母本原则 Step 0](MOTHER_PRINCIPLES.md#L101) 查现有端子。下表只登记候选来源，不给出新接线版本。**Θ 的 a 接 PMOS，低有效写入。b 接 NMOS，高有效读出。** 若 B 要表达持续活动，`aqb` 的静息高电位会产生错误门控，不能直接使用。`at` 是有负载敏感性的模拟节点，也不能直接按高有效整形端认定。

|边与物理问题|所需父端|现有引出端能支撑什么|阻断点与本批裁决|
|---|---|---|---|
|石耳 Θ · 跨站同极性先后|保留两站身份，先站活动保持 → a，后站独立进入事件 → b。反向需交换站序|正支 `Z_i_aqb` 与 `Z_j_p` **可取**。如后站需高有效保持，则正支 `op_aq` 为内观|现装公共 B 混站。加 Z 时两站正支几乎同步，缺少独立先后和迟到事件。现有共享驱动有实测电荷缺口，单站直驱资格未知|
|石耳 Θ · 单站正负反转|同站正写负读及负写正读，须能分别标记两支活动|两支 `p_at/n_at` **可取模拟迹**。正支有 aqb 和 p，负支的对应整形端均为**内观**|任一方向均缺一侧匹配的外引整形端。负支有发放不等于已能从外脚消费。长保持重叠与强驱动下迹顶棚均会影响先后分辨|
|石耳 Σ · 有地址的空间对|同一极性两站的同时活动，或每站各自的正负活动差。先保留站别，再比较|两站正支 aqb **可取**，与早期 `sigma_single.inc` 的两路低有效注入同型。双极性连续候选可取各站 p_at、n_at|现装 `sigma_double.inc` 使用空间节点，前端由 B1 驱动。模拟迹已接受控源感测，直接新增负载、共同饱和和差模分辨未获证。对称输入下主动正反差模 UNMEASURED|
|音叉 Θ · 左右换向先后|右保持写、左事件读及反序，保留各站物理法向。若题目是同站正负反转，须有同站两支|`X_R_aqb` 配 `X_L_p` 及反序在引脚与逻辑极性上**可取**。两侧 `op_aq` 及 `op_at` 都为内观|现装音叉 p 未承担当次 Θ(b) 负载，能否驱动未知。RplusZ 换向仍重叠，无法判定 A 解除后的历史读出。同站负支**缺支**|
|音叉 Σ · 对置空间对|同时保留左右两份有地址活动。完整 `opposed_rotation` 要有方向可解释的有符号活动和真实有限负载|左右 aqb **可取**，可描述本地正支占用。两路 p 仅标进入。若问题限定为正支占用差，源端已齐|每站无负支与外引双极性迹。两侧法向相反仍可能同处保持期，双方同高或同低均不能恢复连续角速度符号与幅值。`opposed_rotation` 仍为 PROPOSED，带载空间边未装|

**对表中驱动与饱和的判别**

- 现版 RplusZ 右 both 的真实停止点是膜未越 trip。408.000–421.918108 ms 的 75 nF 膜需净增量 18.439205 nC，按膜压增加约 12.414607 nC，缺 6.024597 nC。此时 A 仍在写入。该结果约束特定共享 RC、栅负载与本次时程，不能转写成所有 p 的通用能力上限。RUN223 的 p 由 Σ 产生，原条件下能驱动一拍。
- 限幅可能分别发生在换能器的 `tanh`、前放尾流、群体招募及迹整形。十单元全部参与只说明此窗招募数已到上限。一次 p 可以伴随数十次收集发放，单看 p 计数无法定位前级饱和。两侧同时保持也可能令占用差接近零。对未测的幅值裕量、扇出与读扰一律保留未测。
- `theta_core` 的 h2 电容与 mh 栅共节点，外部切 a 会同时改变写入。已有四臂可以区分输入依赖性，不能完成保写入而仅切历史读出的干预。h2 状态已观察，A 解除后剩余历史参与迟到 B 的因果作用仍为 **UNMEASURED**。
- 本版两站音叉 aqb 和公共石耳 p 混接的 Θ 只登记为既有跨模态探路。下一生成深度的父端要追到各模态已产生的 Θ 或 Σ 关系活动及其负载证据。现有八臂与 B1 的结果各自保留。

## 6　逐线复核入口

|核对对象|路径与定位|
|---|---|
|温感|[构造器第 45–130、188–251 行](../THERMAL-G3_actual_host/execution/thermal_g3_q1/netlists/build_thermal_g3.py#L45)、[发生端第 18–32 行](../THERMAL-G3_actual_host/execution/thermal_g3_q1/netlists/occurrence_port.py#L18)、[参数](../THERMAL-G3_actual_host/execution/thermal_g3_q1/netlists/params.py#L124)。`/workspace/output/thermal-g3-sigma-run179-20261130/` 下 `bench.cir` 的 `rint`、`cgw1_op_tc`、`nhsw1_sw`、`nthw12r_st_mp`，以及 `THERMAL_SIGMA_12.inc`、`RUN179_REPORT.md`|
|母本与单站|[compose.py 第 14–83 行](../reconstruction/compose.py#L14)、[positive](../reconstruction/cells/g0_positive.inc)、[negative extension](../reconstruction/cells/g0_negative_extension.inc)、[paired 模板](../reconstruction/circuits/paired.inc)。`JOINT.inc` 第 3–108、547–605、814–844、1287–1336、1816–1921、2360–2415 行|
|三元与实际引脚|[triad.py](../reconstruction/triad.py#L54)、[fork_triad.py](../reconstruction/fork_triad.py#L52)、[joint_zx.py](../reconstruction/joint_zx.py#L39)、[bilateral.py](../reconstruction/bilateral.py#L85)。`JOINT.inc` 第 2629–2658、2756–2806、2807–2965 行。`/workspace/output/joint_zx/BINDINGS.json` 与 `/workspace/output/joint_preflight/COLUMNS.json` 分别查接线与观察列|
|接收和回流|[Theta](../reconstruction/cells/theta.inc#L1)、[早期单向 Σ](../reconstruction/cells/sigma_single.inc#L1)、[双向 Σ 母本](../reconstruction/cells/sigma_double.inc#L1)、[共模适配](../reconstruction/cells/cm_adapter.inc)、[偏置](../reconstruction/cells/bias_body.inc)。两版均名 `sigma_pair`，须以实际引脚为准。冻结 `JOINT.inc` 第 1763、1798–1815、2659–2669、2799–2805、2876–2883 行|
|实测与静态预算|`/workspace/output/triad_native_20261214/TRIAD_NATIVE_REPORT.md`、[独立音叉、Mixed 和接口](JOINT_ZX.md#L7)。`/workspace/output/ZX_303_ANALYSIS/` 下 `front_events.json`、`recruitment.csv`、`RUN303.md` 和 `/workspace/output/ZX_303_CHARGE/CHARGE_REVIEW.md`。单站估计取[原裁决书第 66–67 行](JOINT_ZX_DECISION.md#L66)，甲乙丙方案继续暂缓|
