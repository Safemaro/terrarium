import json,sys
src=open(sys.argv[1]).read()
open_tag='<script type="application/json" id="script">'
a=src.index(open_tag)+len(open_tag); b=src.index('</script>',a)
data=json.loads(src[a:b])
g={"before":src[:a],"after":src[b:],"data":data,"name":"terrarium.html"}
s=json.dumps(g,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
import os
t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'template.html')).read().replace('__GAME__',s)
open(sys.argv[2],'w').write(t); print(len(t))
