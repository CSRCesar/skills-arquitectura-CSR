# -*- coding: utf-8 -*-
"""Crea un modelo BIM en Archicad con elementos nativos a partir de un JSON, por el complemento Tapir.
Uso:  python crear_modelo.py modelo.json revisar   (solo lee: version, proyecto abierto, numero de elementos)
      python crear_modelo.py modelo.json prueba    (un elemento de cada tipo y material, para comprobar cotas)
      python crear_modelo.py modelo.json crear     (todo; guarda el avance junto al JSON y se puede reanudar)
Solo crea si el proyecto abierto no tiene elementos. Solo biblioteca estandar. Formato del JSON: references/formato-modelo.md"""
import json,math,os,sys,time,urllib.request
if len(sys.argv)<2: sys.exit(__doc__)
ARCH=os.path.abspath(sys.argv[1]); M=json.load(open(ARCH,encoding='utf-8')); PREF=M.get('prefijo','BIM')
AVANCE=os.path.splitext(ARCH)[0]+'_avance.json'
for _e in M['E']:
    if _e['t']!='wall': continue
    # un muro de longitud cero enviado por Tapir cierra Archicad
    if math.dist(_e['a'],_e['b'])<.01: sys.exit(f"Muro con longitud cero: {_e.get('id')}")
    # Archicad vuelve positivo el arco negativo de un muro y lo abomba al reves: se traza en sentido contrario con arco positivo
    if _e.get('arc',0)<0:
        _L=math.dist(_e['a'],_e['b'])/2/math.sin(-_e['arc']/2)*-_e['arc']
        _e['a'],_e['b'],_e['arc']=_e['b'],_e['a'],-_e['arc']
        for _d in _e.get('doors',[]): _d['o']=_L-_d['o']
PUERTO=None
modo_prueba=False
def crudo(cmd,par=None,port=None,t=600):
    b=json.dumps({'command':cmd,'parameters':par or {}}).encode()
    r=urllib.request.Request(f'http://127.0.0.1:{port or PUERTO}',b,{'Content-Type':'application/json'})
    return json.loads(urllib.request.urlopen(r,timeout=t).read().decode('utf-8'))
def tapir(n,par=None):
    r=crudo('API.ExecuteAddOnCommand',{'addOnCommandId':{'commandNamespace':'TapirCommand','commandName':n},'addOnCommandParameters':par or {}})
    for _ in range(40):   # 4001: alguien esta usando Archicad; el comando no se ejecuto, se espera
        if r.get('succeeded') or (r.get('error') or {}).get('code')!=4001: break
        print(n,'espera: Archicad ocupado',flush=True); time.sleep(15)
        r=crudo('API.ExecuteAddOnCommand',{'addOnCommandId':{'commandNamespace':'TapirCommand','commandName':n},'addOnCommandParameters':par or {}})
    if not r.get('succeeded'): raise RuntimeError(f"{n}: {r.get('error')}")
    return r['result']['addOnCommandResponse']
def buscar():
    global PUERTO
    for p in range(19723,19744):
        try:
            if crudo('API.GetProductInfo',port=p,t=1).get('succeeded'): PUERTO=p; return p
        except Exception: pass
    sys.exit('No encontre Archicad abierto.')
def atributos(t):
    r=tapir('GetAttributesByType',{'attributeType':t}); return r.get('attributes',r if isinstance(r,list) else [])
