# JOINT_ZX 关键接口与能力继承矩阵

**适用范围**　2,878 管 JOINT_ZX 的四工况基线，JOINT.inc SHA-256 为
`dd3fade1820d73bd88114ad18049b40e118ad06e6f3217c45c48164850a712bb`。
右站 r 对应 xy_xplus，左站 l 对应 xy_xminus。实际来源为 D300-N/Rp、RUN301/Tp、RUN302-R1-V2/RplusZ、RUN303/TplusZ，累计启动序号分别为 292、293、295、296。第 291、294 次为保留的工程失败。

## 怎样读这张表

[JOINT_ZX 设计记录](JOINT_ZX.md)第 11–35 行给出接口与原判据，[双站 B1](B1_FULL_RECB.md)记录旧接法。
结合《母本分化与元件构建原则·融合版》第二、三、四节和《母本分化与补偿元件·设计·实现·缺陷·演化》的隔离案例，按连接检查信号、下游需要、实际匹配与复用条件。局部状态和偏置按实例核对，显式共用的输入单列。两份早期文档是设计依据，不能证明硬件实现沿袭了全部旧功能。

表中 OBSERVED 表示原证据覆盖且观察到，NOT OBSERVED 表示有观测条件但没有相应有效事件或输出，UNMEASURED 表示缺少所需激励或对照。静态测试只锁定结构。状态来自已有原生证据，测试通过不提升科学资格。

|连接与依据|原有实现及证据|JOINT_ZX 实际接法|回归函数|现有科学证据与限制|
|---|---|---|---|---|
|X 音叉 → Θ(a) · 低有效保持|RUN185 用先到站 aqb 写入。RUN233 发放时 A 仍在写入|同侧 fork_g0 的 aqb 经 2 MΩ 上拉到本轨、50 fF 对地，接 both 和 fork 的 PMOS 写入栅。stone 和 neither 接各自高轨|test_fork、test_cut_and_load|OBSERVED　Rp、RplusZ 右后左活动，RplusZ 右 A 有效约 362.756–908.774 ms。Tp、TplusZ 的 A 活动 NOT OBSERVED|
|Z 石耳 → Θ(b) · 信号形态与负载|RUN185 对侧 aq 保持约 429 ms。RUN233 由 Σ 的 sigma_p 直驱，峰值 2.996 V|两站正支 p 各经 200 kΩ 至 z_positive，100 kΩ 并 100 nF 对地。每侧 both、stone 接 B，其余接地。共用 B 不能归因到单站|test_frozen_interface、test_cut_and_load|OBSERVED　加 Z 时每站 p 仅一次，约 10.168 ms，B 峰值约 1.282 V。收集胞体次数不可当作 p 次数|
|八套 Θ 写入、读出与偏置 · 局部状态隔离|RUN185 两方向完整臂各 9 次发放，保留写入、切断读出后均 0 次。RUN233 的 theta_core 与本版相同|每臂独立 isolated_bias、rail、h1/h2、tm、trip、tq。h2 同接 37.6 nF 与 mh 栅。切 A 同时停止写入|test_theta、test_fork|OBSERVED　RplusZ 右 both 在线双输入伴随镜像注入及膜充电。A 解除后没有新 p，迟到 B 的历史读出因果作用 UNMEASURED|
|Θ → 各自 load−mid · 测点一致性|RUN185 约 105.77 mV 取自 Cdir。RUN233 约 105.405 mV 取自 Θ 自身负载，发放一次|每套 Θ 的负载以本臂 mid 为参考，100 kΩ 并 100 nF。私有节点不得跨臂并接|test_theta|NOT OBSERVED　四工况均无 tm 越 trip、tq 发放或有效关系负载输出。右 both 负载双差峰约 2.518 pV|
|六个 Z hist → 本站 G0 · 本地参考|旧双站 B1 每站单路 hist 相对 zero 送 G0|各单元输出 200 Ω、2 MΩ 回本站 zero，各经 10 kΩ 汇入本站 hist。前放比较本站 hist 与 zero|test_stone|OBSERVED　RplusZ/TplusZ 前放组端最大差右 0.932 µV、左 0.841 µV。三单元均值配平，独立输入最大差约 0.00356139 m/s²|
|六个 tap → 两级桥 · 分清局部与跨站量|旧 B1 单拾取 tap 对跨站中心|各 tap 对本组中心形成独立 port，同时经 10 kΩ 至站 tap。站 tap 对 bridge_center 读出至站 port，均以本站 zero 作输出参考|test_stone、test_bridge_modes|OBSERVED　本批局部差异与跨站近似对消。单元相对 port 不代表站共同量|
|站 port、zero → B1 → Σ · 跨站极性|B1 RUN286–288 覆盖正、反和反转，历史电荷门结果另存|右信号漏端 space_minus、零参考漏端 space_plus，左站相反。Xs_edge 保留 space_plus、space_minus、space_div 原顺序|test_b1|UNMEASURED　本版主动正反差模激发。旧 B1 方向功能记录不授予本版资格|
|Σ recb → 双向负载 · 同方向触发|旧 B1 双向 recb 各接 load_driver|Xs_edge 的 sigma_f_recb、sigma_r_recb 分别触发 Xload_f、Xload_r，负载回 relation_mid|test_sigma|NOT OBSERVED　本批正反差模 p、q 事件。主动差模带载能力 UNMEASURED|
|两站 p_at、n_at → common_load · 有符号汇聚|旧 B1 两站差分源各经 200 kΩ 送共同负载|每站取 0.4 × (p_at − n_at)，保留站别、200 kΩ 支路及 100 kΩ 并 100 nF 回 relation_mid|test_common|OBSERVED　加 Z 两工况共同负载约 −0.5651 至 +0.5652 V。此路径不能代替 Σ 差模或 Θ 的输出证据|

