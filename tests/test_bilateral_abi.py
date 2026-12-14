"""Compile the existing C reader and test interpolation only. Never call the integrator."""
import ctypes
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

import numpy as np

from reconstruction.bilateral import HOST, HERE, addresses, project


class ForkReaderTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("cc"),"C compiler unavailable")
    def test_c_motion_reader(self):
        wrapper = """
#include "mems_tuning_fork_3d.c"
_Static_assert(SPATIAL_COLUMNS==10 && FX==1 && FY==2 && FZ==3 &&
               AX==4 && AY==5 && AZ==6 && WX==7 && WY==8 && WZ==9,"fork column order");
void read_mid(const double *data, size_t count, double stamp, double *out){
    size_t i=0;
    spatial_input(data,count,&i,stamp,out);
}
"""
        with tempfile.TemporaryDirectory() as tmp:
            lib=Path(tmp)/"reader.so"
            subprocess.run(["cc","-std=c11","-Wall","-Wextra","-Werror","-fPIC","-shared",
                            "-I",str(HOST/"vestibular_rebuild"),"-x","c","-","-lm","-o",str(lib)],
                           input=wrapper.encode(),check=True)
            reader=ctypes.CDLL(str(lib)).read_mid
            arr=np.ctypeslib.ndpointer(dtype=np.float64,flags="C_CONTIGUOUS")
            reader.argtypes=[arr,ctypes.c_size_t,ctypes.c_double,arr]
            reader.restype=None
            with np.load(HERE/"inputs/mixed/WORLD_3D_STATES.npz") as w:
                for key, data in project(w,addresses()).items():
                    if "fork" not in key:
                        continue
                    out=np.zeros(10)
                    for i in [0,len(data)//3,len(data)-2]:
                        mid=(data[i]+data[i+1])/2
                        reader(data,len(data),mid[0],out)
                        np.testing.assert_allclose(out[1:],mid[1:],rtol=1e-12,atol=1e-13)