def gid(a): return {'guid':a['attributeId']['guid']}
def crear_atributos():
    """Superficies, materiales de construccion, compuestos y perfiles definidos en el JSON"""
    B=M['bim']
    def faltan(t,ns): ya={a['name'] for a in atributos(t)}; return [n for n in ns if n not in ya]
    def revisa(n,r):
        mal=[x for x in r.get('attributeIds',[]) if 'attributeId' not in x]
        if mal: raise RuntimeError(f'{n}: {mal[:3]}')
    F=faltan('Surface',B['sup'])
    if F: revisa('superficies',tapir('CreateSurfaces',{'surfaceDataArray':[{'name':n,'materialType':B['sup'][n][4],'ambientReflection':70,'diffuseReflection':70,'specularReflection':30 if B['sup'][n][4] in('Metal','Glass') else 5,'shine':5000 if B['sup'][n][4] in('Metal','Glass') else 0,'transparency':B['sup'][n][3],'transparencyAttenuation':0,'emissionAttenuation':0,'surfaceColor':dict(zip(('red','green','blue'),[c/255 for c in B['sup'][n][:3]])),'specularColor':{'red':1,'green':1,'blue':1},'emissionColor':{'red':0,'green':0,'blue':0}} for n in F]}))
    si={a['name']:int(a['index']) for a in atributos('Surface')}
    F=faltan('BuildingMaterial',B['bm'])
    if F:
        fi=atributos('Fill'); rel=lambda ps:next((int(a['index']) for p in ps for a in fi if p in a['name'].lower()),int(fi[0]['index']))
        def trama(n):
            l=n.lower()
            if 'concreto' in l and 'block' not in l: return rel(['concreto','hormig','concrete'])
            if 'block' in l: return rel(['bloque','ladrillo','block','brick'])
            if 'tierra' in l: return rel(['tierra','earth','soil'])
            if 'pir' in l.split() or 'bastidor' in l: return rel(['aisla','insul'])
            if 'duela' in l: return rel(['madera','timber','wood'])
            if 'aire' in l: return rel(['aire','air','vac','empty'])
            return rel(['100','sólido','solid'])
        revisa('materiales',tapir('CreateBuildingMaterials',{'buildingMaterialDataArray':[{'name':n,'id':f'{PREF}-{k+1:02d}','description':B['bm'][n][5],'connPriority':B['bm'][n][4],'cutFillIndex':trama(n),'cutFillPen':1,'cutFillBackgroundPen':19,'cutSurfaceIndex':si[B['bm'][n][0]],'density':B['bm'][n][1],'thermalConductivity':B['bm'][n][2],'heatCapacity':B['bm'][n][3],'showUncutLines':True,'collisionDetection':True} for k,n in enumerate(F)]}))
    bm={a['name']:gid(a) for a in atributos('BuildingMaterial')}
    F=faltan('Composite',B['comp']); ln={'attributeId':gid(atributos('Line')[0])}
    if F:
        def capas_(L):
            m=max(range(len(L)),key=lambda i:L[i][1]); return [{'type':'Core' if i==m else 'Finish' if L[i][1]<.05 else 'Other','buildingMaterialId':{'attributeId':bm[a]},'framePen':1,'thickness':t} for i,(a,t) in enumerate(L)]
        revisa('compuestos',tapir('CreateComposites',{'compositeDataArray':[{'name':n,'useWith':[B['comp'][n][0]],'skins':capas_(B['comp'][n][1]),'separators':[{'lineTypeId':ln,'linePen':1}]*(len(B['comp'][n][1])+1)} for n in F]}))
    F=faltan('Profile',B['perf'])
    if F: revisa('perfiles',tapir('CreateProfiles',{'profileDataArray':[{'name':n,'beamType':B['perf'][n]['uso']=='beam','coluType':B['perf'][n]['uso']=='column','wallType':False,'newSkins':[{'contours':[{'polygonCoordinates':[xy(p) for p in c]} for c in B['perf'][n]['c']],'buildingMaterialId':{'attributeId':bm[B['perf'][n]['bm']]},'isCore':True}]} for n in F]}))
    return dict(bm=bm,comp={a['name']:gid(a) for a in atributos('Composite')},perf={a['name']:gid(a) for a in atributos('Profile')})
CAPAS={k:f'{PREF} - {n}' for k,n in M['capas'].items()}
def capas():
    ya={a['name']:int(a['index']) for a in atributos('Layer')}
    f=[{'name':n} for n in CAPAS.values() if n not in ya]
    if f: tapir('CreateLayers',{'layerDataArray':f}); ya={a['name']:int(a['index']) for a in atributos('Layer')}
    return {k:ya[n] for k,n in CAPAS.items()}
xy=lambda p:{'x':p[0],'y':p[1]}
Z={l['i']:l['z'] for l in M['levels']}
def niveles():
    act=tapir('GetStories'); print('niveles actuales',act['firstStory'],act['lastStory'])
    r=tapir('SetStories',{'stories':[{'index':l['i'],'dispOnSections':True,'level':l['z'],'name':l['n']} for l in M['levels']]}); print('SetStories',r)
    s=tapir('GetStories')['stories']; mal=[l for l in M['levels'] if not any(abs(x['level']-l['z'])<.001 and x['name']==l['n'] for x in s)]
    if mal: sys.exit(f'Los niveles no quedaron bien: {mal}')
    return {l['i']:next(x['index'] for x in s if x['name']==l['n']) for l in M['levels']}