## 回归入口和变更纪律

- 从仓库根执行 `python -B tests/check_offline.py`。按 [必跑清单](../tests/reference_tests.txt) 比对名称，保留原 60 项，新增 9 项。新增的未登记用例照常运行并列出。缺项、重复、跳过、失败、异常或实际执行数不符均返回非零。归档中的旧清单继续描述原版本。
- [Z 入口测试](../tests/test_joint_z_interface.py) 的 test_reject_accidental_changes 检查 5 组反例。[其他连接](../tests/test_joint_connections.py) 的 test_reject_miswiring 检查 19 组反例。[原专项](../tests/test_joint_zx.py) 仍检查消融和桥的数值响应。反例仅改内存中的器件卡，须先确认替换命中。24 组子例不计为 24 个独立测试方法。
- 以后改变输出端、极性、工作幅度、时窗、负载、消融方式或评分测点时，先列明受影响的行、原案例与新证据需求。给新接法配一条能检出旧错接的反例。受影响的能力在新版本中待验证，保留原基线历史结果。用例改名或删除时同步解释清单差异，避免直接用当前发现结果覆盖基准。
- 本表所列完整离线入口覆盖仓库 tests/。旧 regress 命令只选两个测试文件。离线通过不产生新启动授权，也不证明每次历史冻结都做过全套回归。

## 证据定位

- ZX_303_INHERITANCE.zip 中的 check/evidence/RUN185.csv、arm_diffs.json、RUN233.json、interfaces.txt 与 cases.json 支持旧版消融、测点及四组身份核查。旧 B1 的 RUN286–289 原 5 pC 门失败记录保留。
- RUN303.md 第 1–3 节与 front_events.json、theta.csv、channel_windows.csv 记录现有四工况裁决。CHARGE_REVIEW.md 第 4 节仅对该条 RplusZ 采样轨迹给出电荷界。上述历史文件作为证据引用，默认离线测试不下载 RAW。
