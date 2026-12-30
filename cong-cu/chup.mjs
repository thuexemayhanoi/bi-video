// Chụp ảnh mẫu và đo từng tài sản: node cong-cu/chup.mjs <thư mục ra> <mã hoặc nhóm,...> [tham số JSON]
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';
const {chromium}=await import(process.env.PLAYWRIGHT||'/opt/npm-tools/node_modules/playwright/index.mjs');
const goc=path.resolve(import.meta.dirname,'../tai-san/kho');const [ra,loc='',ts='{}']=process.argv.slice(2);
const dm=JSON.parse(fs.readFileSync(path.join(goc,'../danh-muc.json'),'utf8'));try{dm.push(...JSON.parse(fs.readFileSync(path.join(goc,'../danh-muc-dai.json'),'utf8')).map(d=>({con:'',...d})));}catch{}const T=loc.split(',').filter(Boolean);
const ds=dm.filter(d=>d.nhom!=='Âm thanh'&&d.nhom!=='Bài nhạc'&&(!T.length||T.some(t=>d.ma===t||(/^[A-Z]+$/.test(t)&&d.ma.startsWith(t))||d.con===t||d.ten===t||(t.includes('-')&&d.ma>=t.split('-')[0]&&d.ma<=t.split('-')[1]&&d.ma.slice(0,2)===t.slice(0,2)))));
const ty={'.html':'text/html','.js':'text/javascript','.json':'application/json','.woff2':'font/woff2','.png':'image/png','.webp':'image/webp'};
const srv=http.createServer((q,s)=>fs.readFile(path.join(goc,'..',decodeURIComponent(q.url.split('?')[0])),(e,d)=>{if(e){s.writeHead(404);return s.end();}s.writeHead(200,{'content-type':ty[path.extname(q.url.split('?')[0])]||'application/octet-stream'});s.end(d);})).listen(0);
fs.mkdirSync(ra,{recursive:true});const N=+(process.env.LUONG||2);const kq={};let i=0,loi=0;const t0=Date.now();
const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
async function tho(k){let pg,dem=0;const mo=async()=>{if(pg)await pg.context().close();pg=await (await b.newContext({viewport:{width:400,height:400}})).newPage();pg.on('console',m=>{const t=m.text();if(m.type()==='error'&&!/404|GPU stall/.test(t))console.error('TRANG',t.slice(0,220));});pg.on('pageerror',e=>console.error('LỖI',e.message.slice(0,300)));await pg.goto(`http://localhost:${srv.address().port}/kho/chup.html`);await pg.waitForFunction('window.xong',null,{timeout:60000});};await mo();
 while(i<ds.length){const d=ds[i++];if(++dem%60===0)await mo();try{const r=await pg.evaluate(([m,o])=>window.mon(m,o),[d.ma,JSON.parse(ts)]);fs.writeFileSync(path.join(ra,d.ma+'.webp'),Buffer.from(r.anh.split(',')[1],'base64'));delete r.anh;kq[d.ma]={ten:d.ten,...r};}catch(e){loi++;kq[d.ma]={ten:d.ten,loi:String(e.message||e).slice(0,200)};console.error(d.ma,d.ten,kq[d.ma].loi.split('\n')[0]);}}await pg.context().close();}
await Promise.all(Array.from({length:Math.min(N,ds.length)},(_,k)=>tho(k)));await b.close();srv.close();
const f=path.join(ra,'do.json');let cu={};try{cu=JSON.parse(fs.readFileSync(f));}catch{}fs.writeFileSync(f,JSON.stringify({...cu,...kq},null,0));
console.log(`${ds.length} món, ${loi} lỗi, ${((Date.now()-t0)/1000).toFixed(0)} giây`);
