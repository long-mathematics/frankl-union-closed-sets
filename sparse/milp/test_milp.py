"""Run with python test_milp.py. No solver or nonstandard package needed."""
from dataclasses import replace
from itertools import combinations, permutations, product
import json
from pathlib import Path
import tempfile
import unittest
from frankl_milp import (Instance, bits, binaries, check_direction, constraints, nonempty_height,
                         x, z, solution_masks, verify, write_lp)

HERE=Path(__file__).parent

def witness(I,F):
    """Construct canonical closure auxiliaries and lex flags from a fixed family."""
    U=(1<<I.n)-1
    vals={x(a):int(a in F) for a in range(U+1)}
    for a in range(1,U+1):
        cover=0
        for b in F:
            if b&a==b:
                cover|=b
        free=a^cover
        for b in bits(a):
            vals[z(a,b)]=int(bool(cover&b))
            vals[f'p_{a}_{b}']=int(b==(free&-free))
    C=len(I.P)
    for i in range(I.l,I.n-1):
        greater=False
        for j in range(C):
            atoms=F if j==0 else [a for a in F if a&(C-1)==j-1]
            greater |= sum(bool(a&(1<<i)) for a in atoms)>sum(bool(a&(2<<i)) for a in atoms)
            vals[f'g_{i}_{j}']=int(greater)
    return vals

def satisfies(terms,op,rhs,vals):
    s=sum(coef*vals[v] for coef,v in terms)
    return {'=':s==rhs,'<=':s<=rhs,'>=':s>=rhs}[op]

