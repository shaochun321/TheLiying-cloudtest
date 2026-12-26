# 音叉 Θ A200 R2 归档接入与恢复说明

## 归档封版 · ordinal #312

双向正式运行和归档已经完成。参见 [收口与版本继承](CLOSE.md) 及 [逐次账本](evidence/ORDINALS.csv)。以下为旧版 0b407279 的启动前说明，保留其历史上下文。旧命令绑定 #310 和旧冻结，不用于启动下一批。

## 启动前裁决

本次交付含 853 列监督和存储接入、一个历史样本的 COS 回执、工程冻结与启动前只读核对。没有创建 ngspice 进程，启动总账仍为 310。没有部署到旧批次，没有上传任何正式运行对象。未给 A200 长程运行授予执行或科学资格。

- 原 #307、#308 均为 ABORTED_PREFIX_ONLY。#308 前缀的正向迟到读出、发放与约 94.021 mV 带载证据继续保留。2.40 s 全程、末窗恢复及镜像方向仍未测。不得跨场拼接，无法从已退出的进程续算。
- IX600 的 58 项合成隔离验收和 #309、#310 微型台架沿用既有记录。这里没有重新做这些测试。真实单键回放使用已冻结的 bridge853-v1 样本通道，生产版独立使用 bridge853-v2。新生产入口仅完成静态接入核对，未实测其长程网络中断、暂停恢复、发布及评分全过程。
- 本轮查空收到 COS NoSuchKey，防覆盖 PUT 200，GET 200，校验后同步签收才释放本地队列中的临时块。重开队列后第二次 GET 200。对象共 382,434 字节，解码 159 行 × 853 列，共 1,085,016 字节。取自 #308 零基行 265216–265374，未加入历史索引。evidence/RESULT.json 保留各散列与起止时间。before_release.json 确认首读通过时块仍在且签收数为零。原始尾段、索引和历史收据保持原样。
- 三份既有冻结核验 186 + 214 + 14 项，按清单计数，包含重复依赖。两份 40,380 字节原生头及对应 OP 分别回读，853 列、152 个就绪条件均匹配。130 路 Id 由原评分器与观测合同登记。工程锁定身份见 evidence/ENGINEERING.json。evidence/CHECK.json 的 cos=false 是离线命令未访问网络。
- X_THETA.inc SHA-256 为 216a9a12576f48ec5b6cc4ebed58ba9cde87bd772ab059e8835c47200e40cace。沿用原 f/r 网表、PWL、模型、积分选项、单线程环境与评分源码。没有改动 G0、Θ、Σ 或科学阈值。

## 执行边界与文件

代码相对 TheLiying-cloudtest 仓库定位 /workspace/output。依赖本机原 D3_X_THETA_A200 与 R1、微型验证档案、原生后端、OSDI、Python、NumPy 和 zstandard。Git 提交保留代码与小型凭证，不包含历史原始数据、私有签名或后端二进制，单独克隆不能复现实验。正式目录为 /workspace/output/D3_X_THETA_A200_R2，独立于限额 6 MiB 的微型目录。A200_R2_KEYS.txt 可由 channel.batch_keys() 按换行符拼接且保留最后一个换行重新生成。

从仓库根执行只读检查 `OPENBLAS_NUM_THREADS=1 python3 -B tools/bridge853/production.py check`。此检查以累计 310 为准。其他命令仅供获得相应授权后使用。

1. 传输准入用 `production.py admit SIGNED_PATH`，由 Python 以 -B 运行。签名放在仓库和正式目录外。独立前缀共 3,113 对 GET/PUT，含 3 个探针和两向各 1,555 项。每向 1,536 个块、16 个元数据分片及 transport.bin、admission.json、INDEX.json。校验域名、键、签名唯一性及两种期限，最短余期需大于 10 小时。实传探针取已有回放凭证，另按原合同每向校验 8,000,000 字节传输。通过后生成 COS_READY.json 和 FREEZE.json。当前只生成 ENGINEERING.json，不可替代正式冻结。
2. 单向入口为 `production.py start f FINAL_SHA256 SIGNED_PATH`。只允许在正式另行授权、总冻结匹配、实际资源通过且占位为空时使用。每次独占 JOINT_SERIES.lock，创建进程后登记 STARTS.jsonl。计划正向 ordinal #311。无自动重试。反向另用 r，须有正向完整 VERIFIED、身份核对及 HANDOFF 合格。沿用原迟到、隔读和 POR 交接条件。科学阴性和工程故障分列。没有自动接续、变参或 Z Θ 入口。
3. 初始资源门为持久盘至少 768 MiB，临时盘至少 1.25 GiB，cgroup 与内存余量至少 7 GiB。待传配额 256 MiB 按需使用，每次预留 8 MiB 提交空间。持久盘余量 ≤586 MiB、活跃 RAW 超过 350 MiB、可用内存低于 2 GiB、临时盘低于 640 MiB 或待传不足时请求暂停。恢复要求以上条件解除、持久盘大于 600 MiB、队列 ≤64 MiB、RAW 小于 192 MiB。512 MiB 为底线，外部占用突增仍有越线风险。/tmp 尾部、进程及未落盘状态不能保证跨宿主存活。
4. 原生头按 Binary 标记解析，OP 与首行复核，保留两个整块写入间距。每个 1,024 行块或尾块按原列编码，持久写、解码、日志同步后打孔。上传线程依次核对键和对象，签收后才释放。退出后核对日志、点数、终头、长度与 2.40 s。队列签收排空后完整 GET，校验对象与逐块解码散列、列偏移及时间顺序，给原 ArchiveVectors 提供临时列缓存。评分后分片校验元数据，最后发布 INDEX 并生成交接记录。

## 中断恢复

- 所有传输先 GET。仅收到明确 NoSuchKey 才防覆盖写入。无 COS 错误码的 401/403 走 15、45、120 秒，5xx 或超时走 300、600、900 秒，每次先查远端。明确拒绝、身份冲突或预算耗尽交人工处理，禁止覆盖。
- PAUSES.jsonl 中出现 REMOTE_PENDING 时确认监督 PID、子进程 PID 和出生时刻、停止状态、现场签收及错误。仅网络恢复且身份无冲突时，必要时将相同键集合的新签名原子替换到同一路径，向仍在等待的监督器发送 SIGUSR1。监督器重验后只重开传输线程，满足低水位才对同一个求解 PID 发送 SIGCONT。FINAL_REMOTE_PENDING 对应求解后回读或发布时的等待。禁止直接向 ngspice 发送唤醒信号。日志与签名均需保留原始身份，新签名仅适用于本场传输恢复。
- 签收与文件之间存在矛盾、出现 .writing 残留、键耗尽、监督器退出、身份冲突或 REVIEW.jsonl 时停止，留存现场，人工核对。上述信号无法复活已退出的监督器。严禁重启同一工况，严禁以打孔文件代替原 RAW。断网可暂存并暂停，未提供宿主崩溃后的求解器检查点恢复。
- 从签收的 INDEX.json 依次下载并核对 meta 分片，提取元数据中的 archive/FINAL_HEADER.bin、BLOCKS.jsonl 和 receipts.jsonl。逐个按 receipt.key 取回块，核对 record.object 的字节数和 SHA-256，再按 bridge.decode 和对应索引解码，顺序拼在终头后。以 RAW_IDENTITY.json 的 reconstructed_raw_sha256 校验全体。索引未发布时只能登记已有证据，不能宣称完整。
