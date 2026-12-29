# 阶段 E3 · 石耳 Z 正向 Cdir 启动前快照

范围为 E3_Z_CDIR_f 的冻结接线、物理输入、观察合同、运行与评分源码、离线核查及工程冻结。E3_Z_CDIR_OFFLINE/runtime 保存当时的运行封装。E3_Z_CDIR_STAGE 只收录 ENGINEERING.json 和 FREEZE.json。本目录不包含累计 #323 的运行现场、实测结果或科学裁决。

- 离线冻结 SHA-256 为 `ab66556c29e121c7dc69da19a46ffaec9c130727c5d890b561a395f9e7952b59`。
- 最终冻结 SHA-256 为 `654300e09d2f2a743bc7ba79e35b1460947a490e929c3ec1a571ae40c700b681`。

在本目录运行 `sha256sum -c SHA256SUMS` 可核验快照。原冻结清单保留宿主路径和外部依赖的散列。批量对象键表、传输凭据及工作盘运行文件未纳入快照。OSDI 模型见仓库 THERMAL-G3_actual_host/native/models。快照用于复核，不应据此重复启动实验。
