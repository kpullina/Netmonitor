from loguru import logger
logger.disable('androguard')
from androguard.core.dex import DEX
import zipfile
from pathlib import Path
names={'ol5','u5e','ul5','bl5','qf4','dh6','sq3','n66','y44','okhttp3/Request$Builder','nq3','tq3','e64','tf1','bm1','hq3','ga7','sq7','o66','sm0','lp','jp','hp','fp','uh5','ti1','rj0','uq7','um0','q66','pn0','a54','tj8','ce'}
z=zipfile.ZipFile('upload/netmonitor-1-28-14.apk')
for name in ['classes.dex','classes2.dex','classes3.dex']:
 d=DEX(z.read(name))
 for c in d.get_classes():
  short=c.get_name()[1:-1]
  if short not in names:continue
  with open('evidence/'+short.replace('/', '_')+'.dalvik.txt','w') as f:
   print(name,c.get_name(),file=f)
   for m in c.get_methods():
    print('\nMETHOD',m.get_name(),m.get_descriptor(),file=f)
    for off,ins in m.get_instructions_idx():print(f'{off:04x}: {ins.get_name()} {ins.get_output()}',file=f)
  print(short,flush=True)
