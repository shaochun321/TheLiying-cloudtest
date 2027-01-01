"""Warm F2, spatial addresses B(1), A(2), C(3). All profiles start independently."""
TRANSIT, COMMON, LOCAL = '01_transit','02_common','03_local'
CASES = (LOCAL,)
TARGETS = {TRANSIT:('12f','23f'), COMMON:(), LOCAL:('12r',)}
ARMS = ('12f','12r','23f','23r')
SITES = '123'
ON = {TRANSIT:(10.6,13.6,16.6),COMMON:(13.6,13.6,13.6),LOCAL:(13.6,10.6,None)}
END = 40.7
WARM_REST = (9., 10.)
TAIL = (40.6, END)
FIRST = 333
EXPERIMENT = 'F2_THERMAL_03_local_R1'
PREFIX = 'gpt/thermal-g3/v6/2026-12-14/thermal-f/f2-warm-bac-v1-r1/'
SLOTS, PARTS = 2048, 48
LIMIT, INDEX_BUDGET = 8_000_000, 32768
def keys():
    common = [PREFIX+'00_storage_probe/'+n for n in ('block-000000.bin','meta-000000.bin','INDEX.json')]
    files = [f'block-{i:06}.bin' for i in range(SLOTS)]
    files += ['transport.bin','admission.json']+[f'meta-{i:06}.bin' for i in range(PARTS)]+['INDEX.json']
    return common+[PREFIX+case+'/'+n for case in CASES for n in files]
