import re,sys,xml.etree.ElementTree as ET
t=sys.argv[1]
best=None
log=[]
for n in ET.parse(sys.argv[2]).getroot().iter('node'):
    s=(n.get('text') or '')+'|'+(n.get('content-desc') or '')
    if t in s:
        b=re.findall(r'-?\d+', n.get('bounds',''))
        if len(b)==4:
            x1,y1,x2,y2=map(int,b)
            area=(x2-x1)*(y2-y1)
            cl=(n.get('clickable')=='true')
            log.append('%s clk=%s area=%d bounds=%d,%d,%d,%d' % (n.get('class'), cl, area, x1,y1,x2,y2))
            key=(0 if cl else 1, area)
            if best is None or key<best[0]:
                best=(key,x1,y1,x2,y2)
try:
    open(sys.argv[3],'w').write('\n'.join(log)+'\n')
except Exception:
    pass
if not best:
    print('NOMATCH')
else:
    _,x1,y1,x2,y2=best
    print('%d %d' % ((x1+x2)//2,(y1+y2)//2))
