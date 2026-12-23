# 前庭方向链路恢复：阶段 A–B 物理关系合同、按需接口与技术债继承规格书

**版本 AB-1　｜　离线设计裁决　｜　阶段 C 待审批**

现有账本截至 RUN303 累计 296 次原生启动。本件新增 0 次。保留 G0_Z_SIGMA_DRAFT 全目录为静态附件，原 1,740 管单向样件无启动许可。没有生成新网表、镜像 PWL 或运行队列，没有改写母本、冻结文件、评分和 69 项离线套件。

**建议批准的设计边界**　四条基础关系先共用一个按需的父端约定。每个模态只取本站正支的低有效活动保持 aqb、高有效进入事件 p。空间边用两站保持驱动同一条有阻抗的边，两个独立接收器读相反符号。时间边分方向使用先站保持写入、后站独立事件读出。左右互换代表站序，正负支代表本站感受极性，两者分别记账。用现有端口即可提出这四项有限命题。四项在新负载下的原生资格均为 **UNMEASURED**。

**最重要的三项裁决**

1. 石耳 Σ 需要双向接收和独立镜像运动两者。原 xy 的首峰只干净挑战左强方向。若只把左右接线对调，可检验电路方向，仍缺同一物理站、同一接线条件下的反向运动证据。
2. 两种 Θ 均取消多站无源共享 B。先做单源事件预算，保留双电容和工作臂原拓扑。旧电流峰即使平铺整个脉冲，计算余量也很小。迟到时 h2、实际电流及脉宽共同决定可行性，当前不能签发越阈保证。
3. 单测保留脉冲带载，阶段 E 预留两向 Σ 低有效保持、同向 Θ 高有效保持。须分别验证保持是否跨窗、冲突是否压制、负载是否改变父端。暂缓旧 Z→跨模态 Θ 的甲乙丙方案。

## A1　关系对象、端口与可认定范围

方向约定为 R＝右侧 +X 地址，L＝左侧 −X 地址。f 表示 R 强的空间读出或 R 先 L 后的时间读出，r 相反。该方向配对供后级验证，未赋予外部运动方向真值。对 X 音叉，方向还须沿安装坐标、解调、前放、G0 逐级核符号。

|基础边|先用的真实外脚|需留的关系端与负载|只可回答的命题|暂不要求|
|---|---|---|---|---|
|石耳 Σ|Z_R.aqb、Z_L.aqb 同时接注入栅|两向各 vm、h、q、p、pb、load，另留 aqb|两站正支占用差经真实阻容传输能否分向带载，共同占用能否抑制|负支、B1、跨模态信号|
|石耳 Θ|f 用 Z_R.aqb→a、Z_L.p→b，r 用 Z_L.aqb→a、Z_R.p→b|每向 h1、h2、tm、trip、tq、内置 load，另留 aq|两站同极性活动有先后且先站退出后，历史能否使新事件生效|单站正负反转另立命题|
|音叉 Θ|f 用 X_R.aqb→a、X_L.p→b，r 对调|同上，分开登记在线与释放后读出|对置安装的两站正支能否在换向间隔中传递历史|不要求每站都有负支|
|音叉 Σ|X_R.aqb、X_L.aqb 同时接注入栅|与石耳 Σ 同形，另计左右重叠与退出|对置正支的推挽占用能否通过空间边分向影响负载|同轴角速度梯度、每站全符号重建|

**父端账。** 每侧三元 3 mm 布置，各单元 200 Ω 输出、2 MΩ 回本站 zero、10 kΩ 入本站总线。Z 六个独立质量块、差容、480 ms 基线及非线性换能进入两套 765 管 G0，比较 hist−zero。X 六个独立机械历史和解调进两套正支 G0，合计 790 管，比较 port−zero。两者各保留 4 s 慢支。按各 10 kΩ 两端压差积分，保留每单元地址。单元、站均值、站电压、收集拍数、p 次数、aqb 时长及负载分别报告。Tp 有模拟变化而正支 p 静默。Rp/Tp 组均值配平，跨工况单元最大差 0.00356139 m/s²。

**外脚与新增负载。** 两种 G0 的第 2 脚 p、第 8 脚 aqb 已出脚。Z 的 11、12 脚 p_at、n_at 为储能迹。aqb 低态代表正支活动。Z 负支 p、aqb 已有内部电路，若以后验证同站正负先后，须新建局部端口映射并审查外载。X 每站目前缺负支，若以后要求单站有符号活动，须另行补建负支和重新核对前放扇出。禁止以另一侧静默代替本站负支。既有 Z 的连续 tap→两级桥→B1→适配器→Xs_edge 绕过站级 G0，另作连续量参照。旧共同 at 差分负载、公共 z_positive 和 B1 均不参加本版四项独立台架。隔离后的父端负载变化必须显式列差。

**物理边界。** 每站独立 3 V 源、1 Ω、10 µF、本轨 rest、thr、mid、zero、POR 和偏置，zero 约为 1.9×vsrc/3。关系臂独立偏置及源轨，回流共 0。mid、zero、0、iref_n 不能互代。每一方向每一消融臂各留独立储能与负载。拟议 Σ 同一臂的两个接收器共用该臂偏置和边，记录同轨扰动。独立台架与将来合装分别报扇出和电源变化。仅初始 920 个共同原生时刻支持旧 Rp/Tp 供电一致，活动期不作等价假设。

## A2　两类 Σ 共用的物理合同

### A2.1　双向读出与断边

选用温感 G3 的同边反读法。沿用草案 sigma_single 的两套低有效注入器。右接 plus，左接 minus。plus 经 200 kΩ 至 div，再经 800 kΩ 至 minus。每端 5 nF 到地、1 MΩ 回本臂 mid。div 显式对地 1.05 pF。每方向一套独立 OTA、膜、动态阈值、复位、整形与负载。

|方向|OTA m1 栅|OTA m2 栅|优先充电条件|应核查的抑制方向|
|---|---|---|---|---|
|f|plus|div|plus 高于 div，右单侧占用|左单侧占用|
|r|div|plus|div 高于 plus，左单侧占用|右单侧占用|

每个感测节点新增另一只 10 µm × 2 µm 栅。先保持两端注入一份，避免把父端负载加倍。两向共用 200 kΩ 感测段，注入点并无对称双抽头，方向增益、共模范围、门电容和恢复必须分别测。原件缺反向读头，拟按同一接收器器件卡复制、仅交换差分输入，另定局部名字。JOINT 的同名 sigma_pair 有适配器、另一偏置接口和 recb，不能整块替换。

- **full / open / restored** 三臂同时接相同父端。open 仅去 div 到 minus 的 800 kΩ。两套注入、两只 5 nF、回中电阻、200 kΩ、div 寄生、两个读头、各自整形与负载均保留。restored 是另一个完整实例。方向读头交换可作后备接线检查，不改变源端。保留 open 瞬态和残余电荷，不假定 div 瞬时等于 plus。
- **必要证据**　按原生时间记录双站 aqb、注入 Id 和端电压、I200＝(plus−div)/200 kΩ、I800＝(div−minus)/800 kΩ、两者积分与 div 储量变化、两向 OTA 净注入、vm−h、q、p、pb、aqb、load−mid 和分轨供电。open 的缺支为拓扑断开。保留感测位移电流。若 open 仍有等效有效输出，或 restored 不能重现 full，暂停传输因果资格。
- **扇出**　每站 aqb 驱动每臂 3 个栅，三臂 9 栅、几何面积约 9 µm²。2 MΩ 上拉到本轨在低态约 1.50 µA，另有内外各 50 fF 对地。增加第二读头只加载边。若器件卡完全照搬，每臂 11 偏置＋14 注入＋2×36 接收＋2×(2 反相＋7 驱动)＝115 管，Z 约 1,875 管，X 约 1,135 管。均为拆分预算，实际数量待 C 展开。未计 Cdir、额外诊断或合装。

### A2.2　石耳 Σ 的无前史对照

**必须有独立的 −xy 才能给出两个方向各自的无前史运动裁决。** 保持安装、敏感轴、零点、重力、读头和评分方向不变。利用现有 xy 全长 World 在同一时刻作镜面对称核对。令 S＝diag(−1,1,1)，位置、力、平移加速度按 S 变换，角速度、角加速度及力矩按 det(S)S 变换，姿态矩阵在同时变换两套坐标时取 SRSᵀ。先确认惯量、初态、边界及重力在此反射下相容。若不满足，须另审镜像物理力与力矩下的 World，不可把旧 PWL 整列取负。六处固定地址逐点投影，反射配对为 Rᵢ↔Lᵢ。不得同时再交换硬件引线。

对 z＝0 的点，f_z＝f₀z＋x(−α_y＋ω_xω_z)＋y(α_x＋ω_yω_z)。两组均值相减得 Δf_z＝0.2(−α_y＋ω_xω_z)。3.075 s 的 xy 有 α＝(8,8,0) rad/s²，ω＝(0.3,0.3,0) rad/s。镜像改为 (8,−8,0) 和 (0.3,−0.3,0)。六路按地址复核后再考虑生成输入，本件只给静态目标。

