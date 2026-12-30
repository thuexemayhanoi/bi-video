// Quay hình phim dài: node xuong/dai/quay.mjs <thư mục tạm> [--phan 3/10] [--luong 2] [--w 1280 --h 720 --N 2] [--xem ra.jpg.thu.muc --w 480 --h 270 --N 1 --dong 12,40-60]
// 15 hình/giây, máy quay phẳng và chữ 30 hình/giây ở bước ghép. Khung đã có thì bỏ qua nên chạy lại là nối tiếp. --xem: mỗi cảnh một khung giữa để soi.
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';
const {chromium}=await import(process.env.PLAYWRIGHT||'/opt/npm-tools/node_modules/playwright/index.mjs');
const goc=path.resolve(import.meta.dirname,'../..'),[d,...q]=process.argv.slice(2),o=(k,m)=>{const i=q.indexOf('--'+k);return i<0?m:q[i+1];},pj=path.join(d,'phim.json');
const P=JSON.parse(fs.readFileSync(pj,'utf8')),xem=o('xem'),w=+o('w',1280),h=+o('h',720),N=+o('N',2),luong=+o('luong',2),FPS=15,ra=xem||path.join(d,'khung');
let chon=[...P.canh.keys()];
if(o('dong')){const S=new Set(o('dong').split(',').flatMap(s=>{const[a,b]=s.split('-').map(Number);return Array.from({length:(b??a)-a+1},(_,i)=>a+i);}));chon=chon.filter(i=>S.has(P.canh[i].dong));}
if(o('phan')){const[i,n]=o('phan').split('/').map(Number),T=P.canh.reduce((a,c)=>a+c.khung,0);let c=0;const cua=P.canh.map(x=>{const m=c+x.khung/2;c+=x.khung;return Math.min(n,Math.floor(m/T*n)+1);});chon=chon.filter(k=>cua[k]===i);}
const ty={'.html':'text/html','.js':'text/javascript','.json':'application/json','.woff2':'font/woff2'};
const s=http.createServer((r,e)=>{const u=decodeURIComponent(r.url.split('?')[0]);fs.readFile(u==='/phim.json'?pj:path.join(goc,u),(x,b)=>{e.writeHead(x?404:200,{'content-type':ty[path.extname(u)]||'x/y'});e.end(b);});}).listen(0);await new Promise(r=>s.once('listening',r));
const t0=Date.now();let tong=0,loi=0;const lan=new Map();
const tho=async()=>{let b;const mo=async()=>{await b?.close().catch(()=>{});b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage']});const p=await b.newPage();p.setDefaultTimeout(120000);p.on('pageerror',e=>console.log('LỖI',e.message));p.on('console',m=>{if(/LỖI/.test(m.text()))console.log(m.text());});await p.goto(`http://localhost:${s.address().port}/xuong/quay.html?phim=/phim.json`);await p.waitForFunction('window.xong',null,{timeout:120000});return p;};let p=await mo(),dem=0;
 const goi=(...a)=>Promise.race([p.evaluate(a=>window.khung(...a),a),new Promise((_,j)=>setTimeout(()=>j(Error('treo quá 150 giây')),150000))]);
 while(chon.length){const i=chon.shift(),c=P.canh[i],n=Math.ceil(c.khung/2),dir=xem?ra:`${ra}/${String(i).padStart(3,'0')}`;fs.mkdirSync(dir,{recursive:true});
  try{for(const k of xem?[Math.min(n-1,Math.round(.55*n))]:[...Array(n).keys()]){const f=xem?`${dir}/${String(i).padStart(3,'0')}.jpg`:`${dir}/${String(k).padStart(3,'0')}.jpg`;if(!xem&&fs.existsSync(f)&&fs.statSync(f).size>2000)continue;const u=await goi(i,k/FPS,w,h,N);fs.writeFileSync(f+'.t',Buffer.from(u.split(',')[1],'base64'));fs.renameSync(f+'.t',f);tong++;}}
  catch(e){const L=(lan.get(i)||0)+1;lan.set(i,L);console.log('LỖI cảnh',i,'dòng',c.dong,c.loi,String(e.message).split('\n')[0].slice(0,220));if(L<3&&!/không có/.test(e.message))chon.unshift(i);else loi++;p=await mo();}
  if(++dem%8===0)p=await mo();}
 await b.close();};
await Promise.all(Array.from({length:luong},tho));console.log('xong',tong,'khung,',loi,'cảnh lỗi,',((Date.now()-t0)/1000).toFixed(0),'giây');s.close();process.exit(loi?1:0);
