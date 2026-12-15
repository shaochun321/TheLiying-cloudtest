# 方向链与温感链：独立交付

以 `2f3f74c` 为原基线。此分支不改变电路、刺激、科学判据或原冻结，不提供整机联跑入口。下列装配及自检不启动真实 ngspice。

## 方向链

Linux x86-64，Python 3.12，按 `requirements-integration.txt` 安装依赖。

```sh
python -B tools/stage_direction.py --out /tmp/liying-direction
python -B tools/stage_direction.py --out /tmp/liying-direction-triads \
  --mechanics-zip /path/to/TRIAD_FORK_TRAJECTORIES.zip
```

第一条导出 14 个基线工况（含六个带固定后端的双站工况）。第二条还装配三感受器石耳和音叉台架；原始 ZIP 保持在资料库，仓库仅保存 [37 项机械输入散列](TRIAD_MECHANICS_SHA256.json)。装配后的三感受器台架不是一套整机原生运行合同。六个双站工况的原生工作目录、批次后端和环境变量接口见 [双站方向链文档](B1_FULL_RECB.md)。历史回放另需原证据和分片，不属于装配输入。RUN300 不在本交付范围内。

## 温感链

```sh
python -B tools/stage_thermal_q1.py --out /tmp/liying-thermal
python -B tools/stage_thermal_q1.py --seal --out /tmp/liying-thermal-host-check
```

每次选择仓库之外的新目录。第一条核对原冻结和固定后端，仅在独立副本内恢复两个 CRLF 文件并复核其原始散列、登记可迁移的后端路径，并复核 33 个静态工况及 24 次继承开发账本。第二条还运行原合成自检与官方封存程序，并核对新封存的网表、科学合同及后端散列没有变化。它不覆盖原冻结，也不会写启动许可。

**旧轮次不能以空活动账本重开。** 正式接续前必须恢复原轮次权威活动账本、裁决和停止状态，复核累计预算，并取得绑定到这次主机冻结的许可。历史失败或停止裁决仍有效。即使准备成功，也不表示此处批准运行或已取得新的原生结果。
