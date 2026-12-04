import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
type Mutation = {file?: string|null, find?: string|null, replace?: string|null};
const keys = ['file', 'find', 'replace'] as const;
const sha = (s:string) => createHash('sha256').update(Buffer.from(s,'utf8')).digest('hex');
function legacyString(s:string):string {
  let out='"';
  const short:Record<number,string>={8:'\\b',9:'\\t',10:'\\n',12:'\\f',13:'\\r',34:'\\"',92:'\\\\'};
  for(let i=0;i<s.length;i++) {
    const c=s.charCodeAt(i);
    out += short[c] ?? ((c<32 || c>=127) ? '\\u'+c.toString(16).padStart(4,'0') : s[i]);
  }
  return out+'"';
}
function value(v:unknown,legacy:boolean):string {
  if(v===undefined || v===null) return 'null';
  if(typeof v!=='string') throw Error('outside string/null preimage domain');
  if(!legacy) {
    for(let i=0;i<v.length;i++) {
      const c=v.charCodeAt(i);
      if(c>=0xd800 && c<=0xdbff) {
        const next=v.charCodeAt(++i);if(!(next>=0xdc00 && next<=0xdfff))throw Error('unpaired surrogate');
      } else if(c>=0xdc00 && c<=0xdfff)throw Error('unpaired surrogate');
    }
  }
  return legacy?legacyString(v):JSON.stringify(v);
}
function preimage(m:Mutation,legacy:boolean):string {
  return '{'+keys.map(k=>JSON.stringify(k)+(legacy?': ':':')+value(m[k],legacy)).join(legacy?', ':',')+'}';
}
const input=JSON.parse(readFileSync(process.argv[2],'utf8'));
console.log(JSON.stringify(input.map((c:any)=>{
  const result:any={id:c.id};
  for(const legacy of [true,false]) {
    const name=legacy?'legacy':'compact';
    try {const pre=preimage(c.mutation,legacy);result[name]={hex:Buffer.from(pre,'utf8').toString('hex'),sha256:sha(pre)};}
    catch(e){result[name]={error:'invalid_unicode_or_domain'};}
  }
  return result;
}),null,2));
