"""Check the omission-witness and ideal constructions on separating families."""
V=15
points=(1,2,4,8)
def visit(rows,cols,H,suffix,wits):
    remaining=set(points)-suffix
    if suffix:
        assert len({V,*wits})==1+len(suffix)
        assert all((M|sum(suffix))==V for M in wits)
    count=1
    if len(suffix)==3:return count
    minimal=[x for x in remaining if not any(cols[y]<cols[x]for y in remaining)]
    for i in minimal:
        M=H[i]
        assert all((M&k)!=0 or i==k for k in remaining)
        count+=visit(rows,cols,H,suffix|{i},wits+[M])
    return count
def main():
    total=sep=seq=ideals=0
    for mask in range(1,1<<16):
        F={a for a in range(16) if mask>>a&1}
        if not all((a|b)in F for a in F for b in F):continue
        total+=1
        C={x:{a for a in F if x&a} for x in points}
        if V not in F or len(set(map(frozenset,C.values())))!=4:continue
        sep+=1
        H={i:max(F-C[i],key=int.bit_count)for i in C if F-C[i]}
        if len(H)==4:
            seq+=visit(F,C,H,set(),[])-1
        # Every proper ideal has a distinct union-preserving indicator.
        indicators=set()
        for D in F-{V}:
            def bit(A):return bool(A&~D)
            assert all(bit(A|B)==(bit(A)or bit(B)) for A in F for B in F)
            indicators.add(frozenset(A for A in F if bit(A)))
        assert len(indicators)==len(F)-1 and all(frozenset(C[i]) in indicators for i in H)
        ideals+=len(indicators)
    print('Nonempty closed families',total,'separating on all four points',sep)
    print('Nonempty ordered suffixes with all omission witnesses available',seq)
    print('Distinct proper principal ideals tested',ideals)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    main()
