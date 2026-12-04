import json,sys
o=json.load(open('/home/claude/qlfiber-en/_i18n/segments.json'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for i,x in enumerate(o[a:b],a):
    c=x['ctx']; c='' if not c or c.strip()==x['zh'] else ' ⟨'+c.replace('\n',' ')[:150]+'⟩'
    print(f"{i}|{x['zh']}{c}")
