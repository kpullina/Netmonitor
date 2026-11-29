"""Read a saved map response matching the inspected APK's network/cell structure."""
import json
from pathlib import Path
from core import validate

def read(path):
    doc=json.loads(Path(path).read_text('utf-8-sig'))
    if not isinstance(doc,dict) or not isinstance(doc.get('networks'),list):
        raise ValueError('Ожидается объект с массивом networks')
    rows=[]
    for i,network in enumerate(doc['networks'],1):
        if not isinstance(network,dict) or not isinstance(network.get('cells'),list):
            raise ValueError(f'Сеть {i}: ожидается массив cells')
        mcc=network.get('mcc');mnc=network.get('mnc')
        if type(mcc)!=int or not 100<=mcc<=999 or type(mnc)!=int or not 0<=mnc<=999:
            raise ValueError(f'Сеть {i}: недопустимый MCC/MNC')
        plmn=network.get('plmnId')
        if isinstance(plmn,str) and plmn.isascii() and plmn.isdigit() and len(plmn) in (5,6) and plmn[:3]==str(mcc) and int(plmn[3:])==mnc:
            mnc_text=plmn[3:]
        elif mnc>=100:
            mnc_text=str(mnc)
        else:
            raise ValueError(f'Сеть {i}: нужен plmnId с исходной длиной MNC')
        for j,cell in enumerate(network['cells'],1):
            try:
                radio={'gsm':'G','umts':'W','wcdma':'W','lte':'L','nr':'N'}[cell['radio'].lower()]
                for k in ('lac','cid','range'):
                    if type(cell[k])!=int: raise ValueError(k)
                for k in ('lat','lon'):
                    if type(cell[k]) not in (float,int): raise ValueError(k)
                rec=validate((radio,str(mcc),mnc_text,cell['lac'],cell['cid'],cell['lat'],cell['lon'],'Сохранённый JSON · '+str(network.get('name') or 'Сеть '+str(i))))
                rows.append(dict(zip(('radio','mcc','mnc','area','cid','lat','lon','description'),rec),
                                 name=Path(path).name,line=j,note=f'JSON: сеть {i}, запись {j}. Происхождение задаёт предоставивший файл.',sha256=''))
            except (KeyError,ValueError,TypeError,AttributeError) as exc:
                raise ValueError(f'Сеть {i}, сота {j}: неверное поле {exc}') from exc
    return rows
