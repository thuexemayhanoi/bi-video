// Quay khung hình 3D: node cong-cu/quay-phim.mjs <phim> <thư mục ra> [--canh a,b] [--mau 3] [--N 4] [--w 864 --h 1536] [--fps 30]
// phim/<phim>/dung.json: {canh:[{canh, giay}]}. --mau k: chỉ chụp k khung mỗi cảnh để xem trước.
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';
const {chromium}=await import(process.env.PLAYWRIGHT||'/opt/npm-tools/node_modules/playwright/index.mjs');
const goc=path.resolve(import.meta.dirname,'..'),[phim,ra,...q]=process.argv.slice(2),o=(k,m)=>{const i=q.indexOf('--'+k);return i<0?m:q[i+1];};
const D=JSON.parse(fs.readFileSync(`${goc}/phim/${phim}/dung.json`,'utf8')).canh,chon=o('canh','').split(',').filter(Boolean),mau=+o('mau',0),N=+o('N',4),w=+o('w',864),h=+o('h',1536),fps=+o('fps',30);
const ty={'.html':'text/html','.js':'text/javascript','.json':'application/json','.woff2':'font/woff2'};
const s=http.createServer((q,r)=>fs.readFile(path.join(goc,decodeURIComponent(q.url.split('?')[0])),(e,d)=>{r.writeHead(e?404:200,{'content-type':ty[path.extname(q.url.split('?')[0])]||'x/y'});r.end(d);})).listen(0);await new Promise(r=>s.once('listening',r));
const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const mo=async()=>{const p=await(await b.newContext()).newPage();p.on('pageerror',e=>console.log('LỖI',e.message));p.on('console',m=>m.type()==='error'&&!/favicon|404/.test(m.text())&&console.log('LỖI',m.text().slice(0,300)));await p.goto(`http://localhost:${s.address().port}/phim/quay.html?phim=${phim}`);await p.waitForFunction('window.xong',null,{timeout:60000});return p;};
const t0=Date.now();let tong=0;
for(const c of D){if(chon.length&&!chon.includes(c.canh))continue;const n=Math.round(c.giay*fps),dir=`${ra}/${c.canh}`;fs.mkdirSync(dir,{recursive:true});const p=await mo();
 const K=mau?Array.from({length:mau},(_,i)=>Math.round((i+.5)/mau*n)):[...Array(n).keys()];const t1=Date.now();
 for(const i of K){const f=`${dir}/${String(i).padStart(4,'0')}.jpg`;const u=await p.evaluate(a=>window.khung(...a),[c.canh,i/fps,c.giay,w,h,N]);fs.writeFileSync(f,Buffer.from(u.split(',')[1],'base64'));tong++;}
 if(!mau)for(const f of fs.readdirSync(dir))if(+f.slice(0,4)>=n)fs.unlinkSync(`${dir}/${f}`);
 console.log(c.canh,K.length,'khung',((Date.now()-t1)/K.length/1000).toFixed(2)+' giây/khung');await p.context().close();}
console.log('xong',tong,'khung',((Date.now()-t0)/1000).toFixed(0)+' giây');await b.close();s.close();
