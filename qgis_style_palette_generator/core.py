# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Open Tool contributors
import re,math
from xml.etree import ElementTree as ET

def color(value):
    if not re.fullmatch(r'#[0-9A-Fa-f]{6}',value):raise ValueError('Colors must use #RRGGBB notation.')
    return tuple(int(value[i:i+2],16) for i in [1,3,5])

def qml(values,field,start='#2563eb',end='#f59e0b'):
    if not field or not isinstance(values,list) or not values:raise ValueError('A field name and a nonempty JSON array of category values are required.')
    if any(not isinstance(v,(str,int,float)) or isinstance(v,bool) for v in values):raise ValueError('Categories must be strings or finite numbers.')
    if any(isinstance(v,(int,float)) and not math.isfinite(v) for v in values):raise ValueError('Numeric categories must be finite.')
    if len({str(v) for v in values})!=len(values):raise ValueError('Category labels must be unique.')
    first=color(start);last=color(end);root=ET.Element('qgis',version='3.22',styleCategories='Symbology')
    renderer=ET.SubElement(root,'renderer-v2',type='categorizedSymbol',attr=field,symbollevels='0',enableorderby='0');categories=ET.SubElement(renderer,'categories');symbols=ET.SubElement(renderer,'symbols')
    for index,value in enumerate(values):
        ratio=index/(len(values)-1) if len(values)>1 else 0;rgb=[round(a+(b-a)*ratio) for a,b in zip(first,last)]
        ET.SubElement(categories,'category',value=str(value),label=str(value),symbol=str(index),render='true')
        symbol=ET.SubElement(symbols,'symbol',type='marker',name=str(index),alpha='1',clip_to_extent='1');layer=ET.SubElement(symbol,'layer',{'class':'SimpleMarker','enabled':'1','pass':'0','locked':'0'})
        for key,item in {'name':'circle','color':','.join(map(str,rgb))+',255','outline_color':'255,255,255,255','outline_width':'0.2','size':'3'}.items():ET.SubElement(layer,'prop',k=key,v=item)
    return ET.tostring(root,encoding='unicode')+'\n'