|独立条件|物理挑战|预测的主要臂|能判与不能判|
|---|---|---|---|
|xy 全 0–3.75 s|首峰 R/L 9.00665 / 10.60665 m/s²，Δ＝−1.60|r；f 应受抑|先查左 aqb 独占及电流方向，再查 r 输出|
|−xy 全 0–3.75 s|镜像首峰 R/L 10.60665 / 9.00665，Δ＝+1.60|f；r 应受抑|同接线、独立静息史下的右强挑战。尚无新输入文件|
|TplusZ 全 0–2.4 s|旧双站 aqb 同在 0.408884637–1.138674525 s 有效|双向应抑制|仅新台架确有两站共同注入时可判主动共模。检查前后沿泄漏及负载|
|各自静息前段|查两站、双膜、整形和负载初态|均静默|不能代替有活动共模。yaw 只作档案参照|

**首峰归因窗。** xy.csv 在 3.075 s 给出 R/L 的 hist−zero 估计 −542.46 / +542.46 mV。3.1325 s 右侧已转正至 +2.75 mV，机械差仍约 −0.2055 m/s²。取 [3.000, 3.130] s 作保守首段，若实际前放先翻号、第二父端进入或异常基线更早出现，取更早边界。首段前须确认 POR 释放、无先前收集与保持、膜及负载安静。以真实占用和有向注入为起点，不要求 3.075 s 恰好发放。跨界响应保留全迹，单列延迟与混叠，无法排除后续输入时不计干净首峰成功。

3.15 s 机械差已归零，右侧估计仍 +90.36 mV。3.19–3.54 s 的 141 个旧窗采样点均值差为零。该段查 480 ms 基线回弹、保持重叠与边上存量。3.625 s 次峰虽达 +1.60 m/s²，已有前史。3.75 s 末点只判已覆盖的尾段。前放值来自静态估算，尚无该台架 aqb 或 Σ 实测。旧 2.4 s 终点无法覆盖 xy。

### A2.3　音叉 Σ 的空间含义

刚体同一时刻有同一个体轴角速度。两侧法向相反，理想局部 X 投影互反。解调轨迹、G0 进入与保持仍各有机械和电路历史。保留各站三路解调、port−zero、正支收集、p、aqb 与实际注入。先以 Rp、Rm 既有机械轨迹核对方向交换，S 供静息参照。不得把软件符号差送进边。右独占时预期 f，左独占时预期 r。重叠期观察差模衰减和共模抬升，两侧退出时区分边释放与膜复位。旧 RplusZ 的重叠只作时序参考，不能替代新负载下的结果。

两个父端都低和都高可能都给小差值。用双站门电位、两只注入电流及 (plus＋minus)/2−mid 区分。若只有单站活动且 open 也响应，只能登记局部读出。要认定站间耦合，须有 800 kΩ 交换、断边效应、复接恢复与两种独占方向的负载证据。若重叠太短或驱动不等，主动共模抑制留未测。此合同覆盖**对置占用差**，不授予同轴角速度梯度、连续双极幅值或完整互补资格。

## A3　两类 Θ 的独立历史读出

### A3.1　写入、释放、迟到与消融

**工作臂**　每一方向用未改动的 theta_core。A 低有效，经写 PMOS、100 kΩ 充入 h1 的 80 nF。h1 经 1 MΩ 与 h2 的 37.6 nF 交换，h2 经 4.7 MΩ 泄放。h2 直接控制 st_mh，后站的独立 p 高电位直接接 st_mp 的 b 栅。每个工作臂一个 4/1 µm 的 mp 栅。严禁将多站 p 并联、经旧公共 100 nF 分压，或从模拟真值合成 b。Z 保留原 2 MΩ 与 50 fF 对地监测，X 按本身原载登记，不照抄 Z 的下拉。A 的 aqb 每个写入口增加一只 4/0.5 µm PMOS 栅。输入门压、门电荷和供电轨向膜提供的能量分账。

|臂|a、b 和读出连接|目的与一致性要求|
|---|---|---|
|AB 工作|先站 aqb，后站 p，h2→mh|唯一主结论来源。每向独立写入、读出、偏置及负载|
|A-only / B-only / neither|分别将 b 固定 0、a 固定为本地关断高轨、两者均关。被断父端仍接同尺寸、相同极性与体端的假栅|核对自发、单亲泄漏、直接 B 作用和 A 尾流。用实际 VGS 与电流确认关断|
|AB 隔读|单独诊断实例，保留 a、b、写开关及完整 RC。只拆 h2→mh 栅，mh 栅接 0，原 h2 接等尺寸 2/4 µm NMOS 假栅，D/S/B 接 0。原 mh 的 D/S/B 不动|保留写入与近似门负载，测 h1、h2、交换与漏电、门回踢和 mh 漏流。不得将 h2 本体短地|
|AB 复接|另一个独立原版工作实例，恢复真栅、去假栅|验证恢复相同因果顺序。与隔读并行时所有臂共同计入负载|

现有 h2 引脚与 mh 栅为同一网，外接开关无法只隔读。隔读臂须在阶段 C 单独批准为装配期诊断副本，逐卡比对允许的栅改接及假负载。禁止在工作母本打补丁或用运行时开关替代对照。若不能独立实例化诊断副本，则该因果资格维持未测。并行六臂的每方向每来源为 6 个同尺寸实栅或假栅的名义负载，若改为分批，须补齐扇出或重做等效性证明。假栅几何匹配不保证 Cgd、沟道或电源扰动等效。

**迟到读出的必要判据，按原生时间顺序执行。**

1. 先证实 A 独占写入，B 无先前事件或残留。记录 a、写管 VGS/Id、写电阻压差、h1/h2 及两电容初值。用本轨半高定位数字边沿，模拟关断还要核对写支路电流回到静息范围。
2. 定义 t_off 为 A 保持释放和写入实际停止两者较晚时刻。t_B 为后站在 b 的首个全新有效进入沿，须与父端 p 同源。要求 t_B−t_off 大于预先冻结的边沿不确定度，且从释放至读出归因结束没有 A 重开、B 旧尾巴或重置干预。记录最近原生点夹区，边沿不确定区交叠时列时序未测。若只有重叠，单列在线响应。
3. 在 t_off、t_B 前后及门控峰记录 h1/h2、I12＝(h1−h2)/1 MΩ、I漏＝h2/4.7 MΩ。记录 h2 的升降、相对无 A 臂的差、mh/mp/md/mo 端电压与实际 Id、tm−trip、tq 及负载电荷。迟到时 h2 可继续上升。断态理想方程为 C1·dh1/dt＝−I12，C2·dh2/dt＝I12−I漏。两模态时间常数约 23.194 和 609.526 ms。176.72 ms 仅是单个泄放 RC。不能用固定 179 ms 或单一 h2 电压作通行证。
4. 比较工作、隔读、复接的写入轨迹、A 解除、B 到达、供电和负载初态。预先冻结容差，测量假栅引起的偏差。若写入史或 B 已改变到足以解释输出差，隔读归因无效。若工作与复接有按序有效输出、隔读丧失相应效应、三个父端消融不能复现，并排除共轨扰动，才支持历史对该输出的必要作用。只有膜差时最多授予模拟传递，发放和带载分列。
5. 同窗分别报告各臂波形、峰、首沿、带符号积分，计算 I＝Y_AB−Y_A−Y_B＋Y_0，另列 AB−隔读与复接−AB。此处 Y 按电压、电流或电荷分别取值。不得把单个交互残差当作因果证据。缺测、未覆盖、实际阴性和工程中止分开登记。

### A3.2　各自缺少什么运动条件

**石耳 Θ。** 旧 RplusZ 两站正支 p 同为 408.884851–419.052358 ms，保持约 729.787 ms。xy 的两个机械峰相距 550 ms，且中间已有回弹。不能把峰距当作释放后的空窗，也不能假设 xy 会自动给出干净 B。先看同源全迹是否有可归因的新事件。若没有，后续可提议由刚体竖向共同分量叠加角加速度差，先使一站正向进入，物理卸载并待释放，再让对站正向进入。按三元地址复核每路投影及回弹顺序，镜像挑战反方向。不得直接指定站端电压。若先前回弹已触发 B，该对照不能复用为独立迟到。

**音叉 Θ。** 旧 RplusZ 右保持 362.756388–908.774336 ms，左保持 830.843843–1376.712167 ms，重叠 77.9305 ms。左 p 在 830.843990–841.011662 ms，结束仍早于右释放约 67.763 ms。独立 RUN297 约 77.961 ms 另列。应允许有制动、回零间隔、随后物理反向的单次新进入，按实际机械衰减与双站保持退出确认。若制动已产生对站 p，需单列制动混杂。禁止平移 PWL 或剪掉重叠段。既有重叠可供音叉 Σ 使用。

RUN185 的先站退出至后站到达约 179.290 / 179.158 ms，后站用持续 aq，宽约 429 ms，历史约 1.879 V，完整与隔读各方向为 9 与 0 拍。它证明旧平面拓扑具有可检验性。新方案使用 p，不能继承其读窗与带载。若 p 预算不足，后续可以另提“新到的持续活动”命题，单独外引后站 aq、重新核查时序和负载，不在本次切换。

## B1　四类连接的 Q1–Q4 物理预算

采用融合版次序。Q1 定义物理供给，Q2 定义接收需要，Q3 计算是否匹配，Q4 决定最小补偿及资格边界。下表和后续算式共同构成预算。历史实测、理想换算与新臂待测严格分列。

