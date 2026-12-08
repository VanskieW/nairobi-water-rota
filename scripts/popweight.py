import json,statistics as st,pyreadr
R=json.load(open('rows_ward.json'))
def T(t): return list(pyreadr.read_r(f'census_rda/{t}.rda').values())[0]
pop=T('V1_T2.7'); pop=pop[pop.County.str.contains('Nairobi')&(pop.AdminArea=='SubCounty')]
P={r.SubCounty:(int(r.Population),float(r['LandArea(in Sq. Km)']),int(r['Population Density(No. per Sq. Km)'])) for _,r in pop.iterrows()}
def sub(t):
    d=T(t); return d[d.County.astype(str).str.upper().str.contains('NAIROBI')&(d.AdminArea=='SubCounty')].assign(k=lambda x:x.SubCounty.str.upper().str.title()).set_index('k')
w=sub('V4_T2.15'); wl=sub('V4_T2.13'); a=sub('V4_T2.36'); ten=sub('V4_T2.10')
key=lambda s:s.upper().title()
C={}
for s in P:
    k=key(s)
    C[s]=dict(pop=P[s][0],area=P[s][1],density=P[s][2],
      piped_dwelling=float(w.loc[k,'Pipedintodwelling']),piped_yard=float(w.loc[k,'Pipedtoyard/Plot']),
      vendor=float(w.loc[k,'WaterVendor']),public_tap=float(w.loc[k,'Publictap/Standpipe']),borehole=float(w.loc[k,'Borehole/TubeWell']),bottled=float(w.loc[k,'Bottledwater']),
      iron_walls=float(wl.loc[k,'Ironsheets']),mud_walls=float(wl.loc[k,'Mud/Cowdung'])+float(wl.loc[k,'Stonewithmud']),
      car=float(a.loc[k,'Car']),fridge=float(a.loc[k,'Refrigerator']),own_home=float(ten.loc[k,'CH_Owned_Perc']))
res=[r for r in R if r['use']=='Residential' and r['knbs'] in C]
for s in C:
    h=[r['hours'] for r in res if r['knbs']==s]; C[s].update(n=len(h),median_h=st.median(h) if h else None,mean_h=round(st.mean(h),1) if h else None,le12=round(sum(x<=12 for x in h)/len(h),3) if h else None,
      gap6=round(sum(r['gap_h']>=144 for r in res if r['knbs']==s)/len(h),3) if h else None)
# resident-weighted: each line in sub-county s carries pop_s/n_s residents
for r in res: r['wt']=C[r['knbs']]['pop']/C[r['knbs']]['n']
tot=sum(r['wt'] for r in res)
def wmed(rows):
    rows=sorted(rows,key=lambda r:r['hours']); c=0; half=sum(r['wt'] for r in rows)/2
    for r in rows:
        c+=r['wt']
        if c>=half: return r['hours']
out=dict(lines_median=st.median(r['hours'] for r in res),res_median=wmed(res),
  lines_le12=round(sum(r['hours']<=12 for r in res)/len(res),3),res_le12=round(sum(r['wt'] for r in res if r['hours']<=12)/tot,3),
  lines_gap6=round(sum(r['gap_h']>=144 for r in res)/len(res),3),res_gap6=round(sum(r['wt'] for r in res if r['gap_h']>=144)/tot,3),
  res_mean=round(sum(r['wt']*r['hours'] for r in res)/tot,1),lines_mean=round(st.mean(r['hours'] for r in res),1))
# spearman
def rank(v):
    s=sorted(range(len(v)),key=lambda i:v[i]); r=[0]*len(v); i=0
    while i<len(s):
        j=i
        while j+1<len(s) and v[s[j+1]]==v[s[i]]: j+=1
        for k in range(i,j+1): r[s[k]]=(i+j)/2
        i=j+1
    return r
def sp(x,y):
    rx,ry=rank(x),rank(y); mx,my=st.mean(rx),st.mean(ry)
    return round(sum((a-mx)*(b-my) for a,b in zip(rx,ry))/ (sum((a-mx)**2 for a in rx)*sum((b-my)**2 for b in ry))**.5,2)
S=[s for s in C if C[s]['n']>=4]
corr={k:sp([C[s]['median_h'] for s in S],[C[s][k] for s in S]) for k in ['piped_dwelling','vendor','public_tap','iron_walls','mud_walls','car','fridge','density','borehole','own_home']}
out['corr_n']=len(S); out['corr']=corr
json.dump(dict(subcounty=C,summary=out),open('census.json','w'),indent=1)
for s,v in sorted(C.items(),key=lambda x:x[1]['median_h'] or 0): print(f"{s:10} pop {v['pop']:7} n {v['n']:3} med {v['median_h']} le12 {v['le12']} gap6 {v['gap6']} piped {v['piped_dwelling']} vendor {v['vendor']} tap {v['public_tap']} car {v['car']} iron {v['iron_walls']}")
print(json.dumps(out,indent=1))
