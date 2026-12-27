// Vẽ hoạt ảnh nút ĐĂNG KÝ (chuông, tay bấm) thành PNG trong suốt 1080×300, 30 hình/giây: node xuong/nut-dang-ky.mjs <thư mục ra>
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';
const {chromium}=await import(process.env.PLAYWRIGHT||'/opt/npm-tools/node_modules/playwright/index.mjs');const goc=path.resolve(import.meta.dirname,'..'),ra=process.argv[2];
const ty={'.html':'text/html','.js':'text/javascript','.woff2':'font/woff2'},s=http.createServer((r,e)=>{const u=decodeURIComponent(r.url.split('?')[0]);fs.readFile(path.join(goc,u),(x,b)=>{e.writeHead(x?404:200,{'content-type':ty[path.extname(u)]||'x/y'});e.end(b);});}).listen(0);await new Promise(r=>s.once('listening',r));
const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome',args:['--disable-dev-shm-usage']}),p=await b.newPage();p.on('pageerror',e=>console.log('LỖI',e.message));
await p.goto(`http://localhost:${s.address().port}/xuong/chu.html`);await p.waitForFunction('window.xong',null,{timeout:60000});
await p.evaluate(()=>{const c=document.createElement('canvas');c.width=1080;c.height=300;const x=c.getContext('2d');
 const kep=(a,b,t)=>Math.min(1,Math.max(0,(t-a)/(b-a))),em=t=>1-(1-t)**3,nay=t=>t<=0?0:t>=1?1:1+2.4*(t-1)**3+1.4*(t-1)**2;
 const vien=(X,Y,w,h,r)=>{x.beginPath();x.roundRect(X,Y,w,h,r);};
 const chuong=(X,Y,k,g,m)=>{x.save();x.translate(X,Y-34*k);x.rotate(g);x.scale(k,k);x.translate(0,34);x.fillStyle=m;x.beginPath();x.moveTo(-30,20);x.quadraticCurveTo(-22,12,-22,-6);x.bezierCurveTo(-22,-30,-10,-34,-5,-35);x.arc(0,-38,5.5,Math.PI,0);x.bezierCurveTo(10,-34,22,-30,22,-6);x.quadraticCurveTo(22,12,30,20);x.closePath();x.fill();x.beginPath();x.arc(Math.sin(g*2)*-6,26,8,0,7);x.fill();x.restore();};
 const tay=(X,Y,k)=>{x.save();x.translate(X,Y);x.scale(k,k);x.rotate(-.28);x.lineJoin='round';x.beginPath();x.moveTo(-11,4);x.quadraticCurveTo(-11,-9,0,-9);x.quadraticCurveTo(11,-9,11,4);x.lineTo(11,42);x.quadraticCurveTo(22,34,30,44);x.quadraticCurveTo(41,37,48,49);x.quadraticCurveTo(60,44,64,58);x.lineTo(64,86);x.quadraticCurveTo(62,122,30,122);x.lineTo(14,122);x.quadraticCurveTo(-4,120,-16,98);x.lineTo(-38,70);x.quadraticCurveTo(-42,56,-27,56);x.lineTo(-11,66);x.closePath();x.strokeStyle='#17122b';x.lineWidth=13;x.stroke();x.fillStyle='#fff';x.fill();x.lineWidth=5;for(const a of [30,48]){x.beginPath();x.moveTo(a,58);x.lineTo(a,76);x.stroke();}x.restore();};
 window.nut=t=>{x.clearRect(0,0,1080,300);const vao=nay(kep(0,.38,t)),raR=kep(3.05,3.35,t),bam=t>1.5,nhun=1-.09*Math.sin(Math.PI*kep(1.42,1.66,t)),k=Math.max(.001,vao*(1-raR**2)*nhun);
  const w=bam?590:500,h=128,g=(bam?.34:.2)*Math.sin((t-(bam?1.5:.3))*(bam?26:20))*(bam?Math.exp(-(t-1.5)*2.2):Math.max(0,1-(t-.3)*1.1))*(t>.3?1:0);
  x.save();x.translate(540,140);x.scale(k,k);vien(-w/2,-h/2+10,w,h,64);x.fillStyle='rgba(15,10,35,.45)';x.fill();vien(-w/2,-h/2,w,h,64);x.lineWidth=18;x.strokeStyle='#fff';x.stroke();x.fillStyle=bam?'#2b2540':'#e3202b';x.fill();
  if(!bam){vien(-w/2+14,-h/2+9,w-28,h*.36,40);x.fillStyle='rgba(255,255,255,.16)';x.fill();}
  chuong(-w/2+78,2,1.05,g,bam?'#ffd42a':'#fff');x.font='800 74px Baloo';x.textAlign='center';x.textBaseline='middle';x.fillStyle='#fff';x.fillText(bam?'ĐÃ ĐĂNG KÝ':'ĐĂNG KÝ',46,6);
  if(bam){const a=kep(1.5,2.1,t);x.strokeStyle='#ffd42a';x.lineCap='round';x.lineWidth=9*(1-a);if(a<1)for(let i=0;i<14;i++){const G=i/14*Math.PI*2,R0=1+.10*em(a),R1=1+.10*em(a)+.13*(1-a);x.beginPath();x.moveTo(Math.cos(G)*(w/2+14)*R0,Math.sin(G)*(h/2+14)*(R0+.12));x.lineTo(Math.cos(G)*(w/2+14)*R1,Math.sin(G)*(h/2+14)*(R1+.35));x.stroke();}}
  x.restore();
  const di=em(kep(.85,1.35,t)),roi=em(kep(1.85,2.25,t));if(t>.85&&roi<1){x.globalAlpha=Math.min(1,di*1.6)*(1-roi);tay(700+(1-di)*170+roi*120,150+(1-di)*110+roi*70+(t>1.4&&t<1.64?6:0),(1.02-.12*Math.sin(Math.PI*kep(1.4,1.66,t))));x.globalAlpha=1;}
  return c.toDataURL('image/png');};});
fs.rmSync(ra,{recursive:true,force:true});fs.mkdirSync(ra,{recursive:true});for(let i=0;i<102;i++)fs.writeFileSync(`${ra}/${String(i).padStart(3,'0')}.png`,Buffer.from((await p.evaluate(t=>window.nut(t),i/30)).split(',')[1],'base64'));
await b.close();s.close();console.log('102 hình nút đăng ký');
