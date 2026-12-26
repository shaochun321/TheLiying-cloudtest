# Z270 · 1,013 列独立工程候选

只从仓库根执行，须保留同机的阶段 C、A200、历史账本与固定后端。单独克隆没有原生输入依赖。生产目录为仓库同级 output/Z_THETA_BATCH1，旧版 bridge853 的文件和运行目录保持原样。

- 物理与科学口径见 [Z_PROTOCOL.md](Z_PROTOCOL.md)。四组候选由 motion.py 写入不存在的 inputs 目录。重新生成需另选输出路径并传给 generate(dest)，已有冻结不覆盖。
- 离线核验用 `OPENBLAS_NUM_THREADS=1 python3 -B tools/bridge1013/production.py check`。读取 ENGINEERING.json，不添加执行记录。离线小样由同目录 selfcheck.py 运行，使用临时目录与本地对象替身，打印测量值，不覆盖 evidence。资源数字随时点变化。
- 每个键独占一行的清单由 channel.batch_keys() 生成，UTF-8 末行带换行。需要同时 GET、PUT。签名放仓库及生产根之外，禁止写入版本库。evidence 仅含静态候选与离线摘要。
- 仅在后续授权后使用 production.py admit SIGNED_PATH 生成 COS_READY.json 和 FREEZE.json，再以 start f FREEZE_SHA256 SIGNED_PATH 单场启动。控制场需重新核验前场、资源及授权，独立使用 start f_ctrl。没有自动队列。无镜像执行入口。签名退避、暂停与同进程补签规程见协议。
- 数据恢复依赖每场的 INDEX 和全部签收对象。按 manifest 成员散列复核元数据，依 receipts.jsonl 顺序取回块，读取前四字节小端长度后解析 JSON 索引，用 bridge.decode 解码。仅本地归档副本的部分文本为 .zst，先解压。严禁把已打孔的运行时文件当作原始数据。
