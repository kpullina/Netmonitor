from loguru import logger
logger.disable('androguard')
from androguard.core.dex import DEX
import zipfile,sys
z=zipfile.ZipFile('upload/netmonitor-1-28-14.apk')
need=sys.argv[1:]
for name in ['classes.dex','classes2.dex','classes3.dex']:
 d=DEX(z.read(name))
 for c in d.get_classes():
  if '/' in c.get_name()[1:]:continue
  for m in c.get_methods():
   if not m.get_code():continue
   instructions=list(m.get_instructions())
   hits=[i.get_output() for i in instructions if any(s in i.get_output() for s in need)]
   if hits:
    print(name,c.get_name(),m.get_name(),m.get_descriptor(),flush=True)
    for h in hits:print(' ',h,flush=True)
