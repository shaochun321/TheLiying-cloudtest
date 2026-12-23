"""Hash the offline candidate before COS admission. No solver entry point."""
from series import *
from collections import Counter
def paths():
 return sorted(set([*D.glob('*.py'),*D.glob('*.cir'),*D.glob('*.md'),D/'X_SIGMA_ALL_KEYS.txt',*K.glob('*.txt'),*sorted((D/'replay').glob('*')),D/'LOCAL.json',*(O/'D45_REVIEW').glob('*'),O/'VESTIBULAR_D_R1/FREEZE_R1.json',O/'VESTIBULAR_D_R1/FINISHED.json',*(O/'VESTIBULAR_D').glob('*/STARTS.jsonl'),*(O/'VESTIBULAR_D').glob('*/native/VERIFIED.json'),*(O/'VESTIBULAR_D').glob('*/native/WINDOWS.json'),*(O/'VESTIBULAR_D').glob('*/native/archive/COS.jsonl'),*(O/'VESTIBULAR_D').glob('*/native/archive/BLOCKS.jsonl'),*(O/'VESTIBULAR_D').glob('*/native/archive/RAW_IDENTITY.json'),*(O/'VESTIBULAR_D_ANALYSIS').glob('*.json'),O/'VESTIBULAR_D_ANALYSIS/history.csv',O/'VESTIBULAR_D_ANALYSIS/VESTIBULAR_D_ANALYSIS.zip',O/'VESTIBULAR_AB/SPEC.md',C/'SHA256SUMS.txt',*[C/l.split('  ')[1] for l in (C/'SHA256SUMS.txt').read_text().splitlines()],model,binary,osdi,*[W/k for k in read(O/'VESTIBULAR_D_R1/FREEZE_R1.json')]]))
def manifest():
 return {str(p.relative_to(W)):sha(p) for p in paths()}
def verify_candidate():
 assert read(D/'OFFLINE_FREEZE.json')==manifest()
if __name__=='__main__':
 check_base(False);ledger(0)
 assert not freeze.exists() and not (D/'OFFLINE_FREEZE.json').exists()
 save(D/'OFFLINE_FREEZE.json',manifest())
 verify_candidate()
 print(len(paths()),sha(D/'OFFLINE_FREEZE.json'),old.resources(D))
