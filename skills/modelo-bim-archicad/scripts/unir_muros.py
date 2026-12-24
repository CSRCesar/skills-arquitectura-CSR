# -*- coding: utf-8 -*-
"""Calcula como mover los extremos de los muros para que sus ejes se toquen y Archicad los una.
plan(muros) -> (cambios, sin_union). Metros. Cada muro: dict id,lay,a,b,arc(angulo central, + = antihorario),th,z,h.
Solo mueve extremos a lo largo del propio eje del muro: no cambia posicion, espesor ni curvatura."""
import math,json,sys
# solo se unen entre si los muros cuyas capas comparten numero; ajustar a las capas del proyecto
GRUPO={'muros':1,'nucleo':1,'pretiles':2,'contencion':3}
HOLGURA=.06
def circ(w):
    a,b,t=w['a'],w['b'],w['arc']
    c=math.dist(a,b); r=c/2/math.sin(abs(t)/2); h=r*math.cos(abs(t)/2); s=1 if t>0 else -1
    ux,uy=(b[0]-a[0])/c,(b[1]-a[1])/c
    return ((a[0]+b[0])/2-uy*h*s,(a[1]+b[1])/2+ux*h*s,r)
def recto(w): return abs(w.get('arc') or 0)<1e-6
def cortes(w,f):
    """puntos donde se cruzan las lineas portadoras (recta o circulo completo)"""
    if recto(w) and recto(f):
        x1,y1=w['a'];x2,y2=w['b'];x3,y3=f['a'];x4,y4=f['b']
        dx,dy,ex,ey=x2-x1,y2-y1,x4-x3,y4-y3; D=dx*ey-dy*ex
        if abs(D)<.05*math.hypot(dx,dy)*math.hypot(ex,ey): return []
        t=((x3-x1)*ey-(y3-y1)*ex)/D; return [(x1+t*dx,y1+t*dy)]
    if not recto(w) and not recto(f):
        x0,y0,r0=circ(w);x1,y1,r1=circ(f);d=math.hypot(x1-x0,y1-y0)
        if d<.05 or d>r0+r1 or d<abs(r0-r1): return []
        a=(r0*r0-r1*r1+d*d)/2/d;h=math.sqrt(max(0,r0*r0-a*a));mx,my=x0+a*(x1-x0)/d,y0+a*(y1-y0)/d
        return [(mx+s*h*(y1-y0)/d,my-s*h*(x1-x0)/d) for s in(1,-1)]
    L,C=(w,f) if recto(w) else (f,w); cx,cy,r=circ(C);x1,y1=L['a'];l=math.dist(L['a'],L['b']);ux,uy=(L['b'][0]-x1)/l,(L['b'][1]-y1)/l
    p=(cx-x1)*ux+(cy-y1)*uy;d2=r*r-((x1+p*ux-cx)**2+(y1+p*uy-cy)**2)
    return [] if d2<0 else [(x1+(p+s*math.sqrt(d2))*ux,y1+(p+s*math.sqrt(d2))*uy) for s in(1,-1)]
def tang(w,p):
    if recto(w): l=math.dist(w['a'],w['b']); return ((w['b'][0]-w['a'][0])/l,(w['b'][1]-w['a'][1])/l)
    cx,cy,r=circ(w);s=1 if w['arc']>0 else -1; return (-(p[1]-cy)/r*s,(p[0]-cx)/r*s)
def largo(w): return math.dist(w['a'],w['b']) if recto(w) else circ(w)[2]*abs(w['arc'])
def pos(w,p):
    """distancia con signo desde a, a lo largo del eje"""
    if recto(w): t=tang(w,p); return (p[0]-w['a'][0])*t[0]+(p[1]-w['a'][1])*t[1]
    cx,cy,r=circ(w);s=1 if w['arc']>0 else -1
    A=s*(math.atan2(p[1]-cy,p[0]-cx)-math.atan2(w['a'][1]-cy,w['a'][0]-cx)); T=abs(w['arc']); A=(A+(2*math.pi-T)/2)%(2*math.pi)-(2*math.pi-T)/2
    return A*r
