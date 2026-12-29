# 阶段 E2 · 音叉 X 方向关系

先读 [六场裁决](E2_CLOSE.md) 和 [逐场账本](E2_ledger.csv)。累计 #317–#319 为静息和双向基线，#320–#322 为相对 #318 的正向消融。#320、#321 的 mid_cd 全迹比较超出原门限，严格综合项仍为 UNMEASURED。

- 两个 OFFLINE 目录保存冻结的网表、装配、输入及读出合同。E2_F_CONTRACT_319 记录消融设计与判据。运行源码见仓库 tools/bridge1312_e2 和 tools/bridge1312_e2a。
- 两个 STAGE 目录保存冻结、启动与退出记录、独立 OP、首帧、原评分及 VERIFIED.json。按 E2_ledger.csv 的 score_sha 可检查各场 native/scores/SCORE.json。
- [块索引](E2_blocks.csv) 保留 2,215 块的对象键和散列。完整 RAW、批量键表及凭据未纳入 Git。原宿主路径、外部依赖和软链接关系以原冻结记录为准。OSDI 模型沿用仓库 THERMAL-G3_actual_host/native/models 中的版本。

在本目录运行 `sha256sum -c SHA256SUMS` 可核验快照。ledger.py 和 common.py 为原复算源码，依赖原宿主数据，复算会写出表格，应使用独立副本。
