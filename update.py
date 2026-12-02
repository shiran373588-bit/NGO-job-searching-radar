import json,re,datetime as dt, pathlib, urllib.parse as u, urllib.request as req, urllib.robotparser as rp
from html.parser import HTMLParser
ROOT=pathlib.Path(__file__).parent; OUT=ROOT/'docs/jobs.json'
class Links(HTMLParser):
 def __init__(self): super().__init__(); self.links=[]; self.a=None
 def handle_starttag(self,t,attrs):
  if t=='a': self.a=[dict(attrs).get('href',''),'']
 def handle_data(self,d):
  if self.a: self.a[1]+=d+' '
 def handle_endtag(self,t):
  if t=='a' and self.a: self.links.append(self.a); self.a=None
UA='ViennaCareerRadar/1.0'
def fetch(url):
 with req.urlopen(req.Request(url,headers={'User-Agent':UA}),timeout=25) as r: return r.read(2000000).decode('utf-8','replace')
def scan(s):
 url=s['url']; p=u.urlsplit(url); robots=rp.RobotFileParser(); robots.parse(fetch(f'{p.scheme}://{p.netloc}/robots.txt').splitlines())
 if not robots.can_fetch(UA,url): raise RuntimeError('robots.txt disallows access')
 parser=Links(); parser.feed(fetch(url)); rows=[]
 for href,title in parser.links:
  title=' '.join(title.split()); link=u.urljoin(url,href)
  if not re.search(s['pattern'],link,re.I) or not re.search(r'intern|trainee|junior|associate|consultant|research assistant|praktik',title,re.I): continue
  if not 8<len(title)<250 or u.urlsplit(link).scheme!='https': continue
  if s.get('require_vienna') and not re.search(r'vienna|wien|laxenburg',title+' '+link,re.I): continue
  terms=re.findall(r'policy|research|programme|project|communication|public information|partnership|environment|sustainab|governance|external relations|strategic|youth|development',title,re.I)
  rows.append(dict(title=title,org=s['name'],url=link,fit=len(set(x.lower() for x in terms)),reason='标题关键词：'+', '.join(terms) if terms else '需阅读完整公告',status='待核实',deadline='',location='Vienna 来源；具体驻地待核实',first_seen=dt.date.today().isoformat(),source=s['name']))
 return rows

def main():
 old=json.loads(OUT.read_text()); jobs={j['url']:j for j in old['jobs']}; reports=[]; now=dt.datetime.now(dt.timezone.utc).isoformat()
 for s in json.loads((ROOT/'sources.json').read_text()):
  try:
   rows=scan(s)
   for j in rows:
    prev=jobs.get(j['url'],{}); jobs[j['url']]={**j,**prev,'last_seen':now}
   reports.append({'name':s['name'],'state':'读取成功；零结果不代表无岗位','count':len(rows)})
  except Exception as e: reports.append({'name':s['name'],'state':'未完成：'+str(e)[:160],'count':0})
 OUT.write_text(json.dumps({'updated':now,'jobs':list(jobs.values()),'reports':reports},ensure_ascii=False,indent=2))
if __name__=='__main__': main()
