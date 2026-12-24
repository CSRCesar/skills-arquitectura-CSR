# -*- coding: utf-8 -*-
"""Corta muros, cristales y canceles en la cara de las columnas que atraviesan.
plan(muros, columnas) -> lista de {id,i,columnas,quita:[(s0,s1)],piezas:[{a,b,arc,s0,s1}],puertas_en_conflicto}
Metros. muro: id,a,b,arc,th,z,h y doors=[{o: centro desde a, w}] ; columna: id,x,y,w,z,h. s = distancia sobre el eje desde a.
Para muros cortina usar cortar_linea(puntos, cajas). Solo matematicas, sin librerias externas."""
import math
N=2000; MIN_AREA=.002; MIN_PIEZA=.05
def _circ(w):
    a,b,t=w['a'],w['b'],w['arc'];c=math.dist(a,b);r=c/2/math.sin(abs(t)/2);h=r*math.cos(abs(t)/2);s=1 if t>0 else -1
    ux,uy=(b[0]-a[0])/c,(b[1]-a[1])/c;return (a[0]+b[0])/2-uy*h*s,(a[1]+b[1])/2+ux*h*s,r
def _eje(w):
    if abs(w.get('arc') or 0)<1e-6:
        L=math.dist(w['a'],w['b']);u=((w['b'][0]-w['a'][0])/L,(w['b'][1]-w['a'][1])/L);return L,lambda s:(w['a'][0]+u[0]*s,w['a'][1]+u[1]*s),lambda s:u
    cx,cy,r=_circ(w);g=1 if w['arc']>0 else -1;A=math.atan2(w['a'][1]-cy,w['a'][0]-cx)
    return r*abs(w['arc']),lambda s:(cx+r*math.cos(A+g*s/r),cy+r*math.sin(A+g*s/r)),lambda s:(-g*math.sin(A+g*s/r),g*math.cos(A+g*s/r))
def _toca(w,c):
    """tramo [s0,s1] del eje cuyo cuerpo pisa la columna, area pisada, y tramo donde el eje mismo esta dentro"""
    L,p,t=_eje(w);h=c['w']/2;ds=L/N;K=9;area=0;cu=[];ej=[]
    x0,x1,y0,y1=c['x']-h,c['x']+h,c['y']-h,c['y']+h
    for i in range(N):
        s=(i+.5)*ds;q=p(s)
        if abs(q[0]-c['x'])>h+w['th'] or abs(q[1]-c['y'])>h+w['th']: continue
        u=t(s);n=0
        for k in range(K):
            d=((k+.5)/K-.5)*w['th'];X,Y=q[0]-u[1]*d,q[1]+u[0]*d
            n+=x0<X<x1 and y0<Y<y1
        if n: area+=n/K*w['th']*ds;cu.append(s)
        if x0-1e-6<=q[0]<=x1+1e-6 and y0-1e-6<=q[1]<=y1+1e-6: ej.append(s)
    f=lambda v:(max(0,v[0]-ds/2),min(L,v[-1]+ds/2)) if v else None
    return f(cu),area,f(ej)
def plan(M,cols):
    R=[]
    for w in M:
        if math.dist(w['a'],w['b'])<.01: continue
        L,p,_=_eje(w);Q=[];C=[];ax=[]
        for c in cols:
            if min(w['z']+w['h'],c['z']+c['h'])-max(w['z'],c['z'])<.05: continue
            r=c['w']/2*1.5+w['th']+L
            if math.dist(w['a'],(c['x'],c['y']))>r+1 : continue
            cu,area,ej=_toca(w,c)
            if area<MIN_AREA: continue
            Q.append(ej or cu);C.append(c['id']);ax.append(bool(ej))
        if not Q: continue
        Q2=sorted(Q);piezas=[];s=0
        for q in Q2:
            if q[0]-s>=MIN_PIEZA: piezas.append((s,q[0]))
            s=max(s,q[1])
        if L-s>=MIN_PIEZA: piezas.append((s,L))
        D=[k for k,d in enumerate(w.get('doors') or []) if not any(a-.01<=d['o']-d['w']/2 and d['o']+d['w']/2<=b+.01 for a,b in piezas)]
        R.append(dict(id=w['id'],i=w.get('i'),columnas=C,eje_dentro=ax,quita=[[round(x,4) for x in q] for q in Q2],puertas_en_conflicto=D,
          piezas=[dict(a=[round(v,5) for v in p(a)],b=[round(v,5) for v in p(b)],arc=(w.get('arc') or 0)*(b-a)/L,s0=round(a,4),s1=round(b,4)) for a,b in piezas]))
    return R
def cortar_linea(P,cajas):
    """polilinea (muro cortina) menos cajas (x0,y0,x1,y1): lista de polilineas"""
    out=[];cur=[tuple(P[0])]
    dentro=lambda q:any(x0<q[0]<x1 and y0<q[1]<y1 for x0,y0,x1,y1 in cajas)
    for a,b in zip(P,P[1:]):
        T={0.,1.}
        for x0,y0,x1,y1 in cajas:
            for v,k in((x0,0),(x1,0),(y0,1),(y1,1)):
                d=b[k]-a[k]
                if abs(d)>1e-12 and 0<(v-a[k])/d<1: T.add((v-a[k])/d)
        T=sorted(T);q=lambda t:(a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1]))
        for t0,t1 in zip(T,T[1:]):
            if t1-t0<1e-9: continue
            if dentro(q((t0+t1)/2)):
                if len(cur)>1: out.append(cur)
                cur=[q(t1)]
            else: cur.append(q(t1))
    if len(cur)>1: out.append(cur)
    return [[[round(v,4) for v in x] for x in o] for o in out if sum(math.dist(x,y) for x,y in zip(o,o[1:]))>=MIN_PIEZA]
