"""Reproduce TMS G2 illustrative January-transition payrolls, December 27, 2026.
Uses official BMF PAP2026 XML locally; no calculation API. Python3 + Java21.
Does NOT calculate final2027 annual tax, benefits, Midijobs or private insurance.
"""
import hashlib,json,subprocess,tempfile,urllib.request,xml.etree.ElementTree as ET
from pathlib import Path
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_DOWN
URL='https://www.bmf-steuerrechner.de/jakarta.faces.resource/daten/xmls/Lohnsteuer2026.xml.xhtml'
EXPECTED='63d8981646d139eba2f4dd990c13b43c4fb3883b402a5a40cddf253aa7aa96b4'
GROSSES=['2530.67','2730.67','3500','3700','9000','9200']
def node(e):
 if e.tag=='EVAL': return e.get('exec')+';'
 if e.tag=='EXECUTE': return e.get('method')+'();'
 if e.tag=='IF':
  a='if ('+e.get('expr')+') {'+''.join(node(c) for c in e.find('THEN'))+'}'
  return a+('else {'+''.join(node(c) for c in e.find('ELSE'))+'}' if e.find('ELSE') is not None else '')
 if e.tag=='COMMENT': return ''
 raise ValueError('Unrecognized XML instruction: '+e.tag)
def java_source(xml):
 r=ET.fromstring(xml);s=['import java.math.BigDecimal;','@SuppressWarnings("deprecation")','class Pap {']
 for e in r.findall('.//INPUT')+r.findall('.//OUTPUT')+r.findall('.//INTERNAL')+r.findall('.//CONSTANT'):
  t=e.get('type');v=e.get('default',e.get('value'))
  if v is None:v='BigDecimal.ZERO' if t=='BigDecimal' else '0'
  s.append(f'{t} {e.get("name")} = {v};')
 for e in r.find('METHODS'):
  if e.tag in ('MAIN','METHOD'):s.append('void '+('run' if e.tag=='MAIN' else e.get('name'))+'() {'+''.join(node(c) for c in e)+'}')
 s.append('public static void main(String[] args) {for(String g:args){Pap p=new Pap();p.LZZ=2;p.RE4=new BigDecimal(g).multiply(new BigDecimal(100));p.STKL=1;p.KVZ=new BigDecimal("2.9");p.PVZ=1;p.run();System.out.println(g+","+p.LSTLZZ+","+p.SOLZLZZ+","+p.VSP);}}}')
 return '\n'.join(s)
def q(x):return x.quantize(D('.01'),rounding=ROUND_HALF_UP)
def payroll(g,year,taxes):
 g=D(g);hc=D('6375' if year==2027 else '5812.50');pc=D('8850' if year==2027 else '8450')
 x={'year':year,'gross':g,'pension':q(min(g,pc)*D('.093')),'unemployment':q(min(g,pc)*D('.013')),'health':q(min(g,hc)*D('.0875')),'care':q(min(g,hc)*D('.027' if year==2027 else '.024')),'wage_tax':taxes[g][0],'solidarity':taxes[g][1]}
 x['net']=g-sum(x[k] for k in ('pension','unemployment','health','care','wage_tax','solidarity'))
 return x
with tempfile.TemporaryDirectory() as td:
 xml=urllib.request.urlopen(URL,timeout=45).read()
 if hashlib.sha256(xml).hexdigest()!=EXPECTED:raise ValueError('Official XML changed; review rather than silently substitute a new algorithm')
 path=Path(td)/'Pap.java';path.write_text(java_source(xml))
 out=subprocess.check_output(['java',str(path),*GROSSES],text=True)
 taxes={};vsp={}
 for line in out.splitlines():
  g,t,s,v=line.split(',');taxes[D(g)]=(D(t)/100,D(s)/100);vsp[D(g)]=D(v)
 rows=[payroll(g,y,taxes) for y in (2026,2027) for g in GROSSES]
 # Independent arithmetic check of the class-I ordinary tax tariff at3500:
 # annual gross42000 - employee allowance1230 - special allowance36 - PAPVSP8463 =32271.
 # Second progressive zone, taxable annual income32271, formula EStG32a2026.
 assert vsp[D(3500)]==D(8463)
 y=(D(32271)-D(17799))/10000
 annual=((D('173.1')*y+D(2397))*y+D('1034.87')).quantize(D(1),rounding=ROUND_DOWN)
 assert annual==4866 and taxes[D(3500)][0]==annual/12
 for r in rows:
  assert r['gross']==r['net']+sum(r[k] for k in ('pension','unemployment','health','care','wage_tax','solidarity'))
 for a,b in [('2530.67','2730.67'),('3500','3700'),('9000','9200')]:
  assert payroll(b,2027,taxes)['net']>payroll(a,2027,taxes)['net']
 assert payroll('9200',2027,taxes)['net']-payroll('9000',2026,taxes)['net']==D('-18.24')
 print(json.dumps({'xml_sha256':EXPECTED,'source':URL,'model':'BMF2026 transition withholding plus separate2027employee contributions; classI childless over23 outsideSaxony statutoryKVZ2.9','rows':rows},default=str,indent=2))
