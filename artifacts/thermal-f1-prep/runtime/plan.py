"""One definition for the two warm profiles, observation windows and COS namespace."""
CASES = ('01_expand', '02_focus')
TARGETS = dict(zip(CASES, (('12r','23f'), ('12f','23r'))))
ARMS = ('12f','12r','23f','23r')
SITES = '123'  # B, A, C
EARLY = {CASES[0]: '2', CASES[1]: '13'}
END = 40.7
WARM_REST = (9., 10.)
TAIL = (40.6, END)
FIRST = 328
PREFIX = 'gpt/thermal-g3/v6/2026-12-14/thermal-f/f1-warm-bac-v1/'
SLOTS, PARTS = 2048, 48
LIMIT, INDEX_BUDGET = 8_000_000, 32768
def keys():
    common = [PREFIX+'00_storage_probe/'+n for n in ('block-000000.bin','meta-000000.bin','INDEX.json')]
    files = [f'block-{i:06}.bin' for i in range(SLOTS)]
    files += ['transport.bin','admission.json']+[f'meta-{i:06}.bin' for i in range(PARTS)]+['INDEX.json']
    return common+[PREFIX+case+'/'+n for case in CASES for n in files]