|边|Q1 供给|Q2 接收需要|Q3 匹配与裕度|Q4 最小处理|
|---|---|---|---|---|
|Z Σ|低有效 aqb，两站监测各约 1.5 µA 低态上拉，首峰约 ±542 mV 是前放估计|各臂两只注入器，感测段有符号电流，5 nF 膜约需净 1.229 nC|单侧名义端差 170.75 mV、感测差 34.15 mV，须验证实测独占时长及 OTA 共模。共同注入理想差零|复用注入、镜向读头、断边复接。单测 p 经 pulse_inv。E 另取 aqb|
|X Σ|旧右、左保持约 546.018、545.868 ms。旧右独占约 468.087 ms、共占 77.931 ms、左独占约 467.938 ms|同阻容边和双膜，分别查共占退出与新方向充电|独占约 281 个差模时间常数，共占约 47 个。理想共占时两端共模各抬约 512 mV，差值趋零。长保持可掩盖换向|保留两方向独立恢复与负载，观察两侧同时高负载时长，不加软件互斥。禁止以短 p 代替占用|
|Z Θ|先站正支 aqb 写入，后站独立 p，旧宽 10.167507 ms|h2 保留期间，单个 mp 栅开启，75 nF 膜参考需净 18.439205 nC|按旧宽净均值 1.81354 µA，含漏平顶需 1.93925 µA。新门压与电流裕度未测。旧双站同到缺时序|拆除候选上的共享分压，只接后站 p。诊断臂隔读。先排除回弹误触发|
|X Θ|右 p 10.167954 ms，左 p 10.167672 ms。每向只取后站 p|同一双电容和 75 nF 核，后站进入须晚于先站释放|f 用左 p，净 1.81351、含漏 1.93922 µA。r 用右 p，净 1.81346、含漏 1.93917 µA。旧重叠不合迟到条件|复用真实正支，单源直连并核对新增扇出，先排除制动混杂。无需补负支|

### B1.1　Σ 的数值来源与饱和边界

以 RUN233 旧 OP 的 rail＝2.99568206 V、iref 栅＝0.74177784 V 作参照。2.2 MΩ 支路约 1.0245 µA，名义半比注入约 0.51225 µA。忽略门漏、寄生、有限输出阻抗和镜失配时，差模等效阻抗 1 MΩ/3，τ差＝5 nF×1 MΩ/3≈1.667 ms。稳态 Vplus−Vminus＝(IR−IL)×1 MΩ/3，Vplus−Vdiv 为其 0.2 倍。单侧通过边约 171 nA。共模 τ≈5 ms，共同升高时须核对 OTA 尾管、输入对及注入管的 VGS、VDS 和电流余量。以上静态差值不能直接换算成膜电荷。

按 rest≈0.99856 V、vthr≈1.15219 V、qb 高时 h≈0.95 vthr＋0.05 rail≈1.24436 V，膜净需求约 5 nF×0.2458 V＝1.229 nC。1 MΩ 漏阻下从 rest 起恒流驱动 5 / 10 ms 分别约需 0.389 / 0.284 µA，长窗趋近 0.246 µA。查实际动态 h、漏电、复位及两向 OTA 电流。若实测父端不足或 OTA 饱和，分开登记。RUN233 约 180.705 mV 端差、6 次 q、1 次 p 和后级负载 105.405 mV 属旧 Y 配对。

### B1.2　Θ 的电荷裕度与不可继承量

历史参照取 RUN302-R1-V2 右 both，408.000–421.918108 ms。两站 p 各经 200 kΩ，公共 100 kΩ 并 100 nF 回地，等效 50 kΩ、5 ms，B∞＝(pR＋pL)/4。双站实测峰 1.282014 V，另一支仍接低时单站同形估计 0.641014 V。新台架去掉整组公共网络，b 由后站单个 p 驱动，仍受输出内阻、加栅和回踢影响。不能预签约 3 V，也不能按电压比例推导 mo 电流。

|原始物理量|实测或重算|用途|
|---|---|---|
|tm₀、峰时 tm / trip|0.998560085、1.164088185 / 1.244416146 V|到当时阈值净增需求 18.439205 nC|
|峰前 ∫−Id(mo) dt、漏电流出|13.199872、0.785029 nC|注入包含 p 下降后的 3.464704 nC，直连可能丢失这段尾充|
|主膜 CΔV、剩余缺口|12.414607、6.024597 nC|达到 67.327%，最小电压差 80.327961 mV。未分配约 0.000236 nC，成因未定|
|mo 峰、窗口镜像电荷比|1.966481 µA、约 6.993%|md/mh/mp 同参考路径不能求和。镜像几何比 1/16 不能代替实测|

新臂先于 b 上升取 t₀。实测净裕度 M(t)＝75 nF×[tm(t)−trip(t)]，首个越阈前逐点查最大值和持续时间。由 −Id(mo) 积分扣除 (tm−rest)/1 MΩ、复位和其他实际流出，与 CΔtm 对账，记录未分配项。外加原生电容电流若存在则独立核查。只以沟道 Id 描述导通，端口总电流另计位移。越阈仍要核对比较、复位、tq 和负载。

规划算式在固定 rest、固定目标 ΔV、起点 tm＝rest、无其他流出的近似下取 τ＝75 ms。设 w 单位 ms，I 单位 µA，则 I净需＝18.439205/w，恒定注入需求＝18.439205/[75(1−exp(−w/75))]，净裕度估计＝75I(1−exp(−w/75))−18.439205 nC。

|有效窗|所需恒流 µA|假设全窗 1.966481 µA 的净裕度 nC|
|---|---:|---:|
|5 ms|3.81213|−8.927|
|8 ms|2.43001|−3.517|
|Z 后站 10.167507 ms|1.93925|+0.259|
|X 左后站 10.167672 ms|1.93922|+0.259|
|X 右后站 10.167954 ms|1.93917|+0.260|

该假设把旧瞬时峰平铺，仅用来显示敏感性，既非上限也非已获裕度。若全窗仅 1.5 µA，约差 4.18 nC。实际迟到时 h2、b、有效窗、反馈和轨压均可改变。当 B 到达但未发放，依次定位写入不足、未释放或错窗、串联路径受限、镜像或净储量不足、越阈未发放、负载不足。无新数据时不裁定其中任一原因。

### B1.3　独立带载与阶段 E 的两种合同

独立负载采用 100 kΩ 并 100 nF 回本臂 mid，τ＝10 ms。历史 10 mV 参照对应净增 1 nC、终点漏流 0.1 µA。恒定驱动约 10.1675 ms 需 0.157 µA。记录 ΔV＝load−mid、100 nF×Δ(ΔV)、∫ΔV/100 kΩ dt 及显式对地寄生。以上及历史 2.9 V 端口峰均为参照，不签作新 PASS 线。须在看结果前另冻检测误差、串扰残余、幅值、恢复与可重现界限。

- **独立 Σ。** sigma_p 高有效，经两管 pulse_inv 与 50 fF 产生低有效 pb，驱动原低有效 load_driver。p、pb 及负载分开观察。脉冲反相保留进入语义，不会延长保持。Θ 用自身 op_aqb 和原内置驱动。供能来自各臂电源。
- **阶段 E。** 从各向 Σ 接收器已存在的 op_aqb 作局部引脚映射。f 的 aqb 写 Cdir_f 的匹配 hs 与 Cdir_r 的冲突 hc，r 的 aqb 写 Cdir_r 的 hs 与 Cdir_f 的 hc。每向计划带两个写入门。Θ_f 的高有效 op_aq 同时控制本向匹配串联支与冲突分流支，r 镜像。每向保留匹配和冲突两套历史、膜和负载。核对匹配先写、冲突共存、Θ 开读、分流以及两路负载，尤其是长保持横跨下一方向的混淆。不得用 recb、q 或反相短 p 冒充 aqb。
- **装配变化。** 外引只能通过新版本显式端口表，旧 15 脚 Σ、旧 Θ 与冻结引脚均不改。若保留独立负载又接 Cdir，须同时核算新门电荷及原驱动负担。若撤下独立负载，登记移除及等负载对照。每一模态先独立完成两类 d¹，后层只消费已生成的关系活动。跨模态配对须另定物理命题。

## B2　阶段 C 准入表一　母本分化与跨版本继承核对表

**读表规则。** 分类针对本次拟发生的变化。已有源码相同仅证明定义身份。Level 1 只选已有端点、参数或装配时已明确的接线差异。Level 2 仅限实例局部、可拆卸的物理桥接或对照夹具。增加独立状态或新的关系判定语义需单独登记新关系元。夹具若不能按允许差异单独展开，不得改写母本来实现。指纹代号见附录，CSV 另给每行规范指纹。未实现对象的实现 SHA-256 均为 PENDING。

