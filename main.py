import os
ENTRY = """let d='';process.stdin.setEncoding('utf8');
process.stdin.on('data',c=>d+=c);
process.stdin.on('end',()=>{
  const seen=new Map();
  for(const r of JSON.parse(d)) if(!seen.has(r.id)) seen.set(r.id,r);
  const out=[...seen.values()].sort((a,b)=>a.id-b.id);
  process.stdout.write(JSON.stringify(out));
});"""
def validate(entry):
    assert 1 <= len(entry) <= 1000, "gate 1-1000 chars"
    assert entry.strip(), "not blank"

validate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
