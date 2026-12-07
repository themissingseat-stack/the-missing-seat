import html,re
import os
R=os.environ.get('TMS_SITE','.').rstrip('/')+'/'
items=[ # newest first
 ('ai-data-centers-who-pays-where',"AI Pays the Rich County. It Sends the Turbines Somewhere Else.",'Data centers can bring enormous tax revenue. Communities carrying their pollution deserve enforceable protections and a fair share of the benefits.','WORK &amp; ECONOMIC FAIRNESS · RACE &amp; EQUAL HUMANITY',['work-economic-fairness','race-equal-humanity'],'Fri, 27 Nov 2026 10:05:00 GMT'),
 ('menopause-work-hide-what-it-costs',"She's Still Doing Her Job. Why Must She Hide What It Costs?",'Menopause symptoms can last for years, and most workplaces were not built with them in mind. Illinois becomes one of the first states to require accommodations on January 1, 2027.','WORK &amp; ECONOMIC FAIRNESS · JUSTICE &amp; LAW',['work-economic-fairness','justice-law'],'Fri, 27 Nov 2026 10:00:00 GMT'),
]
e=lambda t:html.escape(t,quote=False)
def card(it,prefix=''):
    s,t,d,m,_,_=it
    return f'<article class="archive-card"><p class="story-meta">{m}</p><h2>{e(t)}</h2><p>{e(d)}</p><a class="card-link" href="{prefix}{s}.html">Read Editorial →</a></article>'
def ins(path,anchor,text):
    p=R+path; s=open(p).read()
    assert s.count(anchor)==1,(path,anchor,s.count(anchor))
    s=s.replace(anchor,anchor+text); open(p,'w').write(s)
both=''.join(card(i) for i in items)
ins('index.html','<div id="stories"><p class="eyebrow">Latest Editorials</p><h2>Start here.</h2><div class="cards">',both)
s=open(R+'stories.html').read(); assert s.count('<section class="archive-list">')==1
ins('stories.html','<section class="archive-list">',both)
for top in ['work-economic-fairness','race-equal-humanity','justice-law']:
    c=''.join(card(i,'../') for i in items if top in i[4])
    ins(f'topics/{top}.html','<section class="archive-list">',c)
feed=''.join(f'<item><title>{e(t)}</title><link>https://themissingseat.org/{s}.html</link><guid>https://themissingseat.org/{s}.html</guid><description>{e(d)}</description><pubDate>{pd}</pubDate></item>' for s,t,d,m,_,pd in items)
ins('feed.xml','<language>en-us</language>',feed)
p=R+'sitemap.xml'; s=open(p).read(); assert s.count('</urlset>')==1
s=s.replace('</urlset>',''.join(f'<url><loc>https://themissingseat.org/{i[0]}.html</loc><lastmod>2026-11-27</lastmod></url>' for i in reversed(items))+'</urlset>'); open(p,'w').write(s)
print('ok')