def alto_perfil(n):
    """Archicad ancla las trabes de perfil en el origen del perfil (su centro), no arriba"""
    return max(p[1] for c in M['bim']['perf'][n]['c'] for p in c)
def cargas(mt,cp,ni):
    """-> lista de (indice, comando, clave, datos)"""
    def b(e):
        if 'comp' in e: return {'structureType':'Composite','compositeId':mt['comp'][e['comp']]}
        if 'perf' in e: return {'profileId':mt['perf'][e['perf']]}
        return {'structureType':'Basic','buildingMaterialId':mt['bm'][e['bm']]} if e['t'] in('wall','slab','ramp') else {'buildingMaterialId':mt['bm'][e['bm']]}
    R=[]
    for n,e in enumerate(M['E']):
        t=e['t'];st=e['st'];c={'floorIndex':ni[st],**({'id':e['id']} if t!='grid' else {})}; ly={'layerIndex':cp[e['lay']]}; z0=Z[st]
        if t=='wall': R.append((n,'CreateWalls','wallsData',{**c,**ly,**b(e),'begCoordinate':xy(e['a']),'endCoordinate':xy(e['b']),'zCoordinate':round(e['z']-z0,4),'height':e['h'],'thickness':e['th'],'offset':0.0,'referenceLineLocation':'Center',**({'arcAngle':e['arc']} if e.get('arc') else {})}))
        elif t=='slab': R.append((n,'CreateSlabs','slabsData',{**c,**ly,**b(e),'referencePlaneLocation':'Top','level':e['top'],'thickness':e['th'],'polygonCoordinates':[xy(p) for p in e['poly']],'holes':[{'polygonCoordinates':[xy(p) for p in h]} for h in e.get('holes',[])]}))
        elif t=='col': R.append((n,'CreateColumns','columnsData',{**c,**ly,**b(e),'coordinates':{'x':e['x'],'y':e['y'],'z':e['z']},'height':e['h'],**({} if 'perf' in e else {'width':e['w'],'depth':e['w'],'circleBased':False}),'coreAnchor':'Center'}))
        elif t=='beam': R.append((n,'CreateBeams','beamsData',{**c,**ly,**b(e),'begCoordinate':xy(e['a']),'endCoordinate':xy(e['b']),'zCoordinate':round(e['top']-(alto_perfil(e['perf']) if 'perf' in e else 0),4),**({} if 'perf' in e else {'width':e['w'],'height':e['h']}),'anchorPoint':'TopCenter',**({'arcAngle':e['arc']} if e.get('arc') else {})}))
        elif t=='cw': R.append((n,'CreateCurtainWalls','curtainWallsData',{**c,'coordinates':[xy(p) for p in e['pts']],'zCoordinate':e['z'],'height':e['h'],
            'primaryPattern':{'sizes':[1.2],'logic':'BestDivision','origin':'StartWithPattern'},'secondaryPattern':{'sizes':[2.65,1.0],'logic':'BestDivision','origin':'StartWithPattern'},
            'cells':[{'columnIndex':0,'rowIndex':k,'panelClassIndex':1,'leftFrameClassIndex':4,'bottomFrameClassIndex':5} for k in(0,1)]}))
        elif t=='rail': R.append((n,'CreateRailingsFromPolyline','railingsData',{**c,'polylineCoordinates':[{'x':p[0],'y':p[1],'z':round(e['z']-z0,4)} for p in e['pts']],'height':e['h']}))
        elif t=='stair': R.append((n,'CreateStairs','stairsData',{**c,**ly,'baseLinePoints':[xy(p) for p in e['pts']],'baselinePosition':'Center','zCoordinate':e['z'],'totalHeight':e['h'],'flightWidth':e['w'],'stepNum':e['n'],'treadDepth':.30}))
        elif t=='ramp':
            xs=[p[0] for p in e['poly']]; ang=math.atan2(e['zhi']-e['zlo'],abs(e['yhi']-e['ylo'])); y=e['ylo']; up=e['yhi']>e['ylo']
            pv=(xy((min(xs),y)),xy((max(xs),y))) if up else (xy((max(xs),y)),xy((min(xs),y)))
            R.append((n,'CreateRoofs','roofsData',{**c,**ly,**b(e),'level':e['zlo']-e['th']/math.cos(ang),'thickness':e['th'],'polygonCoordinates':[xy(p) for p in e['poly']],'pivotLine':{'begCoordinate':pv[0],'endCoordinate':pv[1]},'angle':ang}))
        elif t=='zone': R.append((n,'CreateZones','zonesData',{**c,**ly,'name':e['name'],'numberStr':e['num'],'height':2.6,'geometry':{'polygonCoordinates':[xy(p) for p in e['poly']]}}))
        elif t=='grid': R.append((n,'CreateGridElements','gridElements',{**c,**ly,'begCoordinate':xy(e['a']),'endCoordinate':xy(e['b']),'_n':e['name']}))
    return R
