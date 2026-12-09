#!/usr/bin/env python3
"""A compact orbit-averaged form of the exact seven-point certificate."""
import collections,json
from fractions import Fraction
from pathlib import Path
H=Path(__file__).resolve().parent;P=H/'universe_lp_probe/n7_s3';matrix=json.loads((P/'exact_integer_matrix.json').read_text());certificate=json.loads((P/'exact_farkas_certificate.json').read_text());sets=matrix['sets'];rows=matrix['rows']
def key(row):
 name=row['name']
 if name.startswith('degree_'):return ('degree_anchor' if int(name.split('_')[1])<3 else 'degree_complement',)
 if not name.startswith('union_'):return (name,)
 A,B=map(int,name.split('_')[1:]);sides=sorted([((A&7).bit_count(),(A&120).bit_count()),((B&7).bit_count(),(B&120).bit_count())]);return ('union',*sides[0],*sides[1],(A&B&7).bit_count(),(A&B&120).bit_count())
groups=collections.defaultdict(list);totals=collections.defaultdict(Fraction)
for i,row in enumerate(rows):groups[key(row)].append(i)
for i,v in certificate['multipliers']:totals[key(rows[i])]+=Fraction(v)
coef=[Fraction(0)]*len(sets);rhs=Fraction(0);orbits=[]
for k,total in sorted(totals.items(),key=lambda p:str(p[0])):
 if not total:continue
 value=total/len(groups[k]);orbits.append({'orbit':k,'inequalities':len(groups[k]),'weight_each':str(value)})
 for i in groups[k]:
  row=rows[i];rhs+=value*row['rhs']
  for j,a in row['coeff']:coef[j]+=value*a
classes=collections.defaultdict(set)
for A,c in zip(sets,coef):classes[((A&7).bit_count(),(A&120).bit_count())].add(c)
assert all(len(v)==1 for v in classes.values()) and min(coef)>=0 and rhs==-99
result={'orbit_weights':orbits,'combined_rhs':str(rhs),'coefficients_by_member_class':[{'in_anchor':a,'outside_anchor':b,'coefficient':str(next(iter(v)))} for (a,b),v in sorted(classes.items())],'all_coefficients_nonnegative':True}
(P/'symmetrized_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
lines=['EXACT SEVEN-POINT SECTION CONTRADICTION','Let C be a fixed selected triple on seven points. Variables x_A indicate','all allowed members (empty and subsets of size at least3). Assume28 members,','top and C selected, and every point frequency at most14.','All union rows are x_A+x_B-x_(A union B)<=1. Sum the rows below with','the stated weights. Union orbits list (|A intersect C|,|A-C|,','|B intersect C|,|B-C|,|A intersect B intersect C|,|(A intersect B)-C|).','All unordered pairs in each orbit are included.','','Orbit | row count | multiplier per row']
lines += [str(x['orbit'])+' | '+str(x['inequalities'])+' | '+x['weight_each'] for x in orbits]
lines += ['','The combined right side is -99. The coefficient of x_A depends only on','(|A intersect C|, |A-C|), as follows:']
lines += [str((r['in_anchor'],r['outside_anchor']))+' : '+r['coefficient'] for r in result['coefficients_by_member_class']]
lines += ['','All coefficients are nonnegative, and x_A>=0, a contradiction.','This uses no irreducible-count or deletion constraints. The original68-row','integer certificate and a separate standard-library exact replay are saved.']
(H/'SEVEN_POINT_LINEAR_CERTIFICATE.txt').write_text('\n'.join(lines)+'\n');print({'union_orbits':sum(x['orbit'][0]=='union' for x in orbits),'rhs':str(rhs),'nonnegative':min(coef)>=0})
