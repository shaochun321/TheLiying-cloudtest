"""Measure corrected windows from archived RAW without touching original scores."""
import json, tempfile, shutil
from pathlib import Path
import numpy as np
import zstandard as zstd
from .native_archive import load_raw
from .b1_score import rising, window_events
from .b1_full import CASES
from .triad_native import sha
from .verify import require, digest
from .full_integration import registry

def review(root, baseline, out):
    report = {}
    for number,case,prior in [(292,'common',285),(293,'reversal',288),(294,'mixed',289),(295,'roll',None)]:
        d=root/f'run-{number}'
        identity=json.loads((d/'RAW_IDENTITY.json').read_text())
        with tempfile.TemporaryDirectory() as work:
            path=Path(work)/'original.raw'
            with (d/'accepted.raw.zst').open('rb') as src,path.open('wb') as dst:
                zstd.ZstdDecompressor().copy_stream(src,dst)
            with path.open('rb') as f:
                require(sha(f)==identity['raw_sha256'],'RAW identity')
            v=load_raw(path)
            t=v['time']
            def voltage(s):
                return v['v('+s+')']
            entry=dict(raw=identity['raw_sha256'],windows={})
            report[number]=entry
            if prior:
                score=(baseline/f'run-{prior}'/'SCORE.json').read_bytes()
                require(digest(score)==registry()['full-'+case]['evidence']['SCORE.json'],'N=1 score')
                original=json.loads(score)['original']['windows']
                windows=CASES[case][1]
            else:
                windows={'drive':(.2,.6),'recovery':(.6,1.6)}
            for name,bounds in windows.items():
                sample=(t>=bounds[0]) & (t<bounds[1])
                row=dict(bounds=bounds)
                entry['windows'][name]=row
                for pol in 'pn':
                    prefix='xg_grp.reverse_front_'+pol
                    def events(node):
                        return window_events(rising(v,node,'grp_rail'),bounds)
                    units=[len(events(prefix+f'_e{i}_q')) for i in range(1,11)]
                    col=events(prefix+'_col_q')
                    detail=dict(units=units,collector_s=col.tolist(),count=len(col),
                                p_s=events('grp_p' if pol=='p' else prefix+'_op_p').tolist())
                    if prior:
                        ref=original[name]['populations']['xplus_'+pol]['unit_counts']
                        detail.update(n1=ref,equal=units==ref)
                    row[pol]=detail
                row['max_abs_input']=max(float(abs(voltage(f'r_stone_y_{i}_input')[sample]).max()) for i in range(3))
                print(number,name,[(row[p]['count'],row[p].get('equal')) for p in 'pn'],row['max_abs_input'])
            delta=voltage('grp_hist')-voltage('grp_zero')
            entry['end_delta_mV']=float(delta[-1]*1000)
            if not prior:
                hist=np.array([voltage(f'r_stone_y_{i}_hist')-voltage('grp_zero') for i in range(3)])
                u=np.array([voltage(f'r_stone_y_{i}_sensed')-voltage(f'r_stone_y_{i}_base') for i in range(3)])
                drive=np.array([voltage(f'r_stone_y_{i}_hist_drive')-voltage('grp_zero') for i in range(3)])
                def stats(x):
                    return dict(peak_abs_uV=float(abs(x).max()*1e6),pp_uV=float(np.ptp(x)*1e6))
                linear=.85*u.mean(0)
                entry.update(hist=[stats(a) for a in hist],group=stats(delta),
                             linear_mean=stats(linear),nonlinear_term=stats(drive.mean(0)-linear),
                             loaded_minus_drive=stats(delta-drive.mean(0)),
                             ports=[stats(voltage(f'r_stone_y_{i}_port')-voltage('grp_zero')) for i in range(3)])
                print(entry['group'],entry['nonlinear_term'],entry['linear_mean'])
    out.write_text(json.dumps(report,indent=2))
