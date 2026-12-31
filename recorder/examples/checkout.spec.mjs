import { test, expect } from 'playwright/test';
import { createServer } from 'node:http';
import { calculateTotal, validQuantity } from './pricing.mjs';

const html = '<!doctype html><html lang="en"><meta charset="utf-8"><title>Checkout lab</title><style>body{font:18px system-ui;background:#eef2f7;margin:0;padding:48px;color:#172334}main{max-width:640px;background:white;padding:32px;border-radius:20px;border:1px solid #d8dfe8}input,button{font:inherit;padding:12px;border-radius:8px;border:1px solid #a5b1bf}button{background:#183e73;color:white;display:block;margin-top:20px}output{display:block;font-size:24px;font-weight:700;margin-top:24px}.tag{color:#475569;font-size:14px}</style><main><div class="tag">ENTERPRISE QA · SYNTHETIC LOCAL FIXTURE</div><h1>Checkout</h1><p>Unit price: ₹100</p><label for="qty">Quantity</label> <input id="qty" type="number" value="1" min="0"><button id="calculate">Calculate total</button><output role="status" aria-live="polite">Ready</output><script>document.querySelector("#calculate").onclick=async()=>{const quantity=Number(document.querySelector("#qty").value);const response=await fetch("/api/price",{method:"POST",headers:{"Content-Type":"application/json","X-Lab-Role":"buyer"},body:JSON.stringify({quantity})});const data=await response.json();document.querySelector("output").textContent=response.ok?"Total: ₹"+data.total:"Error: "+data.error;};</script></main></html>';
let server, base;
test.beforeAll(async()=>{
  server=createServer(async(req,res)=>{
    if(req.method==='GET'&&req.url==='/'){res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'}).end(html);return;}
    const send=(status,body)=>res.writeHead(status,{'Content-Type':'application/json'}).end(JSON.stringify(body));
    if(req.method!=='POST'||req.url!=='/api/price'){send(404,{error:'not found'});return;}
    if(req.headers['x-lab-role']!=='buyer'){send(403,{error:'forbidden'});return;}
    let raw='';for await(const chunk of req){raw+=chunk;if(raw.length>1024){send(413,{error:'too large'});return;}}
    let q;try{q=JSON.parse(raw).quantity;}catch{send(400,{error:'invalid quantity'});return;}
    if(!validQuantity(q)){send(400,{error:'invalid quantity'});return;}
    const total=calculateTotal(q,process.env.EQ_LAB_FIXED==='1');
    send(200,{total});
  });
  await new Promise((resolve,reject)=>{server.once('error',reject);server.listen(0,'127.0.0.1',resolve);});
  base='http://127.0.0.1:'+server.address().port;
});
test.afterAll(async()=>{if(server)await new Promise(resolve=>server.close(resolve));});
const headers={'X-Lab-Role':'buyer'};
test('API: quantity multiplies price',async({request})=>{
  const response=await request.post(base+'/api/price',{headers,data:{quantity:2}});
  expect(response.status()).toBe(200);
  expect((await response.json()).total).toBe(200);
});
test('API: invalid negative quantity',async({request})=>{
  const response=await request.post(base+'/api/price',{headers,data:{quantity:-1}});
  expect(response.status()).toBe(400);expect((await response.json()).error).toBe('invalid quantity');
});
test('API: unauthorized role is forbidden',async({request})=>{
  const response=await request.post(base+'/api/price',{data:{quantity:2}});
  expect(response.status()).toBe(403);
});
test('UI: quantity total visible',async({page},testInfo)=>{
  await page.goto(base);await page.getByLabel('Quantity').fill('2');
  await page.getByRole('button',{name:'Calculate total'}).click();
  await expect(page.getByRole('status')).not.toHaveText('Ready');
  await page.screenshot({path:testInfo.outputPath('checkout.png')});
  await expect(page.getByRole('status')).toHaveText('Total: ₹200',{timeout:1000});
});
test('UI: zero quantity is empty cart',async({page})=>{
  await page.goto(base);await page.getByLabel('Quantity').fill('0');
  await page.getByRole('button',{name:'Calculate total'}).click();
  await expect(page.getByRole('status')).toHaveText('Total: ₹0');
});
test.skip('UI: tax policy unresolved',async()=>{});