def plan(M):
    M=[w for w in M if w['lay'] in GRUPO and math.dist(w['a'],w['b'])>1e-4]; C=[];sin=[]
    for i,w in enumerate(M):
        Lw=largo(w); n0=len(C)
        for k in 'ab':
            P=w[k];best=None;cerca=None
            for f in M:
                if f is w or GRUPO[f['lay']]!=GRUPO[w['lay']] or min(w['z']+w['h'],f['z']+f['h'])-max(w['z'],f['z'])<.05: continue
                if max(min(f['a'][0],f['b'][0])-P[0],P[0]-max(f['a'][0],f['b'][0]),min(f['a'][1],f['b'][1])-P[1],P[1]-max(f['a'][1],f['b'][1]))>(1 if recto(f) else 9): continue
                for X in cortes(w,f):
                    t1,t2=tang(w,X),tang(f,X);sn=abs(t1[0]*t2[1]-t1[1]*t2[0])
                    if sn<.17: continue
                    s=pos(w,X)-(0 if k=='a' else Lw); q=pos(f,X);Lf=largo(f)
                    if abs(s)<=f['th']/2/sn+w['th']/2*math.sqrt(1-sn*sn)/sn+HOLGURA and -w['th']/2/sn-HOLGURA<=q<=Lf+w['th']/2/sn+HOLGURA and abs(s)<max(.6*Lw,.1):
                        # prefiere el muro cuyo cuerpo realmente recibe el extremo
                        if best is None or abs(s)<best[0]: best=(abs(s),s,X,f)
                # colineales
                if recto(w) and recto(f):
                    u=tang(w,P);v=tang(f,P)
                    if abs(u[0]*v[1]-u[1]*v[0])<.02:
                        for kk in 'ab':
                            d=math.dist(P,f[kk])
                            if d<.35 and (cerca is None or d<cerca[0]): cerca=(d,f,kk)
            if best: 
                if best[0]>.0005: C.append(dict(id=w['id'],i=w.get('i'),ext=k,de=list(P),a=[round(c,5) for c in best[2]],mueve=round(best[1],4),con=best[3]['id']))
            elif cerca:
                d,f,kk=cerca;u=tang(w,P);v=(f[kk][0]-P[0],f[kk][1]-P[1]);lat=abs(u[0]*v[1]-u[1]*v[0]);s=v[0]*u[0]+v[1]*u[1]
                fuera=s>0 if k=='b' else s<0
                if lat<.01 and .0005<d<.12: C.append(dict(id=w['id'],i=w.get('i'),ext=k,de=list(P),a=[round((P[0]+f[kk][0])/2,5),round((P[1]+f[kk][1])/2,5)],mueve=round(s/2,4),con=f['id'],colineal=True))
                elif d>.0005: sin.append(dict(id=w['id'],ext=k,p=list(P),con=f['id'],motivo='paralelo desfasado %.3f, separacion %.3f'%(lat,s)))
            else: sin.append(dict(id=w['id'],ext=k,p=list(P),motivo='extremo libre'))
        # si los dos extremos irian al mismo punto (muro muy corto), solo se mueve el que esta mas cerca
        if len(C)-n0==2 and (C[-1]['con']==C[-2]['con'] and math.dist(C[-1]['a'],C[-2]['a'])<.3*Lw): C.remove(max(C[-2:],key=lambda c:abs(c['mueve'])))
    return C,sin
if __name__=='__main__':
    E=json.load(open(sys.argv[1],encoding='utf-8'))['E']
    M=[dict(e,i=i) for i,e in enumerate(E) if e['t']=='wall']
    C,S=plan(M); print(len(C),'extremos por mover;',len(S),'sin union')
