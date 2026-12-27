# 石耳 Θ G270 镜像批次 · 离线交付

当前账本停在 #314。只预留 D4_Z_THETA_G270_r（候选 #315）和 D4_Z_THETA_G270_r_ctrl（候选 #316）。完整物理合同见 [Z_PROTOCOL.md](Z_PROTOCOL.md)，复位计量边界见 [SH1-REVIEW-314.md](SH1-REVIEW-314.md)。

## 只读依赖与接续

生产根为仓库同级 output/Z_THETA_BATCH2。引用阶段 C 资产和第一批 inputs 的七个冻结文件，不重新生成运动。脚本与通道完全独立。复核两场 World 与六路 PWL 逐点一致，并按冻结地址顺序核对截至 3.420 s 的输入前缀。该比较不能保证原生轨迹相同。ENGINEERING.json 索引后端、模型、历史交接、A200、输入与新模块，单独克隆不能替代原工作区。

r 取左站保持写入、右站脉冲读出。双方向都评分，撤除场仅向 r 绑定主场读窗。主场没有完整 B 时不构造假读窗。r_ctrl 开始前和评分前均复核主场交接与 SCORE 散列。主场阴性不构成工程失败。

## 离线命令

在仓库根执行，保留 Python 断言。自检使用本地对象替身，拒绝发起连接及启动子进程。自检打印新测量值，不覆盖 evidence。check 复核既有离线身份并输出实时资源，验收需查看 resources.admitted。

```sh
OPENBLAS_NUM_THREADS=1 python3 -B tools/bridge1013_r/selfcheck.py
OPENBLAS_NUM_THREADS=1 python3 -B tools/bridge1013_r/production.py check
```

BUDGET.csv 以 #313、#314 的已签收轨迹日志解压长度、本地压缩长度和 STORAGE 为参照，另计每场 0.25 MiB 规划余量、17 字节/非零步及单个 8 MiB 待传块。场次按顺序累计保留文件。未覆盖长时断网、多块积压及其他盘占用变化。每次启动及装配后都要重测 768 MiB 门限。历史记录仅支持规划。

## 待签与授权

Z_THETA_BATCH2_KEYS.txt 每行一键，4,201 个唯一键。GET 与 PUT 均需签名，建议 72 小时。签名保留在仓库和生产根之外。收到签名并获授权后方可进行远端准入和最终冻结。两个进程各需单项授权，禁止自动重试或连跑。真实 OP、归档、传输和科学裁决均未执行。恢复与取回步骤见协议第 4 节。
