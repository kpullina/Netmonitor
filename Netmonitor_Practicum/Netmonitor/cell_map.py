"""Build a self-contained local map from the current SQLite selection."""
from pathlib import Path
import json
import webbrowser

ROOT = Path(__file__).resolve().parent
BUNDLE_HASH = '1ff06511eff25456ef2f322b3fc5311cc2c7af54b64cd4bd41a6e7ee191f7c31'
DOCUMENT = 'Постановление 20АП-6391/17, дело А62-3867/2017. Координаты станции по проверке 2017 года.'

def address_lookup():
    return json.loads((ROOT/'data/address_points.json').read_text('utf-8'))

def position(row, addresses):
    if row['lat'] is not None and row['lon'] is not None:
        return [row['lat'], row['lon'], 'file', row['note']]
    if row['sha256'] == BUNDLE_HASH and row['description'] in addresses:
        lat, lon, obj, address = addresses[row['description']]
        return [lat, lon, 'address', f'Адрес в OpenStreetMap: {address} · {obj}']
    return None

def matches(directory, key):
    radio,mcc,mnc,area,cid=key
    return directory.db.execute("""
        SELECT cells.*, sources.sha256,sources.name,sources.note FROM cells
        JOIN sources ON sources.id=cells.source_id
        WHERE radio=? AND mcc=? AND mnc=? AND area=? AND cid=?
        ORDER BY cells.id""",(radio,mcc,mnc,area,cid)).fetchall()

def render(directory, target, filters=('', '', ''), selected=None):
    addresses = address_lookup()
    rows = directory.search(*filters,limit=-1) if selected is None else selected
    cells = []
    for r in rows:
        pos = position(r, addresses)
        if pos is None and r['radio']!='?':
            key=tuple(r[k] for k in ('radio','mcc','mnc','area','cid'))
            candidates=[]
            for source in matches(directory,key):
                candidate=position(source,addresses)
                if candidate:candidates.append(candidate)
            if candidates and len({tuple(c[:2]) for c in candidates})==1:
                pos=list(candidates[0])
                pos[3]='Совпадение по типу сети, MCC, MNC, зоне и Cell ID. '+pos[3]
        if pos:
            cells.append([*pos, r['mcc'], r['mnc'], r['area'], r['cid'], r['radio'],
                          r['description'], r['name'], r['line']])
    def read(p): return (ROOT/p).read_text('utf-8')
    html=read('map/template.html')
    assets={'leaflet_css':read('map/leaflet.css'), 'leaflet_js':read('map/leaflet.js'),
            'streets':read('data/streets.json'), 'count':str(len(rows)),
            'cells':json.dumps(cells,ensure_ascii=False).replace('<',r'\u003c')}
    import re
    html=re.sub(r'@@(\w+)@@',lambda m:assets[m[1]],html)
    Path(target).write_text(html,encoding='utf-8')
    return len(cells)

def show(directory, filters):
    target = ROOT/'current_map.html'
    render(directory,target,filters)
    if not webbrowser.open(target.as_uri()):
        raise OSError(f'Откройте файл в браузере: {target}')
