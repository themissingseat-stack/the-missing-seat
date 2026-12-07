import sys,json
src=open('/home/claude/work/surfaces.py').read()
head,rest=src.split('items=[',1); rest=rest.split(']\n',1)[1]
items=json.load(open(sys.argv[1]))
code=head+'items=['+''.join(repr(tuple(i))+',\n' for i in items)+']\n'+rest.replace("['work-economic-fairness','race-equal-humanity','justice-law']",repr(sys.argv[2].split(','))).replace("'2026-11-27'","'"+sys.argv[3]+"'").replace("<lastmod>2026-11-27</lastmod>","<lastmod>"+sys.argv[3]+"</lastmod>")
exec(compile(code,'surf2','exec'),{})
