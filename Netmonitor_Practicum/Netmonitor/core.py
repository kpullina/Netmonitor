"""Offline cell directory. Only standard-library modules; no network calls."""
import csv
import hashlib
import io
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

FIELDS = ['radio', 'mcc', 'mnc', 'area', 'cid', 'lat', 'lon', 'description']

def integer(value):
    s = str(value).strip()
    return int(s, 16 if s.lower().startswith('0x') else 10)

def validate(row):
    radio, mcc, mnc, area, cid, lat, lon, description = row
    if not re.fullmatch(r'\d{3}', mcc) or not re.fullmatch(r'\d{2,3}', mnc):
        raise ValueError('MCC: 3 цифры; MNC: 2 или 3 цифры')
    area, cid = integer(area), integer(cid)
    if not 0 <= area <= 0xFFFFFF or not 0 <= cid <= 0xFFFFFFFFF:
        raise ValueError('Идентификатор вне диапазона')
    if radio not in ('G', 'W', 'L', 'N', '?'):
        raise ValueError('Тип сети: G, W, L, N или ?')
    if radio in ('G', 'W', 'L') and area > 65535:
        raise ValueError('LAC/TAC превышает 16 бит')
    if radio == 'G' and cid > 65535 or radio == 'L' and cid > 0xFFFFFFF:
        raise ValueError('Cell ID вне диапазона типа сети')
    if bool(str(lat).strip()) != bool(str(lon).strip()):
        raise ValueError('Нужны обе координаты или ни одной')
    if str(lat).strip():
        lat, lon = float(lat), float(lon)
        if not -90 <= lat <= 90 or not -180 <= lon <= 180:
            raise ValueError('Неверные координаты')
        if lat == lon == 0:
            lat = lon = None  # CLF placeholder, not an observed location
    else:
        lat = lon = None
    return (radio, mcc, mnc, area, cid, lat, lon, description.strip())

def parse(data):
    try:
        text = data.decode('utf-8-sig')
    except UnicodeDecodeError:
        text = data.decode('cp1251')
    lines = text.splitlines()
    first = next((x for x in lines if x.strip()), '')
    mode = 'csv' if first.lower().startswith('radio;') else 'v3' if 'exchange format v3' in first.lower() else 'v2'
    records = []
    for number, raw in enumerate(lines, 1):
        if not raw.strip() or raw.startswith('//') or (mode == 'csv' and raw == first):
            continue
        try:
            if mode == 'v2':
                m = re.fullmatch(r'([0-9a-fA-F]{4})([0-9a-fA-F]{4})(\d{3})(\d{2,3})\s+(.+)', raw)
                if not m:
                    raise ValueError('Ожидается CLF v2: CID(4 hex) LAC(4 hex) MCC MNC пробел описание')
                cid, area, mcc, mnc, desc = m.groups()
                row = ('?', mcc, mnc, str(int(area, 16)), str(int(cid, 16)), '', '', desc)
            else:
                cols = next(csv.reader([raw], delimiter=';'))
                if mode == 'v3':
                    if len(cols) != 9:
                        raise ValueError('CLF v3 должен содержать 9 полей')
                    plmn, cid, area, rnc, lat, lon, rating, desc, rfu = cols
                    row = ('?', plmn[:3], plmn[3:], area, cid, lat, lon, desc)
                else:
                    if len(cols) != 8:
                        raise ValueError('CSV должен содержать 8 полей')
                    row = cols
            records.append((*validate(row), number, raw))
        except (ValueError, csv.Error) as exc:
            raise ValueError(f'Строка {number}: {exc}') from exc
    if not records:
        raise ValueError('Файл не содержит записей')
    return records

class Directory:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.row_factory = sqlite3.Row
        self.db.create_function('CASEFOLD', 1, lambda s: (s or '').casefold())
        self.db.executescript('''
        PRAGMA foreign_keys=ON;
        CREATE TABLE IF NOT EXISTS sources(id INTEGER PRIMARY KEY, name TEXT, sha256 TEXT UNIQUE, imported TEXT, note TEXT);
        CREATE TABLE IF NOT EXISTS cells(id INTEGER PRIMARY KEY, source_id INTEGER REFERENCES sources(id),
          radio TEXT, mcc TEXT, mnc TEXT, area INTEGER, cid INTEGER, lat REAL, lon REAL, description TEXT,
          line INTEGER, raw TEXT);
        CREATE INDEX IF NOT EXISTS cell_lookup ON cells(mcc,mnc,area,cid);
        ''')

    def import_file(self, path, note='Пользовательский файл; актуальность не проверена'):
        path = Path(path)
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if self.db.execute('SELECT 1 FROM sources WHERE sha256=?', (digest,)).fetchone():
            return 0
        records = parse(data)  # validate all before modifying database
        with self.db:
            source = self.db.execute('INSERT INTO sources(name,sha256,imported,note) VALUES(?,?,?,?)',
                (path.name, digest, datetime.now(timezone.utc).isoformat(), note)).lastrowid
            self.db.executemany('INSERT INTO cells(source_id,radio,mcc,mnc,area,cid,lat,lon,description,line,raw) VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                [(source, *r) for r in records])
        return len(records)

    def search(self, query='', mcc='', mnc='', limit=500, offset=0):
        where, args = self._filter(query, mcc, mnc)
        return self.db.execute('SELECT cells.*,sources.name,sources.note,sources.sha256 FROM cells JOIN sources ON sources.id=cells.source_id'+where+' ORDER BY cells.id LIMIT ? OFFSET ?',
            (*args, limit, offset)).fetchall()

    def _filter(self, query, mcc, mnc):
        clauses, args = [], []
        if query.strip():
            clauses.append("(instr(CASEFOLD(description),?)>0 OR CAST(area AS TEXT)=? OR CAST(cid AS TEXT)=?)")
            args.extend((query.strip().casefold(), query.strip(), query.strip()))
        for key, value in [('mcc', mcc), ('mnc', mnc)]:
            if value.strip():
                clauses.append(key+'=?');args.append(value.strip())
        return (' WHERE '+' AND '.join(clauses) if clauses else ''), args

    def count(self, query='', mcc='', mnc=''):
        where, args = self._filter(query,mcc,mnc)
        return self.db.execute('SELECT count(*) FROM cells'+where,args).fetchone()[0]

    def export(self, path, query='', mcc='', mnc=''):
        rows = self.search(query,mcc,mnc,limit=-1)
        with open(path,'w',encoding='utf-8-sig',newline='') as f:
            out=csv.writer(f,delimiter=';');out.writerow(FIELDS)
            out.writerows([[r[k] if r[k] is not None else '' for k in FIELDS] for r in rows])
        return len(rows)
