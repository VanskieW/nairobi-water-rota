# Approximate centroids (lat, lon) for each location key. Hand-placed at neighbourhood
# level, roughly 0.5-1 km accuracy. NOT surveyed coordinates.
C = dict(
cbd=(-1.2864,36.8172), riverside=(-1.2700,36.8020), riverside_e=(-1.2725,36.8085), riverside_w=(-1.2690,36.7930),
lavington=(-1.2780,36.7700), lavington_muthangari=(-1.2755,36.7790), lavington_gitanga=(-1.2850,36.7600),
lavington_kunde=(-1.2805,36.7715), lavington_hendred=(-1.2770,36.7745), lavington_oledume=(-1.2885,36.7790),
lavington_convent=(-1.2760,36.7660), lavington_kingara=(-1.2870,36.7720), lavington_riara=(-1.2905,36.7750),
kileleshwa=(-1.2780,36.7850), kileleshwa_w=(-1.2740,36.7800), kileleshwa_gichugu=(-1.2760,36.7875),
kileleshwa_mandera=(-1.2738,36.7905), kileleshwa_suguta=(-1.2805,36.7860), kileleshwa_othaya=(-1.2725,36.7840),
kileleshwa_laikipia=(-1.2770,36.7935), kileleshwa_githunguri=(-1.2805,36.7925), james_gichuru=(-1.2650,36.7720),
dod=(-1.2955,36.8030), st_georges=(-1.2745,36.8000),
upperhill_ralph=(-1.2940,36.8105), uon_mamlaka=(-1.2790,36.8130), kilimani_lenana=(-1.2950,36.7950),
kilimani_kindaruma=(-1.2915,36.7900), hurlingham=(-1.2970,36.7985), daystar=(-1.2870,36.8060),
kilimani_oledume=(-1.2950,36.7850), yaya=(-1.2930,36.7870), kilimani_elgeyo=(-1.2880,36.7840),
kilimani_ndemi=(-1.2990,36.7800), kilimani_chania=(-1.2925,36.7935), kilimani_wood=(-1.2860,36.7885),
kabiria=(-1.2950,36.7300), dagoretti_corner=(-1.2990,36.7480), kawangware=(-1.2850,36.7480),
kawangware_e=(-1.2830,36.7555), waithaka=(-1.2900,36.7130), dagoretti_market=(-1.2930,36.6970),
kinoo=(-1.2560,36.6900), uthiru=(-1.2620,36.7110), mutuini=(-1.2970,36.6880), gatina=(-1.2790,36.7400),
ngando=(-1.3020,36.7400), ndwaru=(-1.2880,36.7050),
ngong_rd_mid=(-1.3000,36.7750), kabarnet=(-1.3030,36.7820), muchai=(-1.3050,36.7750),
joseph_kangethe=(-1.3060,36.7810), woodley=(-1.3020,36.7900), kibera_makina=(-1.3110,36.7880),
jamhuri=(-1.3080,36.7690), harlequins=(-1.3075,36.7610), ngumo=(-1.3060,36.7960), upperhill=(-1.2970,36.8130),
upperhill_matumbato=(-1.2960,36.8180), knh=(-1.3010,36.8070), fort_jesus=(-1.3040,36.7860), adams=(-1.2990,36.7840),
kibera_lindi=(-1.3150,36.7850), kenyatta_market=(-1.3060,36.7975), kibera_olympic=(-1.3130,36.7700),
ayany=(-1.3120,36.7660), highrise=(-1.3080,36.8000), kibera_soweto=(-1.3170,36.7940),
kibera_lainisaba=(-1.3150,36.7800), mbagathi=(-1.3070,36.8030), kibera_forest=(-1.3150,36.7750),
langata_dam=(-1.3300,36.7850), sunvalley=(-1.3300,36.7650), uhuru_gardens=(-1.3230,36.8000),
onyonka=(-1.3310,36.7800), ngeno=(-1.3230,36.7960), southlands=(-1.3260,36.7820), langata_barracks=(-1.3270,36.7930),
madaraka=(-1.3080,36.8150), akila=(-1.3190,36.8060), mai_mahiu=(-1.3180,36.8150), south_c=(-1.3200,36.8270),
phenom=(-1.3350,36.7730), carnivore=(-1.3290,36.8030), south_c_w=(-1.3180,36.8200), nairobi_west=(-1.3110,36.8200),
nairobi_west_sc=(-1.3090,36.8225), kpa_flats=(-1.3150,36.8100),
karen=(-1.3200,36.7100), karen_bogani=(-1.3300,36.7230), karen_langata_south=(-1.3450,36.7400),
karen_ndege=(-1.3370,36.7180), karen_kerarapon=(-1.3500,36.7000),
dunga_rd=(-1.3070,36.8560), south_b=(-1.3080,36.8370), south_b_golden=(-1.3100,36.8420), makongeni=(-1.2920,36.8420),
shauri_moyo=(-1.2870,36.8410), burma=(-1.2850,36.8460), kariokor=(-1.2780,36.8320), bahati=(-1.2870,36.8530),
maringo=(-1.2940,36.8560), buruburu_34=(-1.2860,36.8770), buruburu_5=(-1.2830,36.8830), buruburu_2=(-1.2880,36.8700),
eastleigh=(-1.2750,36.8480), kiambiu=(-1.2930,36.8650), jericho=(-1.2900,36.8620), gikomba=(-1.2850,36.8350),
buruburu_1=(-1.2905,36.8760), mater=(-1.3080,36.8410), capital_centre=(-1.3180,36.8340),
industrial_area=(-1.3050,36.8500), lungalunga=(-1.3020,36.8620),
embakasi_barracks=(-1.3170,36.9050), utawala=(-1.2850,36.9600), mama_lucy=(-1.2810,36.9000),
kariobangi_south=(-1.2670,36.8750), nasra=(-1.2820,36.8930), jacaranda_est=(-1.2840,36.8960), komarock=(-1.2700,36.9100),
komarock_e=(-1.2680,36.9200), njiru=(-1.2550,36.9350), kayole_lower=(-1.2750,36.9050), kangundo_rd=(-1.2600,36.9400),
kangundo_rd_e=(-1.2650,36.9150), chokaa=(-1.2450,36.9500), mowlem=(-1.2650,36.9000), kayole_upper=(-1.2780,36.9150),
kayole_soweto=(-1.2800,36.9220),
mathare_north=(-1.2470,36.8670), ksms=(-1.2480,36.8790), kiamaiko=(-1.2550,36.8600), mathare_4a=(-1.2560,36.8500),
pangani=(-1.2680,36.8400), huruma=(-1.2580,36.8700), survey=(-1.2330,36.8750), mukima=(-1.2280,36.8650),
thome=(-1.2150,36.8800), safari_park=(-1.2240,36.8800), trm=(-1.2190,36.8880), usiu=(-1.2190,36.8790),
garden_estate=(-1.2250,36.8500), ridgeways=(-1.2200,36.8500), zimmerman=(-1.2100,36.9000), githurai=(-1.2030,36.9110),
githurai_thika=(-1.1980,36.9150), kamiti=(-1.1850,36.9000), kahawa_west=(-1.1870,36.8970), kahawa_west_n=(-1.1800,36.9200),
kiwanja=(-1.1750,36.9300), kahawa_soweto=(-1.1910,36.9250), kiamumbi=(-1.1850,36.8850), mirema=(-1.2120,36.8780),
lucky_summer=(-1.2380,36.8930), baba_dogo=(-1.2420,36.8850), ruaraka_epz=(-1.2430,36.8780), ku=(-1.1810,36.9330),
njathaini=(-1.2050,36.8500), fourways=(-1.2010,36.8350), thindigua=(-1.2000,36.8250), runda_mumwe=(-1.2100,36.8250),
marurui=(-1.2150,36.8650), ngethu_offtake=(-1.2100,36.8300), kirigiti=(-1.1650,36.8300),
ngomongo=(-1.2400,36.8800), ngumba=(-1.2300,36.8850), dandora=(-1.2530,36.8990), dandora_1=(-1.2580,36.8930),
kbl=(-1.2300,36.8780), kasarani=(-1.2220,36.8980), kasarani_e=(-1.2280,36.9200), mwiki=(-1.2200,36.9250),
kariobangi_north=(-1.2530,36.8840), njiru_hc=(-1.2480,36.9450), saika=(-1.2620,36.9250), ruai=(-1.2650,37.0000),
ruai_block10=(-1.2700,36.9900), kamulu=(-1.2800,37.0300),
park_rd=(-1.2620,36.8350), ngara=(-1.2700,36.8280), city_park=(-1.2580,36.8270), gigiri=(-1.2340,36.8030),
unep=(-1.2330,36.8150), muthaiga=(-1.2480,36.8350), loresho=(-1.2480,36.7480), kabete_campus=(-1.2500,36.7400),
kitisuru=(-1.2350,36.7700), peponi=(-1.2420,36.7800), nyari=(-1.2310,36.7800), isk=(-1.2370,36.7700),
isk_kabete=(-1.2450,36.7550), kihingo=(-1.2250,36.7600), hillview=(-1.2240,36.7920), thigiri=(-1.2400,36.7990),
spring_valley=(-1.2470,36.7930), parklands_upper=(-1.2560,36.8170), parklands=(-1.2605,36.8195), muthaiga_w=(-1.2520,36.8280),
westlands_lower=(-1.2650,36.8080), westlands_raphta=(-1.2610,36.7950), westlands_terrace=(-1.2600,36.8000),
westlands_mvuli=(-1.2640,36.8020), westlands_lantana=(-1.2620,36.8050), mathenge=(-1.2560,36.8030),
mathenge_upper=(-1.2510,36.7970), eldama_ravine=(-1.2550,36.7920), brookside=(-1.2630,36.7880), kabarsiran=(-1.2620,36.7780),
waruku=(-1.2560,36.7600), kangemi=(-1.2620,36.7480), runda=(-1.2180,36.8130), tala_rd=(-1.2490,36.7880),
sasumua_offtake=(-1.2150,36.7500),
diamond_park=(-1.3140,36.8450), autosterile=(-1.3200,36.8600), imara_daima=(-1.3290,36.8750),
embakasi_village=(-1.3200,36.9100), baraka=(-1.3180,36.8980), athi_epz=(-1.3950,36.9600), umoja1=(-1.2850,36.8950),
manyanja=(-1.2900,36.8850), tena=(-1.2900,36.8920), umoja=(-1.2800,36.8980), donholm=(-1.2950,36.8900),
tassia=(-1.3080,36.9050), greenspan=(-1.2880,36.9030), jkia=(-1.3320,36.9250),
)

