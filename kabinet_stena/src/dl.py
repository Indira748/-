import json,os,urllib.request as U
from concurrent.futures import ThreadPoolExecutor as T
def o(u):return U.urlopen(U.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()
jobs=[]
def m(n):
    f=json.loads(o('https://api.polyhaven.com/files/'+n))['gltf']['1k']['gltf'];r=[(f['url'],f'as/{n}/{n}.gltf')]
    return r+[(v['url'],f'as/{n}/{k}') for k,v in f['include'].items()]
def t(n):
    d=json.loads(o('https://api.polyhaven.com/files/'+n));return [(d[a]['2k']['jpg']['url'],f'as/t_{n}_{b}.jpg') for a,b in(('Diffuse','d'),('nor_gl','n'),('Rough','r')) if a in d]
with T(8) as e:
    for r in e.map(m,['sofa_02','sofa_03','potted_plant_01','potted_plant_02','potted_plant_04','metal_office_desk','modern_arm_chair_01','modern_coffee_table_01','classic_laptop','desk_lamp_arm_01','GreenChair_01','side_table_01']):jobs+=r
    for r in e.map(t,['dark_brick_wall','white_plaster_02','herringbone_parquet','painted_concrete','wood_floor']):jobs+=r
    def g(x):
        os.makedirs(os.path.dirname(x[1]),exist_ok=True);open(x[1],'wb').write(o(x[0]))
    list(e.map(g,jobs))
print(len(jobs))
