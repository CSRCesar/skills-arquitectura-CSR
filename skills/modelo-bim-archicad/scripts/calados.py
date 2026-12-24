# -*- coding: utf-8 -*-
"""Cinco calados para una envolvente de panel compuesto de aluminio.
Genera calados.json: paneles tipo con sus cortes en metros (origen abajo a la izquierda) y revisa los limites de fabricacion.
Uso: python calados.py   (requiere shapely)"""
import json,math,random
from shapely.geometry import Polygon,LineString,box,Point
from shapely.affinity import scale,rotate,translate
W,H=1.20,3.15            # modulo entre ejes de junta: ancho x un nivel
J=.015                   # junta abierta
AN,AL=W-J,H-J            # panel visto
MARGEN=.05               # orilla ciega minima (la guia de Reynobond pide 32 mm)
ALMA=.02                 # material minimo entre cortes (la guia pide 10 mm)
NIV=10                   # niveles con piel
ABIERTO=.45              # area abierta maxima por panel
util=box(MARGEN,MARGEN,AN-MARGEN,AL-MARGEN)

def arcos():
    a,n=.205,3; paso=(AN-2*.075-a)/(n-1)
    filas=[(.08,1.26),(1.47,.84),(2.44,.60)]
    def arco(x,y,h):
        r=a/2; return Polygon([(x,y),(x+a,y)]+[(x+r+r*math.cos(t*math.pi/14),y+h-r+r*math.sin(t*math.pi/14)) for t in range(15)])
    A=[arco(.075+i*paso,y,h) for y,h in filas for i in range(n)]
    return [A]

def rombos():
    T=[]; mx,my=(AN+J)/4,H/6
    for f in (.36,.46,.55,.63,.70):      # de abajo hacia arriba se abre
        P=[]
        for j in range(-1,14):
            for i in range(-1,10):
                if (i+j)%2: continue
                x,y=i*mx/2-J/2,j*my/2-J/2
                r=Polygon([(x-mx/2*f,y),(x,y-my/2*f),(x+mx/2*f,y),(x,y+my/2*f)]).intersection(util)
                if r.area>.0025: P.append(r)
        T.append(P)
    return T

def franjas():
    T=[]; n,a=9,.064; paso=(AN-2*.075-a)/(n-1)
    for s in (5,11,23,42):
        R=random.Random(s); P=[]; ant=None
        for i in range(n):
            x=.075+i*paso+a/2
            while True:
                y=.075+R.choice([0,0,.15,.30,.45]); C=[]
                while y<AL-.075-.30:
                    l=min(R.choice([.30,.45,.60,.90,1.20,1.35]),AL-.075-y); C.append((y,y+l)); y+=l+R.choice([.12,.12,.30,.45])
                puentes=[c[1] for c in C[:-1]]
                if ant is None or all(abs(p-q)>.2 for p in puentes for q in ant): break   # puentes vecinos no se alinean
            ant=puentes
            P+=[LineString([(x,p+a/2),(x,q-a/2)]).buffer(a/2,quad_segs=6) for p,q in C if q-p>.2]
        T.append(P)
    return T

def ondas():
    T=[]; n=18; paso=(AL-2*.115)/(n-1)
    for k in range(4):                    # la onda da una vuelta completa cada 4 paneles
        P=[]
        for j in range(n):
            y0=.115+j*paso
            for x0,x1 in ((.06,AN/2-.03),(AN/2+.03,AN-.06)):
                m=26; ar=[];ab=[]
                for s in range(m+1):
                    t=s/m; x=x0+(x1-x0)*t; fase=2*math.pi*((k*W+x)/(4*W)-j/n)
                    g=.010+.050*(.5+.5*math.sin(fase))      # semialtura del corte
                    g*=min(1,(1-abs(2*t-1)**4))**.5
                    ar.append((x,y0+g));ab.append((x,y0-g))
                q=Polygon(ar+ab[::-1][1:-1]).buffer(0)
                if q.area>.002: P.append(q)
        T.append(P)
    return T

def follaje():
    def hoja(l,a):
        N=12; f=lambda t:a/2*math.sin(math.pi*t**.85)
        return Polygon([(l*t/N,f(t/N)) for t in range(N+1)]+[(l*t/N,-f(t/N)) for t in range(N-1,0,-1)])
    T=[]
    for s in (3,8,14):
        R=random.Random(s); P=[]
        def mete(q):
            if util.buffer(-.002).contains(q) and all(q.distance(o)>=.022 for o in P): P.append(q); return True
        ramas=[]
        for b in range(5):                # ramas curvas con hojas en pares, como el mezquite
            x,y=(.15+.85*((b*2+s)%5)/4)*AN,.02+b*.62+R.uniform(-.08,.08); d=math.radians(90+(R.uniform(22,42))*(1 if x<AN/2 else -1)*-1); c=R.uniform(-.55,.55)
            for k in range(13):
                x+=.105*math.cos(d);y+=.105*math.sin(d);d+=c*.105
                l=.27-.010*k
                for lado in (1,-1):
                    g=d+lado*math.radians(52)
                    mete(translate(rotate(hoja(l,.082),math.degrees(g),origin=(0,0)),x+.014*math.cos(g),y+.014*math.sin(g)))
        for _ in range(5000):             # hojas sueltas en los claros
            l=R.choice([.24,.19,.14,.10]); q=translate(rotate(hoja(l,l*.34),R.uniform(20,160),origin=(0,0)),R.uniform(0,AN),R.uniform(0,AL)); mete(q)
        T.append(P)
    return T

INFO=[('arcos','Arcos'),('rombos','Rombos'),('franjas','Franjas'),('ondas','Ondas'),('follaje','Follaje')]
def tipo(clave,panel,k):
    """Que panel tipo va en cada lugar. panel = consecutivo en el tramo; k = nivel con piel, contado desde 0."""
    return {'arcos':0,'rombos':min(k//2,4),'franjas':(panel*3+k*2+(panel*k)%3)%4,'ondas':panel%4,'follaje':(panel+k*2)%3}[clave]

if __name__=='__main__':
    S={'modulo':[W,H],'junta':J,'estilos':{}}
    for c,n in INFO:
        T=globals()[c](); d=[]
        for k,P in enumerate(T):
            ab=sum(p.area for p in P)/(AN*AL); alma=min((p.distance(q) for i,p in enumerate(P) for q in P[:i]),default=9)
            mar=min(min(p.bounds[0],p.bounds[1],AN-p.bounds[2],AL-p.bounds[3]) for p in P); per=sum(p.length for p in P)
            assert all(p.geom_type=='Polygon' and p.is_valid for p in P)
            assert ab<=ABIERTO and alma>=ALMA-1e-6 and mar>=MARGEN-1e-6,(n,k,ab,alma,mar)
            print(f'{n:8} tipo {k+1}: {len(P):3} cortes, abierto {ab:5.1%}, alma min {alma*1000:4.0f} mm, orilla {mar*1000:3.0f} mm, corte {per:5.1f} m')
            d.append({'abierto':round(ab,4),'alma':round(alma,4),'orilla':round(mar,4),'corte_m':round(per,1),'cortes':[[[round(x,4),round(y,4)] for x,y in p.exterior.coords[:-1]] for p in P]})
        S['estilos'][c]={'nombre':n,'tipos':d,'colocacion':[[tipo(c,p,l) for p in range(24)] for l in range(NIV)]}
    json.dump(S,open('calados.json','w'))
