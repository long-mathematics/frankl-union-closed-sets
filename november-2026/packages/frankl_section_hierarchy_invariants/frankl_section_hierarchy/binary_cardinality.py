"""Exact balanced binary addition with shared, unconditional counter definitions."""
import itertools

def neg(x):return not x if isinstance(x,bool) else -x

class BinaryCardinality:
    def __init__(self,pool,cnf):self.pool=pool;self.cnf=cnf;self.cache={}
    def clause(self,*lits):
        out=[]
        for v in lits:
            if isinstance(v,bool):
                if v:return
            elif v not in out:
                if -v in out:return
                out.append(v)
        self.cnf.append(out)
    def xor(self,a,b):
        if isinstance(a,bool):return neg(b) if a else b
        if isinstance(b,bool):return neg(a) if b else a
        if a==b:return False
        if a==-b:return True
        z=self.pool.id()
        for x,y in itertools.product([False,True],repeat=2):
            self.clause(neg(a) if x else a,neg(b) if y else b,z if x!=y else -z)
        return z
    def and_or(self,a,b,is_or=False):
        if isinstance(a,bool):return (True if a else b) if is_or else (b if a else False)
        if isinstance(b,bool):return (True if b else a) if is_or else (a if b else False)
        if a==b:return a
        if a==-b:return is_or
        z=self.pool.id()
        if is_or:
            self.clause(-z,a,b);self.clause(z,-a);self.clause(z,-b)
        else:
            self.clause(z,-a,-b);self.clause(-z,a);self.clause(-z,b)
        return z
    def full_adder(self,inputs):
        fixed=sum(v is True for v in inputs)
        vs=[v for v in inputs if not isinstance(v,bool)]
        if not vs:return bool(fixed&1),bool(fixed&2)
        if len(vs)==1:
            a=vs[0]
            return [(a,False),(neg(a),a),(a,True)][fixed]
        if len(vs)==2:
            a,b=vs;s=self.xor(a,b)
            return (neg(s) if fixed else s,self.and_or(a,b,bool(fixed)))
        a,b,c=vs;s=self.pool.id();carry=self.pool.id()
        for values in itertools.product([False,True],repeat=3):
            self.clause(*[neg(v) if x else v for v,x in zip(vs,values)],s if sum(values)%2 else -s)
        for x,y in [(a,b),(a,c),(b,c)]:
            self.clause(neg(x),neg(y),carry);self.clause(x,y,-carry)
        return s,carry
    def sum_bits(self,lits):
        key=tuple(sorted(lits))
        if key in self.cache:return self.cache[key]
        level=[[x] for x in key] or [[False]]
        while len(level)>1:
            nxt=[]
            for i in range(0,len(level),2):
                if i+1==len(level):nxt.append(level[i]);continue
                a,b=level[i:i+2];out=[];carry=False
                for j in range(max(len(a),len(b))):
                    bit,carry=self.full_adder([a[j] if j<len(a) else False,b[j] if j<len(b) else False,carry])
                    out.append(bit)
                if carry is not False:out.append(carry)
                while len(out)>1 and out[-1] is False:out.pop()
                nxt.append(out)
            level=nxt
        self.cache[key]=level[0]
        return level[0]
    def add(self,lits,bound,kind='atmost',gate=None):
        if gate is False:return
        if gate is True:gate=None
        variables=[]
        for v in lits:
            if isinstance(v,bool):bound-=int(v)
            else:variables.append(v)
        if kind in ['equals','equal','eq']:
            self.add(variables,bound,'atmost',gate);self.add(variables,bound,'atleast',gate);return
        assert kind in ['atmost','atleast']
        prefix=[] if gate is None else [neg(gate)]
        if kind=='atmost':
            if bound>=len(variables):return
            if bound<0:self.clause(*prefix);return
        else:
            if bound<=0:return
            if bound>len(variables):self.clause(*prefix);return
        bits=self.sum_bits(variables)
        for j,bit in enumerate(bits):
            want=bool(bound&(1<<j))
            if want!=(kind=='atleast'):continue
            mismatch=[neg(bits[k]) if bound&(1<<k) else bits[k] for k in range(j+1,len(bits))]
            self.clause(*prefix,*mismatch,bit if kind=='atleast' else neg(bit))