ORDEN=['CreateGridElements','CreateColumns','CreateSlabs','CreateWalls','CreateBeams','CreateRoofs','CreateStairs','CreateCurtainWalls','CreateRailingsFromPolyline','CreateZones']
def mandar(cmd,clave,L,av,lote=60):
    L=[x for x in L if str(x[0]) not in av['ids']]
    for i in range(0,len(L),lote):
        P=L[i:i+lote]; r=tapir(cmd,{clave:[{k:v for k,v in x[3].items() if k[0]!='_'} for x in P]})
        el=r.get('elements') or next((v for v in r.values() if isinstance(v,list)),[])
        if len(el)!=len(P) and r.get('error',{}).get('code')==-7004:   # Archicad deshizo el lote completo: no se creo nada
            print(cmd,'lote deshecho, reintento:',r['error']['message'][:120]); time.sleep(2)
            r=tapir(cmd,{clave:[{k:v for k,v in x[3].items() if k[0]!='_'} for x in P]}); el=r.get('elements') or []
        if len(el)!=len(P):
            if modo_prueba: print('FALLA',cmd,str(r)[:300]); av['err']+=[[x[0],cmd,str(r)[:200]] for x in P]; guardar(av); continue
            raise RuntimeError(f'{cmd}: respuesta inesperada {str(r)[:400]}')
        for x,q in zip(P,el):
            if 'elementId' in q: av['ids'][str(x[0])]=q['elementId']['guid']
            else: av['err'].append([x[0],cmd,str(q.get('error',q))[:200]])
        guardar(av); print(cmd,min(i+lote,len(L)),'/',len(L),'errores',len(av['err']))
def guardar(a): json.dump(a,open(AVANCE,'w'))
def puertas(av,solo=None):
    L=[]
    for n,e in enumerate(M['E']):
        if e['t']!='wall' or str(n) not in av['ids'] or (solo is not None and n not in solo): continue
        for j,d in enumerate(e.get('doors',[])):
            k=f'{n}d{j}'
            if k in av['ids']: continue
            w=d['w']
            L.append((k,None,None,{'ownerWallId':{'guid':av['ids'][str(n)]},'width':w,'height':min(d['h'],e['h']-.05),'sillHeight':0.0,'centerOffset':round(d['o'],4)}))
    mandar('CreateDoors','doorsData',L,av,50)
