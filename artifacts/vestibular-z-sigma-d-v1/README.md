# 石耳 Z 轴 Σ 冻结记录

[三工况裁决与证据索引](VESTIBULAR_D_ANALYSIS/REPORT.md) · [阶段 A–B](VESTIBULAR_AB/SPEC.md) · [阶段 C](VESTIBULAR_C/REVIEW.md)

范围限首峰双向带载、断边复接、TplusZ 主动共模抑制及其尾窗局部恢复。镜像末态仍有保持，Cdir 接入未验证。累计启动 300 次，本次离线新增 0 次。

VESTIBULAR_D/measure.py 和 WINDOWS.json 保留原始错误电流符号。修正版 measure_corrected.py 用实际端电位与 EKV26 类型判断漏端注入，读取已有 OTA 尾节点。原冻结监督程序仍引用旧版。运行源码为原宿主快照，依赖原目录、外部归档工具、模型与凭证。完整 RAW、签名和缓存未纳入仓库。阶段内原始散列清单也可能引用未随附的外部材料。

## 离线复核记录

在原宿主仓库根执行 `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python -B artifacts/vestibular-z-sigma-d-v1/replay.py`。依赖原宿主 FORMAT.json 及 /tmp 下三套已校验列缓存。此次三项均通过。

- xy、minus_xy-R1 各核对 3.000–3.130 s 三臂双向事件、负载、驱动与 OTA 电流。独占起点分别为 3.014010262 和 3.014010264 s。镜像缓存取自与 R1 逐块同散列的第 298 次前段。
- TplusZ 全 757895 行与独立修正表一致，事件与冻结表一致。共注入 0.408884711–1.138660004 s。
