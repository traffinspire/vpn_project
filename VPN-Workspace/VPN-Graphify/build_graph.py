"""Rebuild the VPN knowledge graph with Graphify. Offline, no external model."""
from pathlib import Path
import re, json, os, hashlib,base64
from graphify.extract import extract,extract_markdown
from graphify.build import build_from_json
from graphify.cluster import cluster,score_all
from graphify.analyze import god_nodes,surprising_connections,suggest_questions
from graphify.report import generate
from graphify.export import to_json,to_html
os.chdir(Path(__file__).resolve().parent)
out=Path('graphify-out');out.mkdir(exist_ok=True)
P=Path('docs'); plan=P/'plan.json'; raw=plan.read_text(encoding='utf8')
tasks=json.loads(raw)['items']
names='Graphify|Outline|Capacitor|Android|iPhone|Windows|Shadowsocks|ZoogVPN|nthLink|Python|FastAPI|PostgreSQL|Management API|GitHub|Git|Codex|Antigravity|Dot|n8n|Langfuse|Grafana|Prometheus|DNS|IPv6|VPS|APK|Google Play|Apple|D-U-N-S|PWA|Split Tunneling|Multi-Path|Multi-Hop|Sentry|pytest|CI|Gitleaks|OTP|LLM|OpenAPI|Kotlin|TypeScript|Xray-core|Docker|ChatGPT|WireGuard|Flet|Telegram|iOS|Ruff|GitHub Actions|B2B|White Label|RevShare|Россия|Казахстан|Турция|Узбекистан'.split('|')
md=sorted(P.rglob('*.md'));py=sorted(P.rglob('*.py'))
ex=extract([f.resolve() for f in py],root=Path.cwd(),parallel=False)
nodes,edges=ex['nodes'],ex['edges']
def edge(a,b,r,f,l,inf=False):
 edges.append(dict(source=a,target=b,relation=r,source_file=str(f),source_location=f'L{l}',confidence='INFERRED' if inf else 'EXTRACTED',confidence_score=0.8 if inf else 1.0,weight=1))
seen={}
def terms(text,src,f,l):
 for i,name in enumerate(names):
  hit=re.search(r'(?<!\w)'+re.escape(name)+r'(?!\w)',text,re.I)
  if not hit:continue
  line=l+text[:hit.start()].count('\n');key='concept_'+str(i)
  if name not in seen:
   seen[name]=key;nodes.append(dict(id=key,label=name,file_type='document',node_kind='concept',source_file=str(f),source_location=f'L{line}'))
  edge(src,key,'mentions',f,line)
for file in md:
 part=extract_markdown(file);nodes.extend(part['nodes']);edges.extend(part['edges'])
 lines=file.read_text(encoding='utf8').splitlines()
 sect=[n for n in part['nodes'] if n.get('node_kind')!='page'] or part['nodes']
 for n,s in enumerate(sect):
  start=int(s['source_location'][1:]);end=int(sect[n+1]['source_location'][1:]) if n+1<len(sect) else len(lines)+1
  terms('\n'.join(lines[start-1:end-1]),s['id'],file,start)
def tid(i):return f'task_{i:02}'
for t in tasks:
 i=t['id'];key=tid(i);l=raw[:raw.index('"id": '+str(i)+',')].count('\n')+1
 nodes.append(dict(id=key,label=f"{i:02} · {t['title']}",file_type='document',node_kind='task',source_file=str(plan),source_location=f'L{l}',description=t['action']+' '+t['test'],optional=t['optional'],done=t['done']))
 for j in t['requires']:edge(tid(j),key,'precedes',plan,l)
 for label in ('tools','action','test'):
  begin=raw[:raw.index('"'+label+'": '+json.dumps(t[label],ensure_ascii=False))].count('\n')+1
  terms(t[label],key,plan,begin)
for f,t in [('Graphify.md',2),('VPN-Brief.md',1),('DOT.md',1),('AI-Engineering.md',2),('Decisions.md',23),('README.md',2),('AGENTS.md',2),('STATUS.md',2),('ACCESS-002.md',8),('access.py',8),('test_access.py',13)]:
 for n in list(nodes):
  if n['label']==f:edge(tid(t),n['id'],'related_material',n['source_file'],1,True)
for name,t in [('Dot',1),('n8n',19),('Langfuse',22),('GitHub Actions',13),('Shadowsocks',6),('Outline',4),('ZoogVPN',11),('nthLink',4),('Google Play',20),('Apple',20),('Antigravity',2),('Казахстан',23),('Турция',23),('Узбекистан',23),('ChatGPT',2)]:
 if name in seen and not any(a['source']==tid(t) and a['target']==seen[name] for a in edges):edge(tid(t),seen[name],'related_topic',plan,next(n['source_location'][1:] for n in nodes if n['id']==tid(t)),True)
G=build_from_json(ex,root=Path.cwd(),directed=True)
assert all(G.has_edge(tid(j),tid(t['id'])) for t in tasks for j in t['requires'])
C=cluster(G);labels={}
for k,members in C.items():
 top=sorted(members,key=lambda u: (G.nodes[u].get('node_kind')=='concept',G.degree(u)),reverse=True)
 labels[k]=' · '.join(G.nodes[x]['label'][:26] for x in top[:2])
print(len(G),len(G.edges),labels)
assert to_json(G,C,str(out/'graph.json'),community_labels=labels)
to_html(G,C,str(out/'graph.html'),community_labels=labels)
report=generate(G,C,score_all(G,C),labels,god_nodes(G),surprising_connections(G,C),{'total_files':len(py)+len(md)+1,'total_words':sum(len(f.read_text(encoding='utf8').split()) for f in [*md,*py,plan])},{'input':0,'output':0},'VPN',suggest_questions(G,C,labels))
(out/'GRAPH_REPORT.md').write_text(report,encoding='utf8')
html=(out/'graph.html').read_text(encoding='utf8')
js=Path('vendor/vis-network.min.js').read_bytes()
assert base64.b64encode(hashlib.sha384(js).digest()).decode() in html
html=re.sub(r'<script src="https://unpkg.com/vis-network[^>]+></script>',lambda m:'<script>'+js.decode().replace('</script','<\\/script')+'</script>',html)
html=html.replace('<title>graphify - graphify-out/graph.html</title>','<title>VPN · Graphify</title>')
for a,b in [('>Light<','>Светлая<'),('>Dark<','>Тёмная<'),('>System<','>Система<'),('Search nodes...','Поиск · Outline, Dot, 18…'),('Node Info','Карточка узла'),('Click a node to inspect it','Выбери узел или найди его по названию. Колесо мыши меняет масштаб.'),('>Communities<','>Группы<'),('>Select All<','>Все группы<'),('Community: ','Группа · '),('Source: ','Источник · '),('Neighbors (','Связи ('),(' nodes &middot;', ' узлов &middot;'),(' edges &middot;', ' связей &middot;'),(' communities</div>', ' групп</div>')]:
 html=html.replace(a,b)
html=html.replace('<div id="sidebar">','<div id="sidebar"><div style="padding:12px 14px;font-weight:bold;color:var(--text)">VPN / Graphify · 01</div>')
(out/'graph.html').write_text(html,encoding='utf8')
