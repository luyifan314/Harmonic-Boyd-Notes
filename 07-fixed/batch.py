"""All odd primes below 1000. Stop at 640 levels and mark any incomplete traversal."""
from pathlib import Path
import subprocess
import os
import re
from math import isqrt
from concurrent.futures import ThreadPoolExecutor


def tree(p):
    for depth in [24,96,352,640]:
        logs = subprocess.check_output(['./fast', str(p),str(depth)],text=True,
                                       env={**os.environ,'OMP_NUM_THREADS':'1'})
        rows = logs.splitlines()
        summary = rows[-1].split()
        if summary[7]=='True':
            break
    Path(f'trees/p{p}.log').write_text(logs)
    return p,depth,int(summary[3]),int(summary[5]),int(summary[9]),int(summary[11])


if __name__=='__main__':
    Path('trees').mkdir(exist_ok=True)
    primes = [p for p in range(3,1000,2) if all(p%i for i in range(3,isqrt(p)+1,2))]
    with ThreadPoolExecutor(6) as ex:
        print('p precision levels remaining count maximum',flush=True)
        for result in ex.map(tree,primes):
            print(*result,flush=True)
