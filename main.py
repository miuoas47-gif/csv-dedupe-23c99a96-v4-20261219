#!/usr/bin/env python3
"""Write the entry text: a fast Node CSV deduper (main.mjs).

The program scans the input once with indexOf instead of splitting it
into an array of every row, probes a Set once per data row (size
growth marks a first sighting), drops a single trailing empty line,
and joins/writes the kept rows once.
"""
import os
from pathlib import Path

ENTRY = """import*as fs from'node:fs';
// One pass, no split array: indexOf scans, one hash/row,
// one join+write; first wins, order kept.
fs.mkdirSync('/output',{recursive:true});
for(const f of fs.readdirSync('/input'))if(f.endsWith('.in')){
 let s=fs.readFileSync('/input/'+f,'utf8');
 if(s.endsWith('\\n\\n'))s=s.slice(0,-1); // drop 1 trailing empty line
 else if(s.endsWith('\\r\\n\\r\\n'))s=s.slice(0,-2);
 const seen=new Set(),out=[];let i=0; // blanks else = rows
 while(i<s.length){
  let j=s.indexOf('\\n',i);if(j<0)j=s.length;
  let row=s.slice(i,j);i=j+1;
  if(row.charCodeAt(row.length-1)===13)row=row.slice(0,-1); // CRLF
  if(!out.length){out.push(row);continue;} // header once, not in seen
  const n=seen.size;seen.add(row); // equal data row kept once
  if(seen.size!==n)out.push(row); // grew = new row
 }
 fs.writeFileSync('/output/'+f.slice(0,-3)+'.out',out.length?out.join('\\n')+'\\n':'');
}
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
