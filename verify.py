from pathlib import Path
import csv, hashlib, subprocess, sys
import numpy as np
root=Path(__file__).resolve().parent
src=root
def read(name):
    return np.loadtxt(src/name,delimiter=',',skiprows=1)
def check_plate():
    lines=subprocess.check_output([sys.executable,str(src/'front_wing.py')],text=True).splitlines()
    assert np.allclose(np.loadtxt(lines[-12:]),read('sweep.csv'),atol=1e-5)
    print('Ground sweep matched')

if __name__=='__main__':
    check_plate()