def acabar(av,cp,ni):
    """capa de muros cortina y barandales, nivel de origen de barandales y materiales de sus piezas"""
    ok=lambda n,r:print(n,sum(bool(x.get('success')) for x in r.get('executionResults',[])),'bien;',[x for x in r.get('executionResults',[]) if not x.get('success')][:3],str(r)[:200] if 'executionResults' not in r else '')
    T=[(M['E'][int(k)],{'elementId':{'guid':g}}) for k,g in av['ids'].items() if 'd' not in k]
    C=[x for x in T if x[0]['t']=='cw']; B=[x for x in T if x[0]['t']=='rail']
    if C:
        ok('capa muro cortina',tapir('SetDetailsOfElements',{'elementsWithDetails':[{**q,'details':{'layerIndex':cp[e['lay']]}} for e,q in C]}))
        ok('panel 28 mm',tapir('ModifyCurtainWallClasses',{'curtainWallsWithClasses':[{**q,'panelClasses':[{'classIndex':k,'thickness':.028} for k in(1,2)]} for e,q in C]}))
    if B: ok('capa y nivel barandales',tapir('SetDetailsOfElements',{'elementsWithDetails':[{**q,'details':{'layerIndex':cp[e['lay']],'floorIndex':ni[e['st']],'keepPosition':True}} for e,q in B]}))
    at={a['name']:a for a in atributos('BuildingMaterial')}; pz=M['bim'].get('piezas',{})
    E=[q for e,q in T if e['t']=='stair']
    if E and 'escalera' in pz:
        con=gid(at[pz['escalera']]); ok('material de escaleras',tapir('ModifyStairs',{'stairsWithDetails':[{**q,'structures':[{'role':o,'side':'UnderSide','monolith':{'buildingMaterialId':con}} for o in('Run','Landing')]} for q in E]}))
    # postes y balaustres no admiten cambio de material por pieza
    V={t:(p,pz[k]) for t,p,k in(('CurtainWallPanel','panelBMat','panel'),('CurtainWallFrame','ac_CWFrameBuildMat','marco'),('RailingToprail','bmatRail','pasamanos')) if k in pz}
    L=[]
    for i in range(0,len(C+B),20):
        P=[q for _,q in (C+B)[i:i+20]]; hijos=tapir('GetSubelementsOfHierarchicalElements',{'elements':P})['subelements']
        for h in hijos:
            for lista in h.values():
                if isinstance(lista,list): L+=[{'elementId':x['elementId']} for x in lista if 'elementId' in x]
    bien=mal=0; ej=''
    for i in range(0,len(L),400):
        P=L[i:i+400]; D=tapir('GetDetailsOfElements',{'elements':P})['detailsOfElements']
        G=[{**q,'gdlParameters':[{'name':V[d['type']][0],'value':int(at[V[d['type']][1]]['index'])}]} for q,d in zip(P,D) if d.get('type') in V]
        if not G: continue
        for x in tapir('SetGDLParametersOfElements',{'elementsWithGDLParameters':G})['executionResults']:
            if x.get('success'): bien+=1
            else: mal+=1; ej=str(x)[:200]
    print('piezas con material propio',bien,'sin cambio',mal,ej)
CLAS={'wall':('muro','wall'),'slab':('losa','forjado','slab'),'col':('columna','pilar','column'),'beam':('viga','trabe','beam'),'cw':('muro cortina','curtain wall'),'rail':('barandilla','barandal','railing'),'stair':('escalera','stair'),'ramp':('rampa','ramp'),'zone':('espacio','space')}
def clasificar(av):
    """clasifica con el sistema de la plantilla y escribe Sistema / Especificacion / Origen del dato"""
    S=crudo('API.GetAllClassificationSystems')['result']['classificationSystems']; S.sort(key=lambda s:'archicad' not in s['name'].lower()); sid=S[0]['classificationSystemId']; print('clasificacion',S[0]['name'])
    I=[]
    def baja(L):
        for q in L: q=q['classificationItem']; I.append(q); baja(q.get('children',[]))
    baja(crudo('API.GetAllClassificationsInSystem',{'classificationSystemId':sid})['result']['classificationItems'])
    tx=lambda q:(q.get('id','')+' '+q.get('name','')).lower(); it={}
    for t,ps in CLAS.items():
        c=[q for p in ps for q in sorted((q for q in I if p in tx(q)),key=lambda q:len(tx(q)))]
        if c: it[t]=c[0]['classificationItemId']
    print('sin clase en la plantilla',[t for t in CLAS if t not in it])
    G=[(k,{'elementId':{'guid':g}}) for k,g in av['ids'].items() if 'd' not in k and M['E'][int(k)]['t'] in it]
    for i in range(0,len(G),300): r=crudo('API.SetClassificationsOfElements',{'elementClassifications':[{**e,'classificationId':{'classificationSystemId':sid,'classificationItemId':it[M['E'][int(k)]['t']]}} for k,e in G[i:i+300]]}); assert r['succeeded'],r
    ids=av.get('prop')
    if not ids:
        g=tapir('CreatePropertyGroups',{'propertyGroups':[{'propertyGroup':{'name':f'{PREF} BIM','description':'Datos del modelo'}}]})['propertyGroupIds'][0]['propertyGroupId']
        dis=[{'classificationItemId':x} for x in {json.dumps(v):v for v in it.values()}.values()]
        r=tapir('CreatePropertyDefinitions',{'propertyDefinitions':[{'propertyDefinition':{'name':n,'description':n,'type':'string','isEditable':True,'availability':dis,'group':{'propertyGroupId':g}}} for n in('Sistema','Especificación','Origen del dato')]}); ids=[x['propertyId']['guid'] for x in r['propertyIds']]; av['prop']=ids; guardar(av)
    V=[]
    for k,e in G:
        x=M['E'][int(k)]; esp=x.get('comp') or x.get('perf') or x.get('bm') or x.get('sis','')
        V+=[{**e,'propertyId':{'guid':p},'propertyValue':{'value':v}} for p,v in zip(ids,(x.get('sis',''),esp,x.get('org','')))]
    mal=0
    for i in range(0,len(V),600): mal+=sum(not q.get('success') for q in tapir('SetPropertyValuesOfElements',{'elementPropertyValues':V[i:i+600]}).get('executionResults',[]))
    print('propiedades escritas',len(V)-mal,'con error',mal)
