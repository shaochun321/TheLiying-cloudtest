"""Offline plumbing only. All native bytes are supplied by the existing quiet evidence."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import os
import shutil
import sys
import subprocess

from tools import b1_series as batch
from tools.b1_capture import Capture,sha,read,validate
from tools.archive193 import restore

REF=Path(os.environ.get('B1_QUIET_REFERENCE','/workspace/output/b1_recovery_20261212/run-247'))


class Decisions(unittest.TestCase):
    def test_science_unchanged(self):
        review='REVIEW_GEAR_BEFORE_FUNCTION_ONLY_CONTINUATION'
        score=dict(disposition=review,original_charge='FAIL',
                   gear={s:dict(min_of_two_abs_sum_C=1e-14,first_step_bdf1_error_C=1e-15) for s in 'fr'})
        self.assertEqual(batch.charge_review(score)['decision'],'ELIGIBLE_FUNCTION_ONLY')
        self.assertEqual(score['original_charge'],'FAIL')
        score['gear']['r']['min_of_two_abs_sum_C']=6e-12
        self.assertEqual(batch.charge_review(score)['decision'],review)
        for halt in ['STOP','REVIEW_COMMON_CHARGE','REVIEW_COMMON_KCL']:
            self.assertEqual(batch.charge_review(dict(disposition=halt))['decision'],halt)


@unittest.skipUnless((REF/'accepted.raw').is_file(), 'Supply existing B1_QUIET_REFERENCE')
class CaptureTests(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as top:
            tmp=Path(top)
            source=tmp/'writer'
            original=(REF/'accepted.raw').read_bytes()
            source.write_bytes(original[:len(original)//2])
            c=Capture(source,tmp/'archive',0)
            c.chunk=8
            c.sync()
            self.assertGreater(c.done,0)
            source.write_bytes(original)
            identity=c.finish()
            self.assertEqual(identity['sha256'],sha(REF/'accepted.raw'))
            restore(c.folder,tmp/'restored.raw')
            self.assertEqual((tmp/'restored.raw').read_bytes(),original)
            with c.pack.open('r+b') as f:
                f.write(b'bad!')
            with self.assertRaises((ValueError,batch.zstandard.ZstdError)):
                validate(c.folder)

    def test_prefix(self):
        with tempfile.TemporaryDirectory() as top:
            tmp=Path(top)
            raw=tmp/'interrupted'
            raw.write_bytes((REF/'accepted.raw').read_bytes()[:-7])
            c=Capture(raw,tmp/'archive',0)
            ident=c.finish()
            self.assertFalse(ident['header_count_consistent'])
            restore(c.folder,tmp/'restored.raw')
            self.assertEqual(sha(tmp/'restored.raw'),sha(raw))

    def test_supervisor_no_solver(self):
        real_popen=subprocess.Popen
        with tempfile.TemporaryDirectory() as top:
            tmp=Path(top)
            scratch=tmp/'scratch'
            scratch.mkdir()
            shutil.copyfile(REF/'BENCH.cir',scratch/'BENCH.cir')
            case=tmp/'run-0'
            case.mkdir()
            batch.save(tmp/'PREFLIGHT.json',dict(prior_native=0))
            def fixture(args,**kw):
                return real_popen([sys.executable,'-B','-c',
                     'import sys,shutil;from pathlib import Path;p=Path(sys.argv[1]);'
                     'shutil.copyfile(p/"accepted.raw","accepted.raw");'
                     'shutil.copyfile(p/"READY_OP.raw","READY_OP.raw");'
                     'sys.stdout.buffer.write((p/"ngspice.log").read_bytes())',str(REF)],**kw)
            with patch.object(batch,'ROOT',tmp),patch.object(subprocess,'Popen',fixture),patch.object(batch,'WORKSPACE_FLOOR',0):
                execution,ident=batch.supervise(case,scratch,0,dict(case='fixture',stop_s=.01))
            self.assertEqual(execution['counts'],dict(OP=1,TRAN=1,DC=0))
            self.assertFalse(execution['errors'])
            self.assertEqual(ident['sha256'],sha(REF/'accepted.raw'))
            self.assertTrue(execution['klu'])
