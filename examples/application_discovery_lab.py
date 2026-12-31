"""Real local masked Chromium capture + contract/manifest discovery without Git."""
import argparse,json,subprocess,sys
from pathlib import Path
from datetime import datetime,timezone
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from application_discovery import preview
from application_knowledge import apply,load,query

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output-dir',type=Path,required=True)
    workspace=p.parse_args().output_dir.resolve();workspace.mkdir(exist_ok=False)
    app=workspace/'qa'/'demo';app.mkdir(parents=True)
    def save(name,obj): (app/name).write_text(json.dumps(obj,indent=2)+'\n',encoding='utf-8')
    save('application.json',{'application_id':'demo'})
    save('openapi.json',{'openapi':'3.1.0','paths':{'/api/price':{'get':{'responses':{'200':{},'500':{}}}},'/api/orders/{id}':{'get':{'responses':{'200':{},'404':{}}}}}})
    save('package.json',{'dependencies':{'express':'fixture-only'},'devDependencies':{'@playwright/test':'fixture-only'}})
    js=r"""
import {createServer} from 'node:http';
import {once} from 'node:events';
import {setTimeout as delay} from 'node:timers/promises';
import {startRecording} from './dist/src/recorder.js';
import {basename} from 'node:path';
const server=createServer((req,res)=>{
 if(req.url?.startsWith('/api/price')){res.writeHead(200,{'content-type':'application/json'});res.end('{"total":42,"token":"fixture-secret"}');return;}
 res.writeHead(200,{'content-type':'text/html'});
 res.end('<main><button id="price" onclick="fetch(\'/api/price?secret=private\')">Price</button><a href="/details">Details</a></main>');
});
server.listen(0,'127.0.0.1');await once(server,'listening');
let r;
try{
 r=await startRecording({workspace:process.argv[1],application:'demo',url:'http://127.0.0.1:'+server.address().port,policy:'mask',persist:false,headless:true,screenshots:false});
 const page=r.context.pages()[0];const response=page.waitForResponse(x=>x.url().includes('/api/price'));
 await page.locator('#price').click();await response;await page.locator('a').click();await page.waitForURL('**/details');await delay(500);
 await r.stop();const meta=await r.done;if(!meta.ended_at)throw Error('Capture not finalized');
 console.log(JSON.stringify({recording:basename(r.directory),steps:meta.steps}));
}finally{if(r)await r.context.close().catch(()=>{});server.close();}
"""
    proc=subprocess.run(['node','--input-type=module','-e',js,str(workspace)],cwd=Path(__file__).resolve().parents[1]/'recorder',encoding='utf-8',capture_output=True,timeout=45)
    if proc.returncode:raise RuntimeError(proc.stderr)
    capture=json.loads(proc.stdout);r=preview(app,'isolated-fixture','build-demo-1',datetime.now(timezone.utc).isoformat(),recording='recordings/'+capture['recording'],contract='openapi.json',manifest='package.json')
    assert r['counts']['recorded_screens']>=2 and r['counts']['recorded_endpoints']>=1
    assert not (app/'knowledge-graph.json').exists()
    apply(app,'demo',r['batch'],r['preview']['graph_digest'])
    g=load(app,'demo');checked=query(app,g);assert all(c['evidence_status']=='verified' for c in checked['claims'])
    result={'scope':'isolated synthetic fixture, actual Chromium recorder and selected synthetic local contracts','git_present':(workspace/'.git').exists(),'observed_counts':r['counts'],'recorded_steps':capture['steps'],'nodes':len(g['nodes']),'claims':len(g['claims']),'all_evidence_verified':True,'confirmed_business_rules':0,'release_authorized':False,'limitations':r['gaps']}
    save('discovery-evidence.json',result);print(json.dumps(result,indent=2))
if __name__=='__main__':main()
