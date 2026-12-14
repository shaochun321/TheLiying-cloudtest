"""Close the serial batch once its driver exits. No solver entry point."""
import os, select, json, zipfile, hashlib
from pathlib import Path
from . import fork_native
from .fork_native import D, OLD, native, digest
from .verify import require

def source_files():
    return [Path(p) for p in (__file__,fork_native.__file__,native.__file__)]

def finish():
    pid=json.loads((D/'PROCESS.json').read_text())['pid']
    try:
        fd=os.pidfd_open(pid)
    except ProcessLookupError:
        pass
    else:
        if b'reconstruction.fork_native' in Path(f'/proc/{pid}/cmdline').read_bytes():
            select.select([fd],[],[])
        os.close(fd)
    starts=(D/'STARTS.jsonl').read_text().splitlines()
    results=json.loads((D/'FINAL_RESULT.json').read_text())
    require(len(starts)==len(results)==4,'incomplete')
    summary=['# 左右 X 三音叉与 Mixed 延长验证',f'累计启动 {286+len(starts)} 次。活动以本侧半轨电压为界，aqb 取低有效。区间末项 true 表示截至终点仍有效。','各侧按 0、0.2、0.8、1.4、2.4 s 分窗，尾窗为最后 100 ms。']
    manifest=[]
    for row in results:
        n=row['run']
        d=D/f'run-{n}'
        path=d/'accepted.raw.zst'
        with path.open('rb') as f:
            manifest.append(dict(run=n,packed_sha256=native.sha(f),**{k:v for k,v in row.items() if k!='run'}))
        a=json.loads((d/'ACTIVITY.json').read_text())
        summary.extend(['',f"## RUN{n} · {row['rows']} 点，{row['columns']} 列，终点 {row['end']:.6g} s"])
        if n==299:
            cmp=json.loads((d/'PREFIX.json').read_text())
            summary.append(f"前 1.35 s 按原始字节相同的列数 {sum(cmp['byte_equal'].values())}/{len(cmp['byte_equal'])}，含时间。逐列双向插值误差见 PREFIX.json。")
            for label in ('recovery','tail'):
                stats=a[label]
                summary.append(str((label,{k:v for k,v in stats['events'].items() if v}, {k:v for k,v in stats['span'].items() if k.endswith(('_at)','_zero)','_hist)','_aq)','_aqb)','_vm)'))})))
            continue
        for side in 'rl':
            bus=side+'_fork_x_gyro'
            pre='xg_'+bus+'.reverse_front_p_'
            summary.extend(['',f'### {side} 侧','|窗口|实际组端口相对零点范围 mV|动态差范围 mV|招募数|收集发放|p 次数|aqb 进入低态次数|','|---|---|---|---|---|---|---|'])
            for label,stats in a[side]['windows'].items():
                c=stats['counts']
                units=sum(c[pre+f'e{i}_q']>0 for i in range(1,11))
                def limits(k):
                    return ' 至 '.join(f'{v*1000:.5g}' for v in stats['span'][k][:2])
                summary.append(f"|{label}|{limits('relative_V')}|{limits('dynamic_V')}|{units}|{c[pre+'col_q']}|{c[bus+'_p']}|{c[bus+'_aqb']}|")
    summary.extend(['','Common 完整恢复 PENDING。最终下游负载、完整物理账、跨组织关系均待测。'])
    (D/'REPORT.md').write_text('\n'.join(summary)+'\n')
    native.save(D/'TRAJECTORIES.json',manifest)
    files=[p for p in D.rglob('*') if p.is_file() and p.suffix not in ('.zst','.zip') and p.name!='closure.log']
    with zipfile.ZipFile(D/'RUN296_299_EVIDENCE.zip','x',zipfile.ZIP_DEFLATED) as z:
        hashes={}
        for p in files+source_files():
            name=str(p.relative_to(D)) if p.is_relative_to(D) else 'source/'+p.name
            data=p.read_bytes()
            hashes[name]=digest(data)
            z.writestr(name,data)
        z.writestr('MANIFEST.json',json.dumps(hashes))
    with zipfile.ZipFile(D/'RUN296_299_EVIDENCE.zip') as z:
        require(z.testzip() is None and all(digest(z.read(k))==v for k,v in hashes.items()),'zip')
    print('Verified',len(hashes))

if __name__=='__main__':
    finish()
