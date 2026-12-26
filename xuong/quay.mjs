// Quay hình: node xuong/quay.mjs <phim.json> <thư mục khung> [--mau k] [--canh 3,7-9] [--luong 2] [--phan i/n] [--w 720 --h 1280 --N 2]
// Nhân vật chạy 15 hình/giây kiểu hoạt hình khối; máy quay và chữ mượt 30 hình/giây ở bước ghép. Khung đã có thì bỏ qua nên chạy lại là nối tiếp.
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';
const {chromium}=await import(process.env.PLAYWRIGHT||'/opt/npm-tools/node_modules/playwright/index.mjs');
const goc=path.resolve(import.meta.dirname,'..'),[pj,ra,...q]=process.argv.slice(2),o=(k,m)=>{const i=q.indexOf('--'+k);return i<0?m:q[i+1];};
const P=JSON.parse(fs.readFileSync(pj,'utf8')),mau=+o('mau',0),w=+o('w',720),h=+o('h',1280),N=+o('N',2),luong=+o('luong',2),FPS=15;
let chon=[...P.canh.keys()];if(o('canh'))chon=o('canh').split(',').flatMap(s=>{const[a,b]=s.split('-').map(Number);return Array.from({length:(b??a)-a+1},(_,i)=>a+i);});if(o('phan')){const[i,n]=o('phan').split('/').map(Number);chon=chon.filter((_,k)=>k%n===i);}
const ty={'.html':'text/html','.js':'text/javascript','.json':'application/json','.woff2':'font/woff2'};
const s=http.createServer((r,e)=>{const u=decodeURIComponent(r.url.split('?')[0]);fs.readFile(u==='/phim.json'?pj:path.join(goc,u),(x,d)=>{e.writeHead(x?404:200,{'content-type':ty[path.extname(u)]||'x/y'});e.end(d);});}).listen(0);await new Promise(r=>s.once('listening',r));
const t0=Date.now();let tong=0,loi=0;
const tho=async()=>{const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage']});
 const mo=async()=>{const p=await(await b.newContext()).newPage();p.on('pageerror',e=>console.log('LỖI',e.message));await p.goto(`http://localhost:${s.address().port}/xuong/quay.html?phim=/phim.json`);await p.waitForFunction('window.xong',null,{timeout:90000});return p;};let p=await mo(),dem=0;
 while(chon.length){const i=chon.shift(),c=P.canh[i],n=Math.ceil(c.khung/2),dir=`${ra}/${String(i).padStart(3,'0')}`;fs.mkdirSync(dir,{recursive:true});const K=mau?Array.from({length:mau},(_,k)=>Math.min(n-1,Math.round((k+(mau>1?.35:.62))/mau*n))):[...Array(n).keys()];
  try{for(const k of K){const f=`${dir}/${String(k).padStart(3,'0')}.jpg`;if(!mau&&fs.existsSync(f)&&fs.statSync(f).size>2000)continue;const u=await p.evaluate(a=>window.khung(...a),[i,k/FPS,w,h,N]);fs.writeFileSync(f+'.t',Buffer.from(u.split(',')[1],'base64'));fs.renameSync(f+'.t',f);tong++;}}
  catch(e){loi++;console.log('LỖI cảnh',i,c.loi,String(e.message).split('\n')[0].slice(0,220));await p.context().close().catch(()=>{});p=await mo();}
  if(++dem%6===0){await p.context().close();p=await mo();}}
 await b.close();};
await Promise.all(Array.from({length:luong},tho));console.log('xong',tong,'khung,',loi,'cảnh lỗi,',((Date.now()-t0)/1000).toFixed(0),'giây');s.close();process.exit(loi?1:0);
