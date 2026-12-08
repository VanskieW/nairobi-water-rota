import json,collections
from shapely.geometry import shape,Point
from shapely.ops import nearest_points
g=json.load(open('wards_full.geojson'))
nb=[f for f in g['features'] if 1366<=int(f['properties']['ward_code'] or 0)<=1450]
W={f['properties']['ward_name'].title():(f['properties'],shape(f['geometry'])) for f in nb}
KNBS={'Dagoretti North':'Dagoretti','Dagoretti South':'Dagoretti','Embakasi East':'Embakasi','Embakasi West':'Embakasi','Embakasi Central':'Embakasi','Embakasi South':'Embakasi','Embakasi North':'Embakasi','Kibra':'Kibra','Mathare':'Mathare','Langata':"Lang'ata",'Makadara':'Makadara','Kamukunji':'Kamukunji','Starehe':'Starehe','Westlands':'Westlands','Roysambu':'Kasarani','Ruaraka':'Kasarani','Kasarani':'Kasarani'}
NJIRU={'Njiru','Ruai','Mwiki'}
FIX=dict(cbd='Nairobi Central',gikomba='Pumwani',kibera_lindi='Lindi',kibera_makina='Makina',kibera_olympic='Sarangombe',ayany='Sarangombe',
 kibera_soweto='Laini Saba',kibera_lainisaba='Laini Saba',kibera_forest='Lindi',highrise='Nyayo Highrise',kabiria='Riruta',mutuini='Mutu-Ini',
 kawangware_e='Kawangware',gatina='Gatina',dagoretti_corner='Riruta',kayole_soweto='Kayole South',mathare_north='Mathare North',kiamaiko='Kiamaiko',
 mathare_4a='Hospital',ksms='Utalii',ngomongo='Korogocho',dandora_1='Dandora Area I',mwiki='Mwiki',chokaa='Njiru',njiru='Njiru',
 westlands_raphta='Parklands/Highridge',westlands_mvuli='Parklands/Highridge',brookside='Parklands/Highridge',kabarsiran='Mountain View',waruku='Kangemi',
 city_park='Parklands/Highridge',park_rd='Parklands/Highridge',umoja1='Umoja I',manyanja='Upper Savannah',tena='Umoja Ii',utawala='Utawala')
OUT={'thindigua','fourways','kirigiti','kiamumbi','njathaini','athi_epz','sasumua_offtake'}
R=json.load(open('schedule.json'))['rows']
for r in R:
    p=Point(r['lon'],r['lat'])
    if r['loc'] in OUT: r['ward']='';r['const']='';r['knbs']='Outside Nairobi County';continue
    name=FIX.get(r['loc'])
    if not name:
        hit=[k for k,(pr,sh) in W.items() if sh.contains(p)]
        if not hit: r['ward']='';r['const']='';r['knbs']='Outside Nairobi County';continue
        name=hit[0]
    pr,sh=W[name]
    if not sh.contains(p):
        inner=sh.buffer(-0.0012) if sh.buffer(-0.0012).area>0 else sh
        q=nearest_points(inner,p)[0]; r['lon'],r['lat']=round(q.x,5),round(q.y,5)
    r['ward']=name; r['const']=pr['constituency_name'].title(); r['knbs']='Njiru' if name in NJIRU else KNBS[r['const']]
json.dump(R,open('rows_ward.json','w'))
c=collections.Counter(r['knbs'] for r in R if r['use']=='Residential'); print(c)
print('wards with lines',len({r['ward'] for r in R if r['ward']}))
