"""Python 3.10+ · Solo lectura sobre una copia local del repositorio."""
import json,sys,re,hashlib,unicodedata,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
def norm(s):
 return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
def read(p):
 if p.suffix.lower()=='.pdf':
  from pypdf import PdfReader
  return '\n'.join((x.extract_text() or '') for x in PdfReader(p).pages)
 if p.suffix.lower()=='.docx':
  with zipfile.ZipFile(p) as z:return ' '.join(ET.fromstring(z.read('word/document.xml')).itertext())
 return p.read_text(encoding='utf-8-sig')
def main(path,session):
 root=Path(path).resolve()
 if not root.is_dir():raise ValueError('Revisá la carpeta de origen')
 db=json.loads(Path(session).read_text(encoding='utf8'))
 if db.get('tipo')=='imperium.respaldo/1':
  encoded=json.dumps(db['data'],ensure_ascii=False,separators=(',',':')).encode()
  if hashlib.sha256(encoded).hexdigest()!=db['sha256']:raise ValueError('Integridad incorrecta')
  db=db['data']
 known=db.setdefault('huellas',{});new=0;omitted=[]
 for p in sorted(root.rglob('*')):
  if not p.is_file() or p.is_symlink() or any(i.startswith('.') for i in p.relative_to(root).parts) or p.suffix.lower() not in ['.md','.txt','.vtt','.srt','.pdf','.docx']:continue
  name=p.relative_to(root).as_posix()
  try:
   sha=hashlib.sha256(p.read_bytes()).hexdigest()
   if known.get(name)==sha:continue
   s=read(p)
   if not s.strip():raise ValueError('Sin texto extraíble')
  except Exception as e:omitted.append([name,str(e)]);continue
  known[name]=sha
  for k,c in db['catalogo'].items():
   match=next((i for i,l in enumerate(s.splitlines()) if any(norm(w) in norm(l) for w in c['terminos'])),None)
   if match is None:continue
   fragment='\n'.join(s.splitlines()[max(0,match-1):match+2])[:1600]
   uid=hashlib.sha256((name+sha+k).encode()).hexdigest()[:24]
   if any(q['id']==uid for q in db['cola']+db['registro']):continue
   db['cola'].append(dict(id=uid,k=k,source=f'{name} · línea extraída {match+1} · SHA256 {sha}',fragment=fragment,value='',tipo='Coincidencia para evaluar',base=c['version'],edits={}))
   new+=1
 out=Path('Centro-detectado.json')
 if out.resolve()==Path(session).resolve():out=Path('Centro-siguiente.json')
 checksum=hashlib.sha256(json.dumps(db,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
 out.write_text(json.dumps(dict(tipo="imperium.respaldo/1",data=db,sha256=checksum),ensure_ascii=False,indent=2),encoding='utf8')
 print(out,new,'coincidencias nuevas. Archivos omitidos:',omitted)
if __name__=='__main__':main(*sys.argv[1:])
