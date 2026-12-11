"""Optional MOSEK discovery on a copy of the package."""
from verify15 import build,cases,output,parameters,frontier
from discover import solve

def run(job):
    return solve(parameters(*job),build(*job),output(*job))

if __name__=='__main__':
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    import eight
    from bundle import SHAPES,envelope
    frontier()
    eight.vectors()
    for s in SHAPES:
        if s[0]<=12:
            envelope(*s)
    with ProcessPoolExecutor(8,mp_context=mp.get_context('fork')) as pool:
        results=list(pool.map(run,cases()))
    assert all(results)