def cajas(av):
    """compara la caja 3D de cada elemento con la cota esperada"""
    I=[(k,g) for k,g in av['ids'].items() if 'd' not in k]; mal=[];ok=0
    for i in range(0,len(I),200):
        P=I[i:i+200]; r=tapir('Get3DBoundingBoxes',{'elements':[{'elementId':{'guid':g}} for _,g in P]})['boundingBoxes3D']
        for (k,_),q in zip(P,r):
            e=M['E'][int(k)]; bx=q.get('boundingBox3D')
            if not bx or e['t'] in('zone','grid','stair','rail'): continue
            if e['t']=='slab': a,b=e['top']-e['th'],e['top']
            elif e['t']=='beam': a,b=e['top']-(alto_perfil(e['perf'])-min(p[1] for c in M['bim']['perf'][e['perf']]['c'] for p in c) if 'perf' in e else e['h']),e['top']
            elif e['t']=='ramp': a,b=e['zlo']-e['th']/math.cos(math.atan2(e['zhi']-e['zlo'],abs(e['yhi']-e['ylo']))),e['zhi']
            else: a,b=e['z'],e['z']+e['h']
            if abs(bx['zMin']-a)>.03 or abs(bx['zMax']-b)>.03: mal.append((k,e['t'],e['st'],round(bx['zMin'],2),round(bx['zMax'],2),round(a,2),round(b,2)))
            else: ok+=1
    print('cotas correctas',ok,'distintas',len(mal),mal[:12])
def contar():
    """elementos del proyecto sin contar los alzados y cortes que trae la plantilla"""
    el=tapir('GetAllElements').get('elements',[])
    if not el: return 0
    return sum(d.get('type') not in ('Elevation','Section','InteriorElevation') for d in tapir('GetDetailsOfElements',{'elements':el})['detailsOfElements'])
def main(modo):
    print('puerto',buscar(),crudo('API.GetProductInfo')['result']); print('Tapir',tapir('GetAddOnVersion')); print('proyecto',tapir('GetProjectInfo'))
    n=contar(); print('elementos en el proyecto abierto',n)
    if modo=='revisar': return
    av=json.load(open(AVANCE)) if os.path.exists(AVANCE) else {'ids':{},'err':[]}
    av['err']=[]   # al reanudar se reintentan los que fallaron
    if n and not av['ids']: sys.exit('El proyecto abierto ya tiene elementos. Abre un proyecto nuevo y vuelve a correr.')
    global modo_prueba; modo_prueba=modo=='prueba'
    mt=crear_atributos(); cp=capas(); ni=niveles(); R=cargas(mt,cp,ni)
    for c in ORDEN:
        L=[r for r in R if r[1]==c]
        if modo=='prueba':
            vis={}
            for x in L: e=M['E'][x[0]]; vis.setdefault((e.get('perf') or e.get('comp') or e.get('bm'),bool(e.get('arc'))),x)
            L=[*{x[0]:x for x in L[:2 if c=='CreateRoofs' else 1]+list(vis.values())+[x for x in L if M['E'][x[0]].get('doors')][:1]}.values()]
        if L: mandar(c,L[0][2],L,av)
    puertas(av); acabar(av,cp,ni); clasificar(av); cajas(av); print('total',len(av['ids']),'errores',len(av['err']),av['err'][:10])
if __name__=='__main__': main(sys.argv[2] if len(sys.argv)>2 else 'revisar')
