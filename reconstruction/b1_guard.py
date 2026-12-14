"""Phase-aware progress classification for a supervisor. No process launches or signals."""
from dataclasses import dataclass
from pathlib import Path
import os
import shutil

from .b1_audit import PLAN

GiB = 1 << 30
MiB = 1 << 20
WORKSPACE_FLOOR = 2 * GiB
ARCHIVE_MARGIN = 320 * MiB


@dataclass
class Progress:
    elapsed: float = 0
    sim: float = 0
    rows: int = 0
    cpu: float = 0
    slow_seconds: float = 0
    idle_seconds: float = 0

    def update(self, elapsed, sim, rows, cpu, returncode=None):
        if returncode is not None:
            return "EXIT_ERROR" if returncode else "VERIFY_FINAL_RAW"
        period = elapsed - self.elapsed
        if period <= 0 or sim < self.sim or rows < self.rows or cpu < self.cpu:
            return "INVALID_OBSERVATION"
        dt = sim - self.sim
        dn = rows - self.rows
        cpu_delta = cpu - self.cpu
        self.elapsed, self.sim, self.rows, self.cpu = elapsed, sim, rows, cpu
        if not dn:
            self.idle_seconds = 0 if cpu_delta > 0 else self.idle_seconds + period
            return "REVIEW_IDLE" if self.idle_seconds >= 120 else "AWAIT_FLUSH"
        self.idle_seconds = 0
        if dt <= 0:
            return "INVALID_OBSERVATION"
        # Review only. Individual short steps and one slow batch cannot stop a run.
        quiet = sim < .2
        minimum_rate = 1e-5 if quiet else 1e-6
        if dt / dn < 1e-7 and dt / period < minimum_rate:
            self.slow_seconds += period
        else:
            self.slow_seconds = 0
        if self.slow_seconds >= (90 if quiet else 300):
            return "REVIEW_DENSE"
        return "PROGRESS"


def fits(workspace, scratch, memory_headroom, raw_cap, pack, same_disk, tmpfs):
    required = WORKSPACE_FLOOR + ARCHIVE_MARGIN + pack
    if workspace < required + (raw_cap if same_disk else 0):
        return "ARCHIVE_SPACE"
    if not same_disk and scratch < raw_cap:
        return "SCRATCH_SPACE"
    if tmpfs and memory_headroom < raw_cap + 2 * GiB + ARCHIVE_MARGIN:
        return "MEMORY"
    return "FITS_ESTIMATE"


def memory_usage():
    from pathlib import Path
    root=Path('/sys/fs/cgroup')
    try:
        return int((root/'memory.current').read_text()),(root/'memory.max').read_text().strip()
    except (OSError,ValueError):
        available=int(next(x.split()[1] for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith('MemAvailable:')))*1024
        return 0,str(available)


def capacity(output):
    scratch = Path("/tmp")
    workspace = shutil.disk_usage(output).free
    scratch_bytes = shutil.disk_usage(scratch).free
    same = os.stat(output).st_dev == os.stat(scratch).st_dev
    mounts = Path("/proc/self/mountinfo").read_text().splitlines()
    def filesystem(p):
        valid = [s for s in mounts if p.resolve().is_relative_to(s.split()[4])]
        return max(valid, key=lambda s:len(s.split()[4])).split(" - ")[1].split()[0]
    tmpfs = filesystem(scratch) == "tmpfs"
    cg = Path("/sys/fs/cgroup")
    current, limit = memory_usage()
    available = int(next(l.split()[1] for l in Path("/proc/meminfo").read_text().splitlines()
                         if l.startswith("MemAvailable:"))) * 1024
    headroom = available if limit == "max" else min(available, int(limit)-int(current))
    cumulative = 0
    projections = {}
    for case in PLAN["queue"]:
        cumulative += case["conditional_estimate_pack_bytes"]
        projections[case["case"]] = fits(workspace, scratch_bytes, headroom,
            case["proposed_raw_cap_MB"]*1_000_000, cumulative, same, tmpfs)
    return dict(workspace_free=workspace, scratch_free=scratch_bytes, scratch_fs=filesystem(scratch),
                workspace_fs=filesystem(output), shared_filesystem=same, memory_headroom=headroom,
                memory_limit=limit, free_floor=WORKSPACE_FLOOR, archive_margin=ARCHIVE_MARGIN,
                estimated_pack_bytes=cumulative, serial_retention=projections,
                shortfall_bytes=max(0, cumulative+WORKSPACE_FLOOR+ARCHIVE_MARGIN-workspace))
