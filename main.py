import os
from pathlib import Path

code = """// One read/split/Set/join: header apart, data first-seen; one trailing blank dropped.
import{readdirSync,readFileSync,writeFileSync}from'fs';
const f=readdirSync('/input').find(x=>x.endsWith('.in'));
const L=readFileSync('/input/'+f,'utf8').split('\\n');
for(let i=0;i<2;i++)if(L.length>1&&L.at(-1)==='')L.pop();
const[h,...d]=L;
writeFileSync('/output/'+f.slice(0,-3)+'.out',[h,...new Set(d)].join('\\n')+'\\n');
"""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(code, encoding="utf-8")
