"""Read a single versioned conversation as JSON on stdout. Python 3.10+."""
from pathlib import Path
import argparse,json,hashlib,sys
def main():
 parser=argparse.ArgumentParser()
 parser.add_argument('id')
 parser.add_argument('--preview',action='store_true')
 parser.add_argument('--out',type=Path)
 args=parser.parse_args()
 root=Path(__file__).resolve().parents[1]
 index=json.loads((root/'index.json').read_bytes())
 item=index['conversations'].get(args.id)
 if not item:sys.exit('Identificador desconocido')
 approved=item['status']=='aprobado'
 if not approved and not args.preview:sys.exit('En revisión. Usa --preview solo para pruebas.')
 rel='conversations/'+('approved' if approved else 'drafts')+'/'+args.id+'.json'
 if rel!=item['path'] or not args.id.replace('-','').isalnum():sys.exit('Ruta inválida')
 raw=(root/rel).read_bytes()
 if hashlib.sha256(raw).hexdigest()!=item['sha256']:sys.exit('Huella incorrecta')
 d=json.loads(raw)
 if (d['conversacion_id']!=args.id or d['editorial']['estado']!=item['status'] or
     d['version']!=item['version'] or d['contrato']!='imperium.puente/0.1' or
     d['formato']!='imperium.conversacion/1.0' or (approved and any(n['editorial']['estado']!='aprobado' for n in d['nodos'].values()))):
  sys.exit('Contrato o estado editorial incompatible')
 if args.out:
  if root in args.out.resolve().parents:sys.exit('El destino debe estar fuera del repositorio de contenido')
  args.out.parent.mkdir(parents=True,exist_ok=True)
  tmp=args.out.with_suffix('.tmp')
  with tmp.open('xb') as out:out.write(raw)
  tmp.replace(args.out)
 else:sys.stdout.buffer.write(raw)
if __name__=='__main__':main()