|编号|拟用对象|分类|来源指纹|实例隔离与允许差异|阶段 C 门及去向|
|---|---|---|---|---|---|
|M01|Z g0_sensor 与三元站|原母本复用|JG DG TRI|两站前放、双极十单元、保持、4 s 支路不动。六地址逐个映射|核实定义同字节、各 765 管、480 ms 基线及站外加载|
|M02|X fork_g0 与三元站|原母本复用|JF FORK|两站正支，六机械历史、法向和零点独立|核实两站共 790 管、3 mm 位置、200 Ω／2 MΩ／10 kΩ|
|M03|同模态父端、单源 B、f/r 及 World 选择|Level 1 配置|J D MZ MX XY TP|仅新装配选择已存在的 p、aqb。每个 b 只追溯至一个站。镜像仅在运动层|不得改旧公共网络原件。−xy 待核六地址与状态边界|
|M04|原空间注入、200 kΩ 感测、800 kΩ 传输和单向读头|原母本复用|DS SS|注入各一份。按端序和网络逐卡识别|旧 15 脚定义不带反向及外引保持资格|
|M05|同边反读的第二接收器及两向分路|Level 1 配置|DS TG H179|按原接收卡分实例，互换 OTA 输入，各自膜、整形、负载|须能无损拆分复原原单向卡。若需改管或新增机制，停在设计审批|
|M06|sigma_open 与复接|Level 1 配置|DO OD|只删一条 800 kΩ 装配边，双向读头不删。复接全量独立|旧断边指纹仅对应单向，双向须另冻差异|
|M07|pulse_inv|Level 2 补偿组件|DI DL|复用驱动器输入反相原语，2 MOS＋50 fF，本向本轨|只适配 p 极性，禁冒充持续保持|
|M08|空间负载驱动与独立偏置|原母本复用|DL DB JB|100 kΩ 与 100 nF 回本臂 mid。区分 7 脚和 8 脚偏置|iref_n 必有来源。未用的 irefp_n 不得误绑|
|M09|theta_core 工作、复接臂|原母本复用|JT TH|两模态每向各自双电容、读出、镜像、膜与内置驱动|h2 工作臂栅网不变。逐臂核 mh/mp/md/mo 身份及符号|
|M10|A-only、B-only、neither 端口选择|Level 1 配置|JT TG|仅关对应真实门，未断通路及其参考不变|与 M11 合计扇出，门源差及关断漏流须能复核|
|M11|消融假栅及 h2 隔读诊断支路|Level 2 补偿组件|JT PA|独立诊断副本，仅 mh 栅转接及匹配负载。无权改工作臂|列出断点、假管四端和完整差异。写入史失配即撤回隔读归因|
|M12|Σ 两向 op_aqb 与 Θ 两向 op_aq 的引脚映射|Level 1 配置|DS JT TG|只投影现存节点、无器件变更，附新脚号与旧实例回退表|预留 E，未获外驱资格。若需缓冲转 M16|
|M13|Z 已有负支 p / aqb 外引|Level 1 配置|JG GN|仅指定实例新增引脚名，禁止改正支、偷接 n_at|当前四边不需。只有同站双极命题才启用|
|M14|X 缺失负支的 G0 补建|Level 1 配置|JF GN GP|限将已验证负支作为完整独立物理配置接到可用反向节点，不改原正支|条件项，当前无此已批准接口。端点不全或需改核心则阻断，另审全新 G0 装配|
|M15|X 缺支需额外极性桥时|Level 2 补偿组件|JF GN|只允许另审外置 MOS/R/C，记录参考、驱动与回流|不得用逻辑反相伪造失重或负转感受通路。暂不实施|
|M16|必要的实栅缓冲或隔离|Level 2 补偿组件|DL JT|按连接证明阻抗缺口后才选，独立供电及卸载对照|暂不采用，不调电流或保持时长追求发放|
|M17|JOINT 双向 sigma_pair、B1 与 cm_adapter|原母本复用|JS JC SD|只作旧连续旁路参照，保留其适配、recb、电源和回中接法|排除于本次 G0 空间注入。不得与 DS 同名混装|
|M18|温感及平面 Cdir 拓扑|原母本复用|TG PA H185|只继承两向匹配、冲突、Θ 读出模板|E 前须重新核对载体、时间窗、正反配对与供电|
|M19|跨模态关系再生成或全新方向判定|新关系元|TG PA J|只能消费已形成的父关系，列生成深度、正反和消融|当前不构建，不以旧直接混接 Θ 代替|
|M20|既有模型与装配入口|原母本复用|LIB OSDI ASM BIL|按源版本、库、模型、OSDI 与生成输入逐份冻结|此处仅存源指纹，未授予新后端或运行资格|

**横向阻断条件 P0。** 上表给出审批颗粒度。每条新链在 C 冻结前必须附以下实例账本，允许静态填表。未选的条件项不得成为扩大测试的理由。

- **地址与谱系**　模态、站、感受器序号、中心和偏移、安装轴、极性、代深、方向、消融、实例路径、端序、父端、消费者、定义指纹、装配指纹。每条关系列两端地址及正负方向，区分每单元、本站共享与跨站共享。查重时按 ngspice 大小写规则。全体展开清单与登记表双向核销，计入非事件节点和假负载。
- **实例隔离**　每次装配独立参数副本，配置前后对照母本和未选兄弟实例。独立 h1/h2、vm、整形、寄生、复位、负载。共享只限显式父线、声明的同臂边与参考，以及共地。每次切断给出允许差异和复原逐卡对照，旧资产路径只读。无证据时不得声明实例隔离通过。
- **电源和物理账**　登记每源、串阻与滤波、rail、body/well、iref 双向来源、rest、thr、zero、mid、POR、负载及回流。列所有真实与假扇出、跨域门压、行为源能量边界和未测支路。父端监测不得随消融消失。共轨以合计电源账和可观测分支分别标注，缺失端电流不得补零。
- **冻结及可测性**　每个新对象必须有实际 SHA-256、生成来源、允许差异、物料数、独立输入与观察映射。旧单向的 300 列与 JOINT 的 806 列分别留档。新台架依实接节点重列，不套用旧数量，不能用电压替代 Id。电压、沟道电流、总端口电流、原生时间、积分和绝对误差界分别定口径。审批前不生成新卡或改变科学线。

## B3　阶段 C 准入表二　历史技术债与资格继承附录

P0 为拟用对象的构建或解释阻断，P1 为声称特定功能前须补的物理证据，P2 为后续阶段封存。P1 未测可以进入相应设计讨论，不能降格算通过。旧失败只阻断对失效范围的资格继承。表中 H 编号定位原报告或判决，其他代号见附录。范围连续覆盖 RUN176–303，编号、预算占号、实际原生启动与功能完成分开。

