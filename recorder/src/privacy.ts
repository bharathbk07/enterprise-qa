export type Policy = 'mask' | 'plaintext';
export class Privacy {
  readonly values = new Set<string>();
  private readonly origins = new Map<string, number>();
  private readonly routes = new Map<string, number>();
  private alias(map:Map<string,number>,key:string):number|undefined {
    const existing=map.get(key); if(existing!==undefined)return existing;
    if(map.size>=4096)return undefined;
    const id=map.size+1;map.set(key,id);return id;
  }
  constructor(readonly policy: Policy) {}
  remember(value: string) { if (value.length >= 3 && value.length <= 1024 && this.values.size < 256) this.values.add(value); }
  text(value: string): string {
    if (this.policy === 'plaintext') return value;
    let result = value;
    for (const secret of [...this.values].sort((a,b) => b.length-a.length)) result = result.split(secret).join('[REDACTED]');
    return result.replace(/(bearer\s+)[\w.\-]+/gi, '$1[REDACTED]');
  }
  url(value: string): string {
    if (this.policy === 'plaintext') return value;
    try {
      if(value.length>4096)return '[REDACTED URL LIMIT]';
      const u = new URL(value);
      if (!['http:','https:'].includes(u.protocol)) return '[REDACTED URL]';
      // Hostnames, path segments, parameter names and fragments can all identify customers.
      // In-memory, session-only aliases preserve exact route relationships without raw identifiers.
      const origin=this.alias(this.origins,u.origin);
      const route=this.alias(this.routes,u.origin+u.pathname);
      return origin===undefined||route===undefined ? '[REDACTED URL LIMIT]' : `${u.protocol}//origin-${origin}.invalid/route-${route}`;
    } catch { return '[INVALID URL]'; }
  }
  headers(value: Record<string,string>): Record<string,string> {
    if (this.policy === 'plaintext') return value;
    const result:Record<string,string>={};
    const known=new Set(['authorization','cookie','set-cookie','content-type','content-length','accept','cache-control']);
    let omitted=0;
    for(const [key,valueText] of Object.entries(value)){
      const keyName=key.toLowerCase();
      if(!known.has(keyName)){omitted++;continue;}
      const mime=valueText.split(';')[0]?.toLowerCase()||'';
      result[keyName]=keyName==='content-length'&&/^\d{1,12}$/.test(valueText)?valueText:
        keyName==='content-type'&&['application/json','text/html','text/plain','application/xml','text/xml','application/octet-stream','application/x-www-form-urlencoded','multipart/form-data'].includes(mime)?mime:'[REDACTED]';
    }
    if(omitted)result['other-header-count']=String(omitted);
    return result;
  }
  body(buffer: Buffer, contentType: string): Buffer | undefined {
    if (this.policy === 'plaintext') return buffer;
    if (!contentType.includes('json')) return undefined;
    try {
      const scrub = (v: unknown): unknown => {
        if (Array.isArray(v)) return v.map(scrub);
        if (v !== null && typeof v === 'object') return Object.fromEntries(Object.entries(v).map(([,x],index)=>[`field_${index+1}`,scrub(x)]));
        return v === null ? null : '[REDACTED]';
      };
      return Buffer.from(JSON.stringify(scrub(JSON.parse(buffer.toString('utf8')))));
    } catch { return undefined; }
  }
}