# Use type. institution = hospitals, universities, barracks, prisons, factories, embassies, markets, CBD/industrial.
INSTITUTION = set("""mathare_4a dod st_georges uon_mamlaka daystar knh upperhill_matumbato nairobi_west_sc cbd dunga_rd
industrial_area lungalunga gikomba mater capital_centre embakasi_barracks mama_lucy ksms survey safari_park usiu kamiti
ruaraka_epz ku kbl unep kabete_campus autosterile athi_epz jkia langata_barracks""".split())
BULK = set("ngethu_offtake kirigiti sasumua_offtake isk_kabete".split())
# Indicative settlement type for residential rows (editorial, coarse):
LOW = set("""kibera_lindi kibera_makina kibera_olympic kibera_soweto kibera_lainisaba kibera_forest ayany kawangware
kawangware_e kangemi waruku mathare_north mathare_4a kiamaiko huruma kariobangi_north kariobangi_south dandora dandora_1
kayole_soweto kayole_lower kiambiu lucky_summer baba_dogo ngomongo kahawa_soweto gatina makongeni shauri_moyo burma
kariokor maringo bahati njiru kangundo_rd saika imara_daima""".split())
HIGH = set("""riverside riverside_e riverside_w lavington lavington_muthangari lavington_gitanga lavington_kunde
lavington_hendred lavington_oledume lavington_convent lavington_kingara lavington_riara kileleshwa kileleshwa_w
kileleshwa_gichugu kileleshwa_mandera kileleshwa_suguta kileleshwa_othaya kileleshwa_laikipia kileleshwa_githunguri
james_gichuru kilimani_lenana kilimani_kindaruma hurlingham kilimani_oledume yaya kilimani_elgeyo kilimani_ndemi
kilimani_chania kilimani_wood upperhill upperhill_ralph karen karen_bogani karen_langata_south karen_ndege karen_kerarapon
gigiri muthaiga muthaiga_w loresho kitisuru peponi nyari isk kihingo hillview thigiri spring_valley parklands_upper
parklands westlands_lower westlands_raphta westlands_terrace westlands_mvuli westlands_lantana mathenge mathenge_upper
eldama_ravine brookside kabarsiran runda runda_mumwe tala_rd garden_estate ridgeways""".split())
