# 阶段 D 第二批 · 音叉 X 轴双向 Σ

[原生裁决报告](D2_X_SIGMA_RESULTS/REPORT.md)按 OBSERVED、NOT OBSERVED、UNMEASURED 分列，详见[启动及归档账本](D2_X_SIGMA_RESULTS/LEDGER.csv)、[事件夹区](D2_X_SIGMA_RESULTS/EVENTS.csv)和[窗口统计](D2_X_SIGMA_RESULTS/WINDOWS.csv)。

三项共用 [FREEZE.json](VESTIBULAR_D_X/FREEZE.json)，SHA-256 为 `455ad62510ef1e718840924a1b91207cada2687589e576727cff20f85276d8ad`。

|实验身份|累计原生启动序号|接受点|无损块|归档回执|
|---|---|---:|---:|---|
|D2_X_SIGMA_Rp|ordinal #301|420,956|206|[VERIFIED](VESTIBULAR_D_X/01_Rp/native/VERIFIED.json)|
|D2_X_SIGMA_Rm|ordinal #302|421,217|206|[VERIFIED](VESTIBULAR_D_X/02_Rm/native/VERIFIED.json)|
|D2_X_SIGMA_S|ordinal #303|19,273|10|[VERIFIED](VESTIBULAR_D_X/03_S/native/VERIFIED.json)|

三项各启动一次，均保留 468 列并完成到 2.40 s。双向首窗、断边与复接、共占和带前史的换向按[预注册协议](VESTIBULAR_D_X/X_PROTOCOL.md)分别解释。f / r 表示右站 / 左站活动占优。阶段 E 的 Cdir 外驱及 Θ 资格仍未测量。

## 继承与校验

- [阶段 C 原电路、观察表和物理输入](../vestibular-z-sigma-d-v1/VESTIBULAR_C/)沿用提交 `df9028b6fd7d93035edc324d6a7d98845256508f`。本目录保留本批实际运行卡、监督及评分源码、[静态核销](D45_REVIEW/)、[石耳 Σ 收口与阶段 E 接口边界](VESTIBULAR_D_X/Z_CLOSE.md)及[离线回归](VESTIBULAR_D_X/replay/)。
- [OFFLINE_FREEZE.json](VESTIBULAR_D_X/OFFLINE_FREEZE.json) 的 SHA-256 为 `7798c75ac14ff5a67623bc2f8568342c6f3adbd40dc76c38a7bed828a8838cf7`。两份原冻结清单都使用原宿主路径，包含外部依赖。运行脚本及 verify_delivery.py 依赖原宿主目录和数据。
- 在本目录执行 `sha256sum -c SHA256SUMS.txt` 可校验本次 Git 快照。外部证据包 `D2_X_SIGMA_EVIDENCE.zip` 的 SHA-256 为 `dca82ed66b5ba29315f80b089bb6970186ad07753c0252282ec3f93ef423f577`，其 [225 项载荷清单](D2_X_SIGMA_RESULTS/EVIDENCE_SHA256SUMS.txt) 适用于解压后的包根目录。
- [422 块 RAW 索引](D2_X_SIGMA_RESULTS/RAW_BLOCKS.csv)和[取回键名](D2_X_SIGMA_RESULTS/GET_KEYS.txt)用于按报告末节核对 COS 对象。取回需要有效授权。完整 RAW、证据压缩包、预签名链接及运行缓存均留在仓库外。