|历史项|原资格与技术债|当前继承边界及门控|依据|
|---|---|---|---|
|176|FINAL 为 PASS_THETA_DUAL_READOUT，74/74。两路 Θ 的共模和方向带载，含高阻行为源|E+ / P2 封存。仅旧读出，不授予空间 Σ 或纯器件接口|H176|
|177|FINAL 为 NATIVE_STOPPED，返回 −25，1,450,000,000 B，末参考 91.6294 s，完整性未过|E+ / P2 封存。保留前缀，不判全程失败机制，不据讨论中的夹断估计改尺寸|H177|
|178|FINAL 为 PASS_MATCHED_ELIGIBILITY，224/224。同拓扑 c 刺激后移约 301 ms，权重 0.4724125→0.6567157 V|E+ / P2 封存。支持旧资格时序效应，不能追认 177，c 不映射为当前 Σ|H178 T178|
|179|暖感 1–2 边 PASS。完整、断边、复接、反读 q 数依次 7/5、0/0、7/5、5/7|P0 继承反读和断边原则。P1 不移植暖感阈值与负载|H179|
|180–182|三轮 NATIVE_INCOMPLETE|P2 保留未完成，不作为偏航基准|H180 H181 H182|
|183–184|183 YAW_THETA_GATES_NOT_MET，184 PASS_YAW_ACTIVITY_HISTORY_THETA|P1 保留零点、正反活动及双电容先例。对置三叉和迟到 p 需新证|H183 H184|
|185|PASS_PLANAR_G0_THETA_SIGMA_CDIR，57/57。平面理想换能，有解除后读取与隔读先例|P0 继承对照结构及父端次序。P1 不继承驱动和脉宽|H185 PA INH|
|186|REVERSAL_MERGED_WITH_BRAKE_AT_G0|P1 制动可能已占用父端。先判真进入|H186|
|187–194|187、193 未完成。188–190 启动密步与 LTE 取证。191 稳压窗性能未过，192 短窗通过，194 仅捕获复位释放窗|P0 保留启动与复位诊断边界。无整段运动资格|H187–H194|
|195–197|反转、停车、恒正单项通过，三者联合 FAIL，原历史审计保留|P1 单项不拼接为联合方向资格|H195–H197|
|198–199|同载与隔离回流反转各自通过。198 联合 FAIL，199 联合未测，原 KCL FAIL|P0 回流及预载须入账。P1 同拓扑联合证据未齐|H198 H199|
|200–203|200 传感对照。201 反转、202 停车功能通过，历史 KCL 失败。203 恒正中断|P1 沿用换能边界和中断前缀，不外推全链|H201|
|204|恒正物理边界、联合功能和数值审计 FAIL|P1 保留旧失败。未找到永久撤销四边的原始授权，动机 UNKNOWN|H204 LIN|
|205–207|205 source_formula 未过，206 侧移、207 力偶功能通过，原历史审计 FAIL|P1 只留旧模式对照|H205|
|208–209|208 短窗源公式通过，209 目标窗原生 KCL 零超差、Gear 重建 6 点超差|P1 局部解释不追溯抹去 204 等失败|H208|
|210–211|两顺序均有 FR Θ，21/15 拍，约 342 ms 共同高位，旧审计 FAIL|P0 发放不能单证先后，须隔读与无重叠|H210|
|212–213|212 原历史数值门未过。213 三维 35/37，±Y 桥回算 2.0711×10⁻⁸ 超 10⁻⁸ m/s²|P1 不授予全三维边界。保留已过的局部 G0 及换能|H212|
|214–216|214、215 关系写入均有擦除电荷门失败。216 原 0.47 µF、7 MΩ 被动松弛再形成 PASS|P2 保留不同储存载体与行为读出边界，不引入可塑性|H214 H216|
|217–219|217 局部差分读出 61/61，218 文件上限中断，219 57/58 下游未保持差异|P1 端内存量、模拟差异及下游功能逐层裁决|H217–H219 LIN|
|220–223|220、221 重放中止，222 仅模拟时差传递，223 重放 q/p/aq 分别 0/1/4 拍|P0 端口语义不可替换。P1 重放不含原父端输出阻抗|H220–H223|
|224–226|224 遗漏 iref_n 主动停线，225 中止，226 局部参考接回 25/25|P0 各臂参考溯源。226 不追认 224 在线负载|H224–H226|
|227–228|227 中止于约 0.702 s，228 拆组未完成配对|P0 可用完整 World，电气轨迹只认有效前缀|H227 H228 XY|
|229–231|229、230 OP 通过，配对未测。231 停点改变首步，诊断中止|P0 初态与瞬态分别裁决，保留首步差异|H229 H231|
|232–233|小首步偏航及双轴配对 PASS。Y 石耳 Σ.p 与陀螺 G0 直接接 Θ|P1 旧混层探路与数量级参照，不补足四条 d¹|H232 H233|
|234|共同与双向差异受控源台架主动停线，UNMEASURED|P1 保留模拟分支，未授予纯原语带载|H234|
|235–240|适配器、G0、共模通过。238 正向、239 反向膜电荷 FAIL，240 差异带载与晚期共存 FAIL|P1 不自动继承适配器与跨窗资格|H235|
|241–245|241 静态 PASS。242 测流密步中断，243 仅 0.5 ms，244、245 占号未启动|P0 不增加串表，不把原前缀当完整测试|H241 H243 H246|
|246–249|246、247 短静息恢复，248 共模通过，249 弱正差模反向误发和电荷门 FAIL|P1 静默与主动差模分判|H246 H248 H249|
|250–251|未启动|P2 无实验成绩|H249|
|252–263|A、B 比较。A 启动态不可比，B 抑制撤力误发但反转正载退出过慢|P1 查退出与共占，不能宣布入口优劣已定|H252|
|264–271|rec 缓冲改善指定退出，双载仍重叠 37.66 ms，五项多拍 5 pC 门未过|P1 recb 不等同于 Cdir 的 aqb|H264|
|272–274|272、273 局部 Gear 取证保留梯形旧判。274 OP 过，瞬态仅 3 点中止|P0 逐项核终点与证据。P1 数值解释不替代独立支路账|H272|
|275–279|运动占号未启动|P2 无实验成绩|H280|
|280–284|280、282 诊断完成静息，281、283 中止。284 写回校正后 10 ms 短窗通过|P0 保留后端身份，不从静息推断运动|H280 H283|
|285–289|五工况功能及共同 KCL 通过。285 电荷门过，286–289 原 5 pC 门失败|P1 21 路独立电流仍缺，全能量未测。连续 B1 另账|B1|
|290–295|765 管右 Y 三元站局部通过，计数同窗一致。295 局部活动与近抵消|P1 非逐脉冲时序恒等。Common 完整恢复待定，Z 须另核|H290|
|296–298|790 管 X 正支对静息和双向活动有原生证据，保留重叠、独立机械史及原驱动运行时散列缺口|P1 复用机械输入与事件口径。新扇出及对置 Σ 未测|H296 PORT|
|299|Mixed 发放停止及保持释放通过，完整内部回归未证。前放比较 hist−zero|P1 保留 480 ms 与 4 s 历史，不能缩窗代判|H296|
|300|原 #291 瞬态初始点失败。D300-N #292 三节点引导后 Rp 完成，481734 点|P0 保留两身份，后续收敛无保证。P1 双电容可见，迟到作用未测|FAIL300 CL301 DEC|
|301|#293 Tp 完成，120075 点、118 块。模拟 tap 有变化，正支 p 静默|P1 组均值和初始供电证据有限，抽读不替代全量身份|CL301|
|302|#294 原运行中止，#295 R1-V2 完成。右 both 在线导通，膜差 6.024597 nC，tq 未发放|P1 保留科学阴性，未覆盖 A 退出后新 B|H302 CH PT|
|303|#296 TplusZ 完成。Z 共占，旧 Θ 无有效输出，旧 Σ 未主动差模激发|P1 可用主动共模候选。四工况无新四边资格|H303 EV|
|六月分化与实例隔离|历史 split / sprout 浅拷贝共享可变状态。12 个体感单元曾未纳入枚举和熵账本|P0 按展开实例双向核销地址、可变配置、供电和回流。旧修复不能替当前网表背书|MP ME INT|
|六月未验证项|S.06 D2R 效果未证，S.07 TemporalCoupler 的 B 层静默，S.10 LiquidMetalRouter 未量化，P.04 Fruit 未独立验证|P2 全部隔离。体感 CRI、DN、疲劳、稳态等历史缺口不自动补入前庭|ME|
|九月 G0 发生性研究|保留物理时间、幅值向时序转化、膜电荷与遗留接口要求，载体不同|P1 以真实时间、完整膜状态和带载裁决，不直接移植软件尺度|LIN PORT|
|温感 G3 统一装配|Q1 构造器、N-RC、空间图、关系栈、发生端、束及参数是模板依赖。旧完整账本按 w/c 四站固定命名选择节点|P0 对齐引脚和来源。P1 统一装配未核销，须核前庭地址与实例覆盖、模型和电源差异。E 前重核方向历史和负载|TG TB TN TS TO TU TPARAM TL|
|版本回归与证据|旧层合同 13/15、旧变体 2/5 含失败。离线整改 662cd9d1 的 69 项阶段验收保留|P0 各自归档，不将静态通过折算为行为资格。不增加套件|INT DEC|

### 温感 G3 统一装配的依赖边界

1. **版本身份。** Q1-R 的 TF 文件状态为 FROZEN_AWAITING_LAUNCH，TR 含更早的未就绪交接说明。保留各自时点，二者均不构成当前运行许可或新台架资格。温感冻结的 G0、Σ、Θ/Cdir 候选分别为 220 kΩ / 100 nF、75 kΩ / 100 nF、12 kΩ / 1.5 µF。不得将前庭的 5 nF、75 nF 与该表互换。
2. **构建依赖。** TG 的站点、极性、启用层、切断、反读、前端镜接、供电方式及 neuron_variant 必须随实例冻结。TB 提供物理栈和历史，TN 为 N-RC，TM 为旧 N-P1 导入，TU 供束和门控源，TO 供发生端，TS 决定空间邻接。N-RC 写口用 col_qb，旧变体选 pb，后站读口用 aq。温感的热场、NTC、2 s 均值、共轨和较长时间尺度仅保留作参照。TPARAM 默认内阻 10 Ω，RUN179 实卡为 1 Ω，必须认实际装配。
3. **地址、观察和汇聚。** TL 的 FULL 按四站、两极性、三条邻边、三类关系、双方向选取 36 个关系膜及两条负载轨，另有专门端流测量。此数量与前庭感受器数量无关。旧测量方案使用零伏表，本版禁止直接迁入。前庭须按实际端序与所选方向从物料表反查观察覆盖，缺端流继续标未测。旧统一装配按方向汇聚的最终负载无法反演每站、每个模态的独立贡献，合装前先保留独立输出。

### 准入裁决与停止点

**本件允许讨论阶段 C，尚未放行构建或求解。** 后续若批准，先冻结物料和实例账，再审实际载荷与最小运动组合。Z Σ 的必要物理对照为 xy、镜像 −xy、TplusZ，静息取各自前段。X Σ 优先复用既有对置运动。两种 Θ 只在确有先站退出后新事件时判迟到机制。可共享同一次物理轨迹的观察，合装导致扇出不同则不可混用资格。未覆盖的命题保留 UNMEASURED，不为填满矩阵而加试。

从关系输入至负载逐级记 OBSERVED、NOT OBSERVED 或 UNMEASURED，报告最早有证据的停止环节。发生求解或归档故障另列工程结果。未知的历史授权、未读出的门电荷及新装配的实际 SHA-256 均保留为空缺。阶段 E 及 E+ 依赖不阻塞不使用它们的独立基础边。

## 附录　证据指纹与取证范围

仓库基线 9948eccabede8c373448947a8062dcf7119d4b54。路径相对 /workspace，含工作区现存未提交材料。工作树以实际字节为准。# 后为子电路名，取 .subckt 声明起至同名 .ends 末字符，不含末尾换行。其余为全文件 SHA-256。JG 与 DG 相同，DS 与 JS 须分开。ZIP 为静态附件原压缩包。CSV、XY、EV、CH、PT 分别定位前放估计、World、实测进入退出、膜预算与峰值。TG 主要看 208–291 行，PA 看平面关系装配，INH 看隔读逐卡核对，ME 第三、七至八节看浅拷贝及盲区。H 编号含批次首号引用。历史表引用原有判决和复核记录，本次未重放所有 RAW。

MOTHERS.csv 中的规范行散列取表一对应 Markdown 数据行的 UTF-8 字节，不含换行。实际子电路指纹、装配来源与待建版本分开登记。随件 SHA256SUMS.txt 校验交付文件。没有将外部历史原件复制入包。

