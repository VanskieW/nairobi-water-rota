import json,statistics as st,sys
sys.path.insert(0,'.')
from analyze import parse,SL  # reuses parser
R=json.load(open('rows_ward.json'))
J={}
for l in open('june2025.txt'):
    if l.startswith('#') or not l.strip(): continue
    i,s=l.rstrip('\n').split('|'); J[int(i)]=s
for i,r in enumerate(R):
    if i in J:
        f,_=parse(J[i]); r['h25']=sum(f)/SL; r['s25']=J[i]
    else: r['h25']=None; r['s25']=''
m=[r for r in R if r['h25'] is not None]
res=[r for r in m if r['use']=='Residential']
d=[r['hours']-r['h25'] for r in res]
print('matched',len(m),'res',len(res))
print('median 2025',st.median(r['h25'] for r in res),'median 2026',st.median(r['hours'] for r in res))
print('cut',sum(x<0 for x in d),'same',sum(x==0 for x in d),'more',sum(x>0 for x in d))
print('total res hours 2025',sum(r['h25'] for r in res),'2026',sum(r['hours'] for r in res), round(1-sum(r['hours'] for r in res)/sum(r['h25'] for r in res),3))
inst=[r for r in m if r['use']!='Residential']
print('inst total', sum(r['h25'] for r in inst), sum(r['hours'] for r in inst))
import collections
for g in sorted({r['region'] for r in res}):
    a=[r for r in res if r['region']==g]
    print(f"{g:15} n{len(a):3} 2025 {st.median(x['h25'] for x in a):6} 2026 {st.median(x['hours'] for x in a):6} cut% {round(1-sum(x['hours'] for x in a)/sum(x['h25'] for x in a),2)}")
for t in ['L','M','H']:
    a=[r for r in res if r['tier'][:1]==t]
    print(t,len(a),st.median(x['h25'] for x in a),st.median(x['hours'] for x in a),round(1-sum(x['hours'] for x in a)/sum(x['h25'] for x in a),2))
print('biggest cuts')
for r in sorted(res,key=lambda r:r['hours']-r['h25'])[:10]: print(r['h25'],'->',r['hours'],r['region'],r['area'][:50])
print('gains')
for r in sorted(res,key=lambda r:r['hours']-r['h25'])[-6:]: print(r['h25'],'->',r['hours'],r['region'],r['area'][:50])
json.dump(R,open('rows_full.json','w'))