class Test(unittest.TestCase):
    def test_minimal_edge_variables(self):
        I=Instance(3,7,[3],minimal=True)
        rows={name:(t,op,rhs) for name,t,op,rhs in constraints(I)}
        # Check both endpoints and the lower product inequality independently.
        for b in bits(7):
            for a in range(8):
                if a&b:
                    continue
                names=[f'both_{b}_{a}',f'full_inc_{b}_{a}_{a}',f'full_inc_{b}_{a}_{a+b}']
                for low,high in product(range(2),repeat=2):
                    for u in (0,0.5,1):
                        vals={x(a):low,x(a+b):high,f'u_{b}_{a}':u}
                        self.assertEqual(all(satisfies(*rows[k],vals) for k in names),u==low*high)
        for J in (I,replace(I,minimal=False)):
            with tempfile.TemporaryDirectory() as tmp:
                report=write_lp(J,Path(tmp)/'test.lp')
            names={v for _,terms,_,_ in constraints(J) for _,v in terms}
            bnames=set(binaries(J))
            self.assertEqual(report['continuous'],len(names-bnames))
            self.assertEqual(sum(v.startswith('u_') for v in names),12 if J.minimal else 0)
            self.assertFalse(any(v.startswith(('u_','v_')) for v in bnames))
            labels=[k for k,_,_,_ in constraints(J) if k.startswith(('three_edges_','edge_ratio_'))]
            self.assertEqual(len(labels),6 if J.minimal else 0)

    def test_direction_counts(self):
        # Test the edge subsystem in isolation, including all possible nested
        # pairs of families E subset F. No closure or minimality is assumed.
        I=Instance(3,7,[3],minimal=True)
        rows={k:(t,op,rhs) for k,t,op,rhs in constraints(I)}
        for states in product(range(3),repeat=8):
            F={i for i,s in enumerate(states) if s>=1}
            E={i for i,s in enumerate(states) if s==2}
            for b in bits(7):
                # Deleting b loses exactly one member per edge.
                r=len(F)-len({a&~b for a in F})
                e=len(E)-len({a&~b for a in E})
                vals={}
                for a in range(8):
                    if not a&b:
                        vals[f'u_{b}_{a}']=int(a in F and a+b in F)
                        vals[f'v_{b}_{a}']=int(a in E and a+b in E)
                self.assertEqual(satisfies(*rows[f'three_edges_{b}'],vals),r>=3)
                self.assertEqual(satisfies(*rows[f'edge_ratio_{b}'],vals),2*e>=r-1)
                if r>=3 and 2*e>=r-1:
                    check_direction(F,E,b)
                else:
                    with self.assertRaises(ValueError):
                        check_direction(F,E,b)

    def test_height_all_three_bit_families(self):
        # Isolate just the height subsystem. Enumerate saturated chains
        # independently of both the LP edges and the selected-row checker.
        def along(order,F):
            a=value=0
            for b in order:
                a|=b
                value+=int(a in F)
            return value
        for cap in range(4):
            I=Instance(3,5,[1],degree_cap=4,height=cap)
            rows=[(t,op,rhs) for name,t,op,rhs in constraints(I) if name.startswith('height_')]
            self.assertEqual(len(rows),14)
            self.assertFalse(any(v.startswith('d_') for v in binaries(I)))
            for f in range(256):
                F={a for a in range(8) if f>>a & 1}
                vals={x(a):int(a in F) for a in range(8)}
                for a in range(8):
                    vals[f'd_{a}']=max(along(o,F) for o in permutations(bits(a)))
                self.assertEqual(nonempty_height(F),vals['d_7'],f)
                actual=all(satisfies(t,op,rhs,vals) for t,op,rhs in rows)
                self.assertEqual(actual,vals['d_7']<=cap,(f,cap))
                # With binary selections fixed, the smallest feasible d_U is
                # found by propagating the LP inequalities in subset order.
                lower={'d_0':0}
                for t,op,rhs in rows[1:-1]:
                    (c,d),(p,prev),(q,mask)=t
                    self.assertEqual((c,p,q,op,rhs),(1,-1,-1,'>=',0))
                    lower[d]=max(lower.get(d,0),lower[prev]+vals[mask])
                self.assertEqual(lower['d_7'],vals['d_7'],f)

    def test_height_boundaries_and_default_files(self):
        I=Instance(**json.loads((HERE/'demo.json').read_text()))
        F=solution_masks(HERE/'demo.sol')
        self.assertNotIn('height',verify(I,F))
        self.assertEqual(verify(replace(I,height=2),F)['height'],2)
        self.assertEqual(verify(replace(I,height=4),F)['height'],2)
        for cap in (0,1):
            with self.assertRaisesRegex(ValueError,'height cap exceeded'):
                verify(replace(I,height=cap),F)
        for cap in (-1,5,True,1.5,'2'):
            with self.assertRaisesRegex(ValueError,'height must be'):
                replace(I,height=cap)
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/'profile.lp'
            for name in ('demo','demo_strict'):
                J=Instance(**json.loads((HERE/(name+'.json')).read_text()))
                old=write_lp(J,out)
                self.assertEqual(out.read_text(),(HERE/(name+'.lp')).read_text())
                new=write_lp(replace(J,height=2),out)
                self.assertEqual(new['continuous']-old['continuous'],16)
                self.assertEqual(new['rows']-old['rows'],34)
                self.assertEqual(new['binary'],old['binary'])

    def test_all_three_bit_families(self):
        # For failure, cover == a at a missing nonempty a forces every p to 0.
        # Hence a failed canonical witness also certifies no alternate z,p work.
        for depth in range(4):
            I=Instance(3,5,[1],degree_cap=4,cut_depth=depth)
            rows=[(t,op,rhs) for name,t,op,rhs in constraints(I)
                  if name.startswith(('closure_','miss_','init_','up_','cut_'))]
            for f in range(256):
                F={a for a in range(8) if f>>a & 1}
                exact=all(a|b in F for a,b in combinations(F,2))
                vals=witness(I,F)
                actual=all(satisfies(t,op,rhs,vals) for t,op,rhs in rows)
                self.assertEqual(actual,exact,(f,depth))

    def test_model_and_check(self):
        I=Instance(**json.loads((HERE/'demo.json').read_text()))
        F=solution_masks(HERE/'demo.sol')
        self.assertFalse(verify(I,F)['frankl_counterexample'])
        vals=witness(I,F)
        for label,t,op,rhs in constraints(I):
            self.assertTrue(satisfies(t,op,rhs,vals),label)
        with self.assertRaises(ValueError):
            verify(Instance(4,6,I.P),F)
        with self.assertRaises(ValueError):
            verify(I,[0,1,2,3,4,15])
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'run.sol'
            p.write_text('<?xml version="1.0"?><CPLEXSolution><variables>'+
                ''.join(f'<variable name="x_{a}" value="1"/>' for a in F)+
                '</variables></CPLEXSolution>')
            self.assertEqual(solution_masks(p),F)
            p.write_text('x_3 0.77')
            with self.assertRaises(ValueError):
                solution_masks(p)
            p.write_text(json.dumps({'masks':F}))
            self.assertEqual(solution_masks(p),F)
            out=Path(d)/'run.lp'
            report=write_lp(I,out)
            self.assertEqual(report['binary'],len(list(binaries(I))))
            self.assertTrue(out.read_text().endswith('End\n'))

    def test_prefix_counts(self):
        I=Instance(4,16,[4,3,3,1],degree_cap=8)
        self.assertEqual(I.totals,[4]*4)
        self.assertTrue(verify(I,list(range(16)))['valid'])
        with self.assertRaises(ValueError):
            Instance(4,6,[0,0,0,0])

if __name__=='__main__':
    unittest.main()