|代号|工作区证据路径及对象|SHA-256|
|---|---|---|
|ASM|`TheLiying-cloudtest/reconstruction/joint_zx.py`|`7708dcaf895ab3a40d0c1da685cf2971781196940ffc2792ecc5b76d3ab481f3`|
|B1|`TheLiying-cloudtest/docs/B1_FULL_RECB.md`|`880829a49ea69d6f3a1e762b7b338b285f1cb9f98afc113201c7dfd343d52c0f`|
|BIAS|`TheLiying-cloudtest/reconstruction/cells/bias_body.inc`|`68e85b76084172c75faaaefba1524edaa965253e270cad542fe82131ce67af63`|
|BIL|`TheLiying-cloudtest/reconstruction/bilateral.py`|`c255365cb0bf00f29c33c20fad6ff98562704ba6462d0810d9d3084bf6de8dd7`|
|CH|`output/ZX_303_CHARGE/CHARGE_REVIEW.md`|`408a1b49ab070a90c68ed69b5d424f7a8e476eff1b6da38bedbc3c8bac03e361`|
|CL301|`output/ZX_CLOSE301/REPORT.md`|`35256f13fd11d3b65c0b3ac71de7c9e6e4195973b08bcba09b47393459fe02b0`|
|CLR|`output/ZX_303_CLARITY/REVIEW.md`|`966809544502e354b1ad7a9a22210c34c59a7cbc45274ac6db5dd907cdc7f83f`|
|CMP|`TheLiying-cloudtest/reconstruction/compose.py`|`17d399d4bdf78291cc7fdd68eee3f9f5b21f2ba8ce6145febd86b927358c78dd`|
|CSV|`output/G0_Z_SIGMA_DRAFT/xy.csv`|`ae1a1fb815c03df647a0d2b9f96ee815b30c5c2cedcb43e8ed7a34b9e95ed005`|
|D|`output/G0_Z_SIGMA_DRAFT/Z_SIGMA_DRAFT.inc`|`fd57d695f547dcc8770b98b2c5d16c94f22abd651f56cf8936a4354ca46b9b5b`|
|DB|`output/G0_Z_SIGMA_DRAFT/Z_SIGMA_DRAFT.inc#isolated_bias`|`d45032b606d20e79e6cd002576e8f95ba5ea742958a91e6dddd6fdb896067ab7`|
|DEC|`TheLiying-cloudtest/docs/JOINT_ZX_DECISION.md`|`074ddab536badcbe958e6951ae295637afa7f8795ddae36c6b4d11b6320d4763`|
|DG|`output/G0_Z_SIGMA_DRAFT/Z_SIGMA_DRAFT.inc#g0_sensor`|`64a0c19f148166ab3ae8654f5cde6c391c7fc967ded2f0d372381f5f54d0ca74`|
|DI|`output/G0_Z_SIGMA_DRAFT/Z_SIGMA_DRAFT.inc#pulse_inv`|`a709f50f8ce782c295d7872db75470031e5c510c5a7d9cf58fd6faaa5763ee31`|
|DL|`output/G0_Z_SIGMA_DRAFT/Z_SIGMA_DRAFT.inc#load_driver`|`288cce0b6ba0f992ada378c8a707f93736288201a642686a9b3ced5d648865e7`|
|DO|`output/G0_Z_SIGMA_DRAFT/Z_SIGMA_DRAFT.inc#sigma_open`|`83b5a42daedbae282cf1e0d9f3da3f801cbc7b563319ee0c4f77eb8bde59ce3b`|
|DR|`output/G0_Z_SIGMA_DRAFT/G0_Z_SIGMA_DRAFT.md`|`fddb54997254378abae5f52d4e43091858b1801b0bb31487db5de435f595f1ce`|
|DS|`output/G0_Z_SIGMA_DRAFT/Z_SIGMA_DRAFT.inc#sigma_pair`|`caeceb5880b8c003b569c161a985ee165ae5876916c1bef67cc1e993b6b78df5`|
|EDGE|`TheLiying-cloudtest/docs/G0_FIRST_EDGE.md`|`748aa8abf3e9c7bd79b6ed7ab4ca5ef9f20859a1cdb2cd409f2659bb733d3907`|
|EV|`output/ZX_303_ANALYSIS/front_events.json`|`76c1f865839000d9d0dd2dc31bfa0d35945099308005db0cf646185653546a8e`|
|FAIL300|`output/RUN300_DIAG/REPORT.md`|`29a6b5c46f2eb69ccca23a189ad7f88b4b6a4dc7eaf327887271ae0702a22782`|
|FORK|`TheLiying-cloudtest/reconstruction/fork_triad.py`|`30f054c6bc161f9e3cd69ce25fac67cb91f88f41146ba8d36f842863e50e9eff`|
|GN|`TheLiying-cloudtest/reconstruction/cells/g0_negative_extension.inc`|`b63bb1d20235297ce2180003cc7c76c3052bfff8372aa9875d5f5a278face300`|
|GP|`TheLiying-cloudtest/reconstruction/cells/g0_positive.inc`|`0be2026e1b2592a2b76d24464bdac6b4e5036471a834efc4789ee088fcc97784`|
|H176|`output/thermal-g3-theta-common-20261129/FINAL.json`|`e44c5552b7f23a1810515d86ab2e596df421435373182456b70a65652dfd9ddb`|
|H177|`output/thermal-g3-theta-binding-20261130/FINAL.json`|`403f73dbf2e9e5d1b3a065f6c37882ffbc28e8eebfca387de8bc6ea957076a91`|
|H178|`output/thermal-g3-theta-timing-20261130/FINAL.json`|`e503eea2974d9b81b57f71785d2a8d6a32dd4a4264301f14e65f3fdbfc11f5e6`|
|H179|`output/thermal-g3-sigma-run179-20261130/RUN179_REPORT.md`|`e736dda66bc5f5e40d3415a83f3580bd7e46309e4d3129400fd06bd5397361e9`|
|H180|`output/thermal-g3-yaw-theta-run180-20261130/RUN180_REPORT.md`|`0732107e672c98ebc655e5faa3f8fe4b395f46584338a3bf037e0cf80751e10b`|
|H181|`output/thermal-g3-yaw-theta-run181-20261130/RUN181_REPORT.md`|`6cebaa206f6b41f963bbfd54c1a9b7ad8bc6452b7d1fb08fe1d8a8132b1f5bcf`|
|H182|`output/thermal-g3-yaw-theta-run182-20261130/RUN182_REPORT.md`|`e8a8002541246174577ce7852c4793132e7f6f628a3664288c383f1396392e6d`|
|H183|`output/thermal-g3-yaw-zero-run183-20261130/RUN183_REPORT.md`|`c9eb20c9a820086becfc09776525907ed33935443486cb20182b2813cfb54baf`|
|H184|`output/thermal-g3-yaw-theta-run184-20261201/RUN184_REPORT.md`|`772267a01fb23bb9dec6af7cce72027f75579b1d96302e52c17a507e3c817e31`|
|H185|`output/thermal-g3-planar-run185-20261202/RUN185_REPORT.md`|`55b05e4ed0e258b85535a502106205f3b3f9219567f79ab64880f61838df4aed`|
|H186|`output/thermal-g3-brake-run186-20261202/RUN186_REPORT.md`|`dfbe11fd4a74e79d6ca823ff5dffed146b41a389b08d2198188aebffc69ff130`|
|H187|`output/thermal-g3-gyro-confirm-run187-20261203/RUN187_REPORT.md`|`1636fcdfba01e65ad926096624c4bee19fee1740eba7db55a3154aca195cc370`|
|H188|`output/thermal-g3-gyro-startup-run188-20261203/DIAGNOSTIC_RESULT.json`|`a6c7e6fb2c7806b015f96373f50cd5c1ee8d3a562f160ac6af3896f0202d1106`|
|H189|`output/thermal-g3-gyro-limits-run189-20261203/RUN189_REPORT.md`|`a2dae7fb18f022379a2b1ee1c210fd61fc36a895b1f6ea8b493fbdec61fcf396`|
|H190|`output/thermal-g3-gyro-root-run190-20261203/ROOT_CAUSE_REPORT.md`|`91825af46e8b58f31ecfab8d65ec8eaff6c10b4b97c32c7afd8addeb63d194ac`|
|H191|`output/thermal-g3-gyro-supply-run191-20261203/RUN191_REPORT.md`|`e57cb11e0ebfa25f7e894039bd98784dde02647644798b2252d58194790567c6`|
|H192|`output/thermal-g3-gyro-refine-run192-20261203/RUN192_REPORT.md`|`b21a962b561ecb4d29ff3a32defd9dff2d590d9d9dbddf769c8410c21a7920b5`|
|H193|`output/thermal-g3-gyro-confirm-run193-20261203/RUN193_REPORT.md`|`f4051ae7554f1b2e87645a2e4ccae3c391058406b56c35de74b0eaaf10bd587a`|
|H194|`output/thermal-g3-gyro-reset-run194-20261204/RUN194_REPORT.md`|`547712349d53b1f3cdeb2ddca1b1751315872b510248b1e451aa0a94a29c0e67`|
|H195|`output/thermal-g3-gyro-reverse-run195-20261204/RUN195_REPORT.md`|`8cf83b5d1869eb2d0eeb3136981407cde205e8b51efc8ff5777530dedea95058`|
|H196|`output/thermal-g3-gyro-stop-run196-20261204/RUN196_REPORT.md`|`fa3b298faab81c5ea2c6b5bb1c43c21781ad80fa18ce416a17d3405f9bf129ed`|
|H197|`output/thermal-g3-gyro-positive-run197-20261205/RUN197_REPORT.md`|`e817dc1baddaab875eb6e5b9dd00f9fcec68336319dab3fdc10df13a65b3ec3c`|
|H198|`output/thermal-g3-gyro-matched-run198-20261205/RUN198_REPORT.md`|`9dc2926636af16060e2dd25ad5e1bfb5a38ca7f69fcb38684669cb6c24370a66`|
|H199|`output/thermal-g3-gyro-rf-return-run199-20261205/RUN199_REPORT.md`|`e8177d80d62e2c6fddcf4427faf6f74c8ac12eb1432b9e2103ae1886a22bef0f`|
|H201|`output/thermal-g3-vestibular-frontend-20261206/delivery201-203/FRONTEND_BATCH_REPORT.md`|`92ba7a8fbde05c0bb40e128aa5f99668933592d6ca0839f0c7e0e7f33d51dd1b`|
|H204|`output/thermal-g3-vestibular-run204-20261206/RUN204_REPORT.md`|`d06b47bcc4a147fb6d806c25094553ec6330d2a54351ca8a38baff42df1c5715`|
|H205|`output/thermal-g3-planar-modes-run205-207-20261206/PLANAR_BATCH_REPORT.md`|`e861238bef1c7eb29f2cf229be2c66291ba2eae963a876212ed93be19c15edaa`|
|H208|`output/thermal-g3-kcl-run208-209-20261207/delivery/RUN208_209_REPORT.md`|`7a0172aee27024517ed0bb8ba1fbc6d8228cdaf854663d78f4020e2c38d08b75`|
|H210|`output/thermal-g3-theta-order-run210-211-20261207/THETA_ORDER_REPORT.md`|`dc49a93b3a2d42464eca42eab301dee280fe38663d0ac69b126bb7d7e651d579`|
|H212|`output/thermal-g3-serial-3d-run212-213-20261208/delivery/RUN212_213_REPORT.md`|`f80f2f0aa8d8281c3cdaabc8c048887e5d233d64e59519d89989d6981ee165ab`|
|H214|`output/thermal-g3-relation-instances-run214-215-20261208/RELATION_INSTANCE_REPORT.md`|`144fe453f09027cfc2d4322ae1677a62af88fd604c4e6bae7eff35f7c2e79ef9`|
|H216|`output/thermal-g3-passive-relation-run216-20261209/RUN216_REPORT.md`|`c40eff5e715f3f16fe2cfab1d132cbf2cff63b59d184eda88783d0327974f1b9`|
|H217|`output/thermal-g3-history-read-run217-20261209/RUN217_REPORT.md`|`2566faf718b38e93e0026fa117ee7cad67554d32d0f17d9e184cfcdac8395463`|
|H218|`output/thermal-g3-online-history-run218-20261209/RUN218_REPORT.md`|`d1bba76e51ddb0dfb829a1b80bb013dca170e523eb10688776522fba8e925de4`|
|H219|`output/thermal-g3-online-history-run219-20261209/RUN218_219_REPORT.md`|`9f3fa91e10343722c42d3d78aaf11beaad209b7e01e077dbd906d71930098252`|
|H220|`output/thermal-g3-theta-replay-run220-20261209/RUN220_REPORT.md`|`e75f36ddb14cbff289aff9df34cba72451bc59fd30345b5be612d2e5f3f59142`|
|H221|`output/thermal-g3-theta-replay-run221-20261209/RUN221_REPORT.md`|`8ddaa987cc6501fdb2055001c03ed6c3eafb0223d2a3dd7227fb444731caa75b`|
|H222|`output/thermal-g3-theta-replay-run222-20261209/RUN222_REPORT.md`|`ee9ab8f4051f9297b25acc75afff6f9d8f4fbff2fa9d43675ca1a3b801604fa8`|
|H223|`output/thermal-g3-shaper-run223-20261209/RUN223_REPORT.md`|`4b427b25ff872aaa897eae3e92b1a5e151f68f894d0c4f8b6b971eaf601af59f`|
|H224|`output/thermal-g3-online-shaper-run224-20261209/RUN224_REPORT.md`|`e4824399bea676e29cde743e753379e4f516be7fca448246b84d7f2f1e86c9f7`|
|H225|`output/thermal-g3-theta-bias-run225-20261210/RUN225_REPORT.md`|`016d79c7295eb89bbc5b64c63ba966bfb72768eab2c3af4bbecc2195929d1a3c`|
|H226|`output/thermal-g3-theta-bias-run226-20261210/RUN226_REPORT.md`|`75ddf4790bae8d543b40dcdbfb9a1849aa5bb14ec4d3e519e82742313a40b90e`|
|H227|`output/thermal-g3-spatial-pair-run227-20261210/RUN227_REPORT.md`|`0cdb7539c9a5d7a86afe572c4672b986526e8155194883c713764b2132bec4c9`|
|H228|`output/thermal-g3-spatial-split-run228-229-20261210/RUN228_229_REPORT.md`|`9043c9d09b6e918723cf3c4d68b04083da2da22c83e32fd73bf9c95a5f9d86e4`|
|H229|`output/thermal-g3-spatial-ready-run229-230-20261210/RUN229_230_REPORT.md`|`1a7a3026e2597d59b8cc066c77f5559a7281c821cb28eaf1158dcffd08d7c1dc`|
|H231|`output/thermal-g3-spatial-transition-run231-20261210/RUN231_REPORT.md`|`fe99ff3f2e8aad70fdd44776b84f497a05368f735971892c720560b6c31a27c6`|
|H232|`output/thermal-g3-spatial-tstep-run232-20261210/RUN232_REPORT.md`|`1303e279eb9ad45228d391b7d9a881703b29091495c432372c7101f8535acdd2`|
|H233|`output/thermal-g3-spatial-tstep-run233-20261210/RUN233_REPORT.md`|`9b88b049c9630c605d283fd5d329cd8d2aecd1b181a809a9dd4a0b502af7a2c0`|
|H234|`output/thermal-g3-spatial-common-run234-20261210/RUN234_REPORT.md`|`596d593e90d166d5fb88b2996c32370d9911c9afe0cc387175829b56305e18bc`|
|H235|`output/thermal-g3-adapter-batch235-240-20261211/BATCH_REPORT.md`|`9ac62accc1d0e25ec96da2d37bc361d838851d4a73a2f48d2508ab90d7febb28`|
|H241|`output/thermal-g3-b1-run241-245-20261211/PARTIAL_RESULT.json`|`7b95b591ca8ac815dabc13b0129f4731678bff912c1f4e76f78de53c82c0db96`|
|H243|`output/thermal-g3-b1-quiet-run243-20261211/REPORT.md`|`58b4d8ef96e20d597a2f2f34a0084b1ec5f8b64334871bc31257d67586079b76`|
|H246|`output/b1_recovery_20261212/B1_RECOVERY_REPORT.md`|`719eea55553eeee4b251f8659c549935baa097278b9bc9115d67fceead8cd3e0`|
|H248|`output/thermal-g3-b1-run248-delivery/RUN248_REPORT.md`|`56962f337af028d7cd56d334106db27e50bb9b400db570655174737386d60e91`|
|H249|`output/thermal-g3-b1-run249-delivery/RUN249_REPORT.md`|`a0ba5fbe08daddd3dadf4d2dc0268fd4514bd253886eb7f7b07c39b34bfd2a02`|
|H252|`output/b1_ab_delivery_20261213/B1_AB_REPORT.md`|`fb033f53523ac2499b3cb41a56b84748aa824ec96574631396a4bdb5f370a5e5`|
|H264|`output/b1_rec_delivery_20261213/B1_REC_REPORT.md`|`34da2f7100ddced7ff93786aa5cb5279e91c5814aa2efe4f0fdc8fb6026f3129`|
|H272|`output/b1_delivery_272_274_20261213/B1_272_274.md`|`685d72be65761dc9306c821b92a55e7e593098aafafd0a9add8cb50a718df143`|
|H280|`output/b1_delivery_280_284_20261213/RUN280_282_REPORT.md`|`84c8b0c8848a6e186155aed4274218db0413e71458d31c5234fa5b4e32c757a5`|
|H283|`output/b1_delivery_280_284_20261213/RUN283_284_REPORT.md`|`b88b37a060820d9770af35365bc8f94a4fc64f3ac64e79016ea4e8229765ffa6`|
|H290|`output/triad_native_20261214/TRIAD_NATIVE_REPORT.md`|`024edc74f4e6c5762e15fe6d6f117b2ae457219b8c6117275d7536db65fde3b7`|
|H296|`output/fork_native_296_299/REPORT.md`|`6d909beaea98e22efe650c2e1afb6d9be294b7fe8fcb19ee689d3c6c50b739aa`|
|H302|`output/ZX_302_R1_ANALYSIS/REPORT.md`|`fbaf6588999c7210d12cac8012a523b2a67e48a5958c93e5d682e42c98aa9e54`|
|H303|`output/ZX_303_ANALYSIS/RUN303.md`|`1645ca934ea7b1c957bb12cd7e2147c86a397359c4593de0f0264a5e52a9a56e`|
|INH|`output/ZX_303_INHERITANCE/REVIEW.md`|`a39a2510f006a8e0e9d960a209690b84e50cc4e334f3994523ee90165e1218b4`|
|INT|`TheLiying-cloudtest/docs/INTEGRATION.md`|`5fb2a06e3868e6b842b1963c95461cb057d120b6deb181082624c1b0c98f90c0`|
|J|`output/joint_zx/JOINT.inc`|`dd3fade1820d73bd88114ad18049b40e118ad06e6f3217c45c48164850a712bb`|
|JB|`output/joint_zx/JOINT.inc#isolated_bias`|`7edf96b55ae41fc29b8deaa5857444a500aa1c6ead1243aff58e6abc3579bbfb`|
|JC|`output/joint_zx/JOINT.inc#cm_adapter`|`81271d9778143155ac36fdabeb24d7ada0ffe673323a4d2ab248d1a7ac4e5d1d`|
|JF|`output/joint_zx/JOINT.inc#fork_g0`|`bf7dd411087c146bc65bbdab77f561253b72f629f2d7bbdb5bd6fb78b4baeca5`|
|JG|`output/joint_zx/JOINT.inc#g0_sensor`|`64a0c19f148166ab3ae8654f5cde6c391c7fc967ded2f0d372381f5f54d0ca74`|
|JS|`output/joint_zx/JOINT.inc#sigma_pair`|`569f839d6c7a95e6eaaf1eba5911d3c1f0083716564091f787b1242d1fa6d6a5`|
|JT|`output/joint_zx/JOINT.inc#theta_core`|`5f43042d549b3996490d6134f61a4647a6aaef987883d135ee7d233210eb183c`|
|LAY|`TheLiying-cloudtest/docs/JOINT_ZX_LAYERS.md`|`3f713cdb2f3aa04327ed40562d12968573d43fc6437e512816f51a990912ac77`|
|LD|`TheLiying-cloudtest/reconstruction/cells/load_driver.inc`|`39f113c040402cffca6af171aafc3de7119a89663d58c3fb3a4a76309a73376b`|
|LIB|`output/joint_zx/c05_ekv26_typ.lib`|`f6acb2379baacfdb5f53cfc30015f3b7c5690bb1118a5e32a678b76c0b739634`|
|LIN|`TheLiying-cloudtest/docs/G0_LINEAGE_AUDIT.md`|`b35a1ee706238a62f5daa5e6f338f746ec7ed61a781e78dda195c07938700929`|
|ME|`TheLiying-cloudtest/docs/MOTHER_EVOLUTION.md`|`56dbb2d1b956fb4e7e9e273ba1a0352223c7763669d201bc5a4cb54b538cfc1f`|
|MP|`TheLiying-cloudtest/docs/MOTHER_PRINCIPLES.md`|`1fe5b103e3ba56f2c67b20176d64deb033b88f019414478c6de10cdd2360b38f`|
|MX|`output/joint_zx/MOUNTS.json`|`6b39294eb7863d16dd19c28672df7ddc72796bb696aa7818c0318128691f8133`|
|MZ|`output/G0_Z_SIGMA_DRAFT/MOUNTS_Z.json`|`894a0a9c33c22f033d995ad2ab4d0ab68ad4b3318808760c837df5f7d8e53eef`|
|OD|`output/G0_Z_SIGMA_DRAFT/open.diff`|`907540180a5f9bb33666900237753376f9ca7ec1e608e6d01da5394f8bc0c163`|
|OSDI|`TheLiying-cloudtest/THERMAL-G3_actual_host/native/models/ekv26_linux.osdi`|`7c07ae3728941189b77bf0ecfca5ebe56473d01eedc6ea59c46cc32bfdb9a43f`|
|PA|`TheLiying-cloudtest/THERMAL-G3_actual_host/vestibular_rebuild/planar_relation.py`|`924ad195ce9e7baf88e5167bc5351a49d3df76943b54074a4edcaeccd32322c8`|
|PORT|`TheLiying-cloudtest/docs/G0_PORT_MATRIX.md`|`2090ac2f9c77a13a8626c5690a4eb07ba6e5438bbfe928953bcf8941330b5ba9`|
|PT|`output/ZX_303_CHARGE/points.csv`|`738a7d461abd7678d60c4f9c06932d759557e4a5bda5263ccd3a790b438f0913`|
|SD|`TheLiying-cloudtest/reconstruction/cells/sigma_double.inc`|`e0f384a1f4f844ac7fb132cc7f3a58721d407b1313594e3c0c7d4be80a61406f`|
|SS|`TheLiying-cloudtest/reconstruction/cells/sigma_single.inc`|`78c7de7d65327a4fbcc48e8c1519e762baa4a8adbca8359be54d621b5f6b4f23`|
|STA|`output/G0_Z_SIGMA_DRAFT/STATIC.json`|`f2a8ecc16e227c511c72de93241404fa0bef638921190b17483898c27eb65ebc`|
|T176|`output/thermal-g3-theta-common-20261129/RUN176_REPORT.md`|`016f3e3d0108054836f5806c43d201af6e2edf2824bffdd7669ecc9e3067557f`|
|T177|`output/thermal-g3-theta-binding-20261130/RUN177_REPORT.md`|`0b305ef3266430a5087978d5a3dec365fc5c6592f238b9aeb9f21eac07682a64`|
|T178|`output/thermal-g3-theta-timing-20261130/RUN178_REPORT.md`|`c03950ac4ef771475e7e60c122cbc1bac11c5b85517290ccecea2eaf1b7aa182`|
|TB|`TheLiying-cloudtest/THERMAL-G3_actual_host/execution/thermal_g3_q1/netlists/build.py`|`399a4a315db623fa13070206f599e57793fde95bc327bb69ce92ff369ed1b2fc`|
|TF|`TheLiying-cloudtest/THERMAL-G3_actual_host/execution/thermal_g3_q1/FREEZE_Q1R.json`|`6d0bec4bd1b68ebf60ad5f2240d16227738c13263348880aa0eeab0551b21d48`|
|TG|`TheLiying-cloudtest/THERMAL-G3_actual_host/execution/thermal_g3_q1/netlists/build_thermal_g3.py`|`eb38c797cf1dbc9446172d4c7fb8b17b48f0a66f8c876a263c6c472b8b42ade5`|
|TH|`TheLiying-cloudtest/reconstruction/cells/theta.inc`|`5daaf83bafa5a0cef9c333b748e71284effab2a2952c4fbe38375949ea3182f1`|
|TL|`TheLiying-cloudtest/THERMAL-G3_actual_host/execution/thermal_g3_q1/netlists/ledger_plan.py`|`81fac8428fb3a63ce54c5cbc7b22a8c911ec394277104b2b3d5b423b59b85729`|
|TM|`TheLiying-cloudtest/THERMAL-G3_actual_host/execution/thermal_g3_q1/netlists/neuron_mother.py`|`58dff803a651914c58158c13a143b517c642c16e857b0674a88946ff44f81634`|
|TN|`TheLiying-cloudtest/THERMAL-G3_actual_host/execution/thermal_g3_q1/netlists/neuron_nrc.py`|`dbedcaf0b2a9d8cace6eb29fef5795d341e6998281fbfd8e90d780795c2bea6c`|
|TO|`TheLiying-cloudtest/THERMAL-G3_actual_host/execution/thermal_g3_q1/netlists/occurrence_port.py`|`183cb02a7fda4b056712789b841f6d9f03ccf84d1c0b046b0f6ce57c235038f7`|
|TP|`output/G0_Z_SIGMA_DRAFT/TplusZ.pwl.inc`|`c2c834b1bfa6a4daabdc10c7b8c07dd89defcbc5740533b4dc907cd486af2d86`|
|TPARAM|`TheLiying-cloudtest/THERMAL-G3_actual_host/execution/thermal_g3_q1/netlists/params.py`|`09a1a34c8990e5371b7518f112749ce692bbbc57e465d4aa48e5aa0aaed821b0`|
|TR|`TheLiying-cloudtest/THERMAL-G3_actual_host/execution/thermal_g3_q1/README.md`|`2faa19117af12843423d6f309155efd56ff77252426a4a7381aba074fe755fb4`|
|TRI|`TheLiying-cloudtest/reconstruction/triad.py`|`79d79be80d9415bc78bd3a5053ae809820b2a93e12f46a52967fdf1193e8daf8`|
|TS|`TheLiying-cloudtest/THERMAL-G3_actual_host/execution/thermal_g3_q1/netlists/spatial_graph.py`|`15452f5003e76a70e965fc24cbd75b9e8f24e2051ac5715c601d06f9245313ed`|
|TU|`TheLiying-cloudtest/THERMAL-G3_actual_host/execution/thermal_g3_q1/netlists/bundle_physical.py`|`f61a47ce2add2b38e6daf9e44507853a1ed1fb8a708df8a5a09f4e11cf1916f4`|
|XP|`output/G0_Z_SIGMA_DRAFT/xy.pwl.inc`|`9c35037211da6c429b0cb5d9bc6a8685a86a8d637d8ed4b74c70924666fd1b3b`|
|XY|`output/thermal-g3-spatial-pair-run227-20261210/run-227/motion/xy/WORLD_3D_STATES.npz`|`904cda608189a10204279115bbc78064a9902051d4f8b4b86334e02f3c7cd22e`|
|ZIP|`output/G0_Z_SIGMA_DRAFT.zip`|`50fd630ff15a3b785874f258b951bd1ce0137329cf463dc7361dae6797ee0b93`|
