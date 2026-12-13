import re,json,unicodedata,subprocess,sys
s=open('audit/index_stripped.html').read()
D=json.loads(re.search(r'const D=(\[.*?\]);\n',s,re.S).group(1))
P=json.loads(subprocess.check_output(['node','-e','const fs=require("fs");eval(fs.readFileSync("site-lupiani/prontos.js","utf8").replace("const PRONTOS","global.PRONTOS"));process.stdout.write(JSON.stringify(PRONTOS))']))
def slug(t):
    t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+','-',t).strip('-')
def cat(st):
    st=st.lower()
    if 'pronto' in st: return 'pronto'
    if 'obra' in st or 'última' in st or 'ultima' in st: return 'obra'
    return 'lanc'
out=[];redir={}
for i,e in enumerate(D):
    r=dict(id=e['id'],cod=f"LUP-{i+1:03d}",slug='empreendimentos/'+slug(e['nome']),nome=e['nome'],tipo=e['tipo'],status=e['status'],cat=cat(e['status']),
      regiao=e.get('regiao'),cidade=e['cidade'],local=e['local'],pitch=e['pitch'],preco=e.get('preco'),dorms=e['dorms'],m2=e['m2'],
      fotos=[f.replace('/','-') for f in e['fotos']],plantas=[f.replace('/','-') for f in e.get('plantas',[])],tipos=e['tipos'],lazer=e['lazer'],fatos=e['fatos'],aviso=e.get('aviso'),fonte='Lançamento (index.html)')
    out.append(r)
for e in P:
    city=e['cidade'].split('·')[-1].strip(); bairro=e['cidade'].split('·')[0].strip()
    r=dict(id=e['id'],cod=e['cod'],slug=f"imoveis/{slug(e.get('sub') or e['tipo'])}-{slug(bairro)}-{slug(city)}-{e['ref']}",nome=e['nome'],tipo=e['tipo'],sub=e.get('sub'),status=e['status'],cat='pronto',
      regiao=e['regiao'],cidade=e['cidade'],local=e['local'],pitch=e['pitch'],preco=e['preco'],dorms=e['dorms'],m2=e['m2'],nfotos=len(e['fotos']),tipos=e['tipos'],lazer=e['lazer'],fatos=e['fatos'],fonte='SIGAVI (prontos.js)')
    out.append(r)
for r in out: redir['#imovel/'+r['id']]='/'+r['slug']+'/'
ids=[r['id'] for r in out]; sl=[r['slug'] for r in out]
assert len(set(ids))==len(ids)==132, (len(ids),len(set(ids)))
assert len(set(sl))==len(sl), 'slug dup'
json.dump(out,open('proto/catalogo.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(redir,open('proto/redirecionamentos.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
print(len(out),Counter(r['cat'] for r in out),Counter(r['regiao'] for r in out))
print('sem preco',[r['nome'] for r in out if not r['preco']])
print(out[0]['slug'],out[-1]['slug'])
