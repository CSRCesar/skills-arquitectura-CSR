# -*- coding: utf-8 -*-
"""Crea en Archicad un juego de plumas para imprimir en negro y escala de grises, a partir del juego activo.
Copia el juego activo con otro nombre: no cambia los de la plantilla ni los colores del modelo 3D.
Uso: python planos_grises.py modelo.json ["Nombre del juego"]
Los rangos corresponden a la plantilla en espanol de Archicad 29; en otra plantilla revisar que hace cada pluma antes de usarlo."""
import sys
import crear_modelo as c
def pluma(i,desc):
    """-> (gris 0 a 1, grosor en mm)"""
    d=desc.lower()
    if i==19 or 121<=i<=140 or 'fondo' in d: return 1,0
    if i>=181: return .55,.1
    if 21<=i<=40 or i in(7,8): return 0,.5 if i in(21,27,28,29,30,36) else .35   # cortado estructural
    if 41<=i<=60: return 0,.35                                                    # cortado no estructural
    if 141<=i<=160: return 0,.13                                                  # separaciones entre capas cortadas
    if 101<=i<=120 or 161<=i<=180 or 'trama' in d: return .35,.09                 # tramas
    if 61<=i<=80: return .25,.13                                                  # simbolos y separadores
    if i==4: return .2,.13                                                        # ejes y objetos
    return 0,.18                                                                  # vistos y notas
if __name__=='__main__':
    c.buscar(); N=sys.argv[2] if len(sys.argv)>2 else f'{c.PREF} Impresion en grises'
    act=c.tapir('GetCurrentPenTable')
    P=c.crudo('API.GetPenTableAttributes',{'attributeIds':[{'attributeId':act['attributeId']}]})['result']['attributes'][0]['penTableAttribute']['pens']
    pens=[]
    for q in P:
        q=q['pen']; g,w=pluma(q['index'],q['description'])
        pens.append({'index':q['index'],'color':{'red':g,'green':g,'blue':g},'width':w,'description':q['description']})
    print(c.tapir('CreatePenTables',{'penTableDataArray':[{'name':N,'isActiveForModel':False,'isActiveForLayout':False,'pens':pens}],'overwriteExisting':True}))
