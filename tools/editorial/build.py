import re,html,sys
def esc(t): return html.escape(t,quote=False)
def inline(t,cites=True):
    t=esc(t)
    t=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',lambda m:f'<a href="{m.group(2)}">{m.group(1)}</a>',t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    t=re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)',r'<em>\1</em>',t)
    if cites:
        def c(m):
            nums=[n.strip() for n in m.group(1).split(',')]
            return '['+', '.join(f'<a href="#receipt-{n}">{n}</a>' for n in nums)+']'
        t=re.sub(r'\[(\d+(?:\s*,\s*\d+)*)\]',c,t)
    return t
def linkify(t):
    t=esc(t)
    t=re.sub(r'\*(.+?)\*',r'<em>\1</em>',t)
    return re.sub(r'(https?://[^\s<]+?)(?=[\s<]|$| ;)',lambda m:f'<a href="{m.group(1)}">{m.group(1)}</a>',t)
def sections(md):
    out={};cur=None
    for line in md.split('\n'):
        if line.startswith('## '): cur=line[3:].strip(); out[cur]=[]
        elif cur: out[cur].append(line)
    return out
def blocks(lines,cites=True,related=None):
    h=[];ul=[]
    def flush():
        if ul: h.append('<ul>'+''.join(f'<li>{x}</li>' for x in ul)+'</ul>'); ul.clear()
    for l in lines:
        if not l.strip(): flush(); continue
        if l.startswith('### '): flush(); h.append(f'<h2>{inline(l[4:],cites)}</h2>')
        elif l.startswith('- '):
            item=l[2:]
            if related and item.startswith('Related on TMS:'):
                ul.append(f'Related on TMS: <a href="{related[1]}">{esc(related[0])}</a>')
            else: ul.append(inline(item,cites))
        else: flush(); h.append(f'<p>{inline(l,cites)}</p>')
    flush(); return '\n'.join(h)
HEAD=open('/home/claude/work/head.html').read()
def build(pkg,eyebrow,date,related=None,notice=''):
    md=open(pkg).read()
    title=md.split('\n')[0][2:].strip()
    S=sections(md)
    meta={}
    for l in S['Publication metadata']:
        m=re.match(r'- ([^:]+): (.*)',l)
        if m: meta[m.group(1).strip().lower()]=m.group(2).strip()
    slug=meta['slug']; ex=meta['excerpt']; url=f'https://themissingseat.org/{slug}.html'
    a=html.escape
    head=HEAD.replace('{{TITLE}}',a(title)).replace('{{DESC}}',a(ex)).replace('{{URL}}',url)
    body=[f'<p class="eyebrow">{esc(eyebrow)}</p><h1>{esc(title)}</h1><p>By Jansen Bowden / The Missing Seat · {date}</p>']
    body.append('<h2>The Short Version</h2>')
    for l in S['The Short Version']:
        if l.strip(): body.append('<p>'+inline(l.replace('**',''))+'</p>')
    body.append('<h2>Website editorial</h2>'); body.append(blocks(S['Website editorial'],related=None))
    body.append('<h2>Pull Up A Chair</h2>'); body.append(blocks(S['Pull Up A Chair']))
    rks=[k for k in S if k.startswith("Resources")]
    rk=rks[0] if rks else None
    if rk: body.append(f"<h2>{esc(rk)}</h2>"); body.append(blocks(S[rk],False,related))
    body.append('<h2>Seat Summary</h2>'); body.append(blocks(S['Seat Summary']))
    rec=[]
    rkey='Receipts' if 'Receipts' in S else 'Sources'
    for l in S[rkey]:
        m=re.match(r'(\d+)\. (.*)',l)
        if m and not m.group(2).startswith('Removed at'):
            txt=m.group(2)
            body_html=inline(txt,False) if txt.startswith('[') else linkify(txt)
            rec.append(f'<li id="receipt-{m.group(1)}" value="{m.group(1)}">{body_html}</li>')
    body.append('<h2>Receipts</h2><ol>'+''.join(rec)+'</ol>')
    body.append(f'<h2>Verification notice</h2><p>Checked November 27, 2026.{notice}</p>')
    out=head+'\n'+'\n'.join(body)+'</article></main><footer><p>The Missing Seat</p></footer><script src="nav.js" defer></script></body></html>'
    open(f'/home/claude/the-missing-seat/{slug}.html','w').write(out)
    return slug,title,ex
if __name__=='__main__':
    print(build('/home/claude/work/pk/TMS_MENOPAUSE_WORK_ACCESS_2026-11-25_REVISION_B.md','WORK & ECONOMIC FAIRNESS · JUSTICE & LAW','November 27, 2026',notice=' Illinois\'s workplace provisions take effect January 1, 2027; they were not yet in force on the date of checking.'))
    print(build('/home/claude/work/pk/TMS_AI_DATA_CENTERS_WHO_PAYS_WHERE_2026-11-25.md','WORK & ECONOMIC FAIRNESS · RACE & EQUAL HUMANITY','November 27, 2026',related=('The AI Boom Has a Customer. It May Also Have Your Electricity Bill.','ai-boom-profits-public-electricity-costs.html'),notice=' The xAI case remains pending; claims in it are allegations the companies dispute.'))
