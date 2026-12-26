// Phim thử 30 giây "Ngủ gật là bay". Mỗi cảnh: mo() dựng một lần, trả về ve(t,d) gọi cho từng khung (t giây, d độ dài cảnh).
import {Canh,V,THREE,dung,rng,kep,em,doan,nay,tron,hat,sin,cos,PI,min,max,abs,vat} from '../may-phim.js';
const nhinBay=(c,v,i,t,k=1)=>c.z(i,v.noi('dau',0,.55,.25),t,k);
const dam=(c,v,ten,t)=>v.dien(ten,t);
export const CANH={
// 1. luật lạ: cả phố ngủ bay
pho(){const c=new Canh('Phố thị trấn',{may:{R:7.5,tam:[0,2.4,-.6]}}).an('Đèn đường','Dây điện phố','Cột điện');
 const A=c.nv('Bà bán rau',-.95,.1,.25).mat('ngu'),B=c.nv('Bác nông dân',.75,-.9,-.1).mat('ngumim'),C=c.nv('Tèo, đứa nghịch nhất lớp',-.55,-1.9,.1).mat('ngu'),E=c.nv('Cốm, bạn mới chuyển đến',1.15,.4,-.3).mat('ngu'),b=c.nv('Bi',-.05,1.7,.12);const m=c.con('Mèo mướp');
 return(t,d)=>{const u=t/d,l=(k)=>.35*em(t/d)*k;A.bay(t,2.55+l(1),'dung',1);B.bay(t+2,3.75+l(.8),'nam',1);C.bay(t+4,5.0+l(.6),'nam',-1);E.bay(t+1,1.75+l(1.3),'dung',-1);m.g.position.set(-1.25,1.15+.1*sin(t*2)+l(.6),1.0);m.g.rotation.set(.1,.5,.35+.08*sin(t*1.5));
  b.dien('nói chuyện',t+.4).mat('cười to');b.the({vaiT:[-.3,0,1.9+.12*sin(t*7)],khuyuT:[-.2,0,.25]});
  c.nhin([.25-.3*u,1.35,7.4-1.0*em(u)],[0,2.35,-.4],50,0,t);nhinBay(c,A,0,t,.8);nhinBay(c,B,1,t+.4,.9);nhinBay(c,E,2,t+.8,.7);};},
// 2. ví dụ gần: ông hàng xóm gật một cái là bay
gat(){const c=new Canh('Phố thị trấn',{may:{R:5,tam:[0,1.6,.2]}});const o=c.nv('Ông hàng xóm khó tính',0,.4,.1),k=c.nv('Cốm, bạn mới chuyển đến',-1.0,-.1,.75);
 return(t,d)=>{const g=.42*d,n=doan(t,.05,g);if(t<g){o.dien('đứng thở',t*2).mat(n<.55?'buon':'ngu');o.the({dau:[.42*em(n)*(1-.35*sin(n*PI*3)),0,.10*n],than:[.12*n,0,0]});}else{const v=(t-g)/(d-g);o.mat('ngu').bay(t,.97+3.4*em(v)**1.25,'dung',1);}
  k.dien('đứng thở',t);k.mat(t<g?'bình thường':'ngo');k.the({dau:[t<g?0:-.55*em((t-g)*3),t<g?.5:.3,0]});
  const y=t<g?0:1.15*em((t-g)/(d-g));c.nhin([.35,1.25+y*.4,4.7],[-.1,1.25+y,0],42,0,t);c.bui(doan(t,g,g+.55),0,0,.4,18,.8,.2);if(t>g)nhinBay(c,o,0,t,.8);};},
// 3-4. thầy Nghiêm đang giảng, gật, vút lên trần
giang(){const c=lop({R:4.6,tam:[0,1.4,-.6]});const T=c.nv('Thầy Nghiêm',.25,-1.35,-.05),a=c.nv('Bi',-.72,1.25,PI+.12),b=c.nv('Tí, bạn thân',.86,1.35,PI-.1);
 return(t,d)=>{const g=d*.60,h=d*.80;const x=t<g;if(x){T.dien('nói chuyện',t*1.1).mat('bình thường');T.the({vaiP:[-1.35,0,-.75],khuyuP:[-.25,0,0],dau:[0,-.25+.2*sin(t*3),0]});}
  else if(t<h){const n=(t-g)/(h-g);T.dien('đứng thở',t).mat(n<.35?'buon':'ngu');T.the({dau:[.50*abs(sin(n*PI*1.5)),0,.1],vaiP:[-.3,0,-.15]});}
  else{const v=(t-h)/(d-h);T.mat('ngu').bay(t,1.15+1.65*v*v,'dung',.5);}
  a.dien('đứng thở',t);b.dien('đứng thở',t+1);a.the({dau:[-.05-.5*doan(t,h,d),0,0]});b.the({dau:[-.05-.5*doan(t,h,d),0,0]});
  const k=em(doan(t,g-.1,g+.35)),y=em(doan(t,h,d));c.nhin([.15-.05*k,1.62+.1*k,tron(4.9,3.3,k)],[.12+.1*k,1.52+.1*k+.9*y,-1.2],tron(46,40,k),0,t);};},
// 5. dính trần
tran(){const c=lop({R:4.2,tam:[0,1.6,0],sun:[.35,.55,1],sunI:2.2});const T=c.nv('Thầy Nghiêm',.05,-1.0,0).mat('ngu'),L=[c.nv('Bi',-.78,.35,PI-.35),c.nv('Tí, bạn thân',.05,.75,PI),c.nv('Tèo, đứa nghịch nhất lớp',.86,.3,PI+.35)];
 return(t,d)=>{T.bay(t,0,'nam',1);T.g.position.y=2.74-T.tam-.05*Math.exp(-t*7)*cos(t*40);T.mui(.05+.12*(.5-.5*cos(t*5)));L.forEach((v,i)=>{v.dien('đứng thở',t+i);v.the({dau:[-.60,0,.06*sin(t*3+i)],...(i===1?{vaiP:[-2.6,0,-.25],khuyuP:[-.2,0,0]}:{vaiT:[-.6,0,.6],vaiP:[-.6,0,-.6],khuyuT:[-1.4,0,0],khuyuP:[-1.4,0,0]})});});
  const k=1-em(t*5);c.nhin([.1,1.30,4.6-.25*t/d],[.02,2.05+.10*k*sin(t*70),-.6],47,.03*k*sin(t*60),t);c.z(0,T.noi('dau',.05,.62,.2),t,.5);c.bui(doan(t,0,.5),0,2.85,-.9,16,1.3,-.25,'#fff6e6');};},
// 6. bác bảo vệ trực đêm
dem(){const c=new Canh('Phố thị trấn – phố đêm đèn lồng',{may:{R:6,tam:[0,2.2,-.3]}});const B=c.nv('Bác bảo vệ',0,.1,.1).mat('ngu');const m=c.con('Mặt trăng có mặt');m.g.position.set(1.55,4.35,-3.4);m.g.scale.setScalar(1.15);
 return(t,d)=>{B.bay(t,2.55+.35*em(t/d),'dung',1);B.the({vaiP:[-.5,0,-.35]});B.mui(.04+.1*(.5-.5*cos(t*5)));m.g.position.y=4.3+.06*sin(t*2);c.nhin([-.35+.25*t/d,1.0,5.3],[.15,2.75,-.3],50,0,t);nhinBay(c,B,0,t,1);};},
// 7. sáng ra lấy sào khều
khieu(){const c=new Canh('Sân trường và cổng trường',{may:{R:6.5,tam:[0,2,-.4]}});const B=c.nv('Bác bảo vệ',.35,-.5,-.1).mat('ngumim'),a=c.nv('Bác trưởng thôn',-1.0,.7,.75),b=c.nv('Tí, bạn thân',1.15,.75,-.5);const s=new THREE.Group();s.add(vat('Cây sào'));c.sc.add(s);
 return(t,d)=>{const j=abs(sin(t*6.5)),y=3.65+.10*j;B.bay(t*1.3,y,'nam',1);B.q.rotation.z+=.10*sin(t*13);a.dien('đứng thở',t).mat('giận');a.the({vaiP:[-2.35-.12*j,0,-.1],vaiT:[-2.15-.12*j,0,.25],khuyuP:[-.35,0,0],khuyuT:[-.5,0,0],dau:[-.45,0,0]});
  const h=a.noi('banP',0,-.05,.08),n=V(.25,y-.42,-.35);const v=n.clone().sub(h);s.children[0].position.set(0,0,0);s.position.copy(h).addScaledVector(v,-.12);s.quaternion.setFromUnitVectors(V(0,1,0),v.clone().normalize());s.scale.set(1.2,v.length()*1.12/2.6,1.2);
  b.dien('cười ôm bụng',t);c.nhin([.1-.25*t/d,1.35,6.7],[.05,2.15,-.2],48,0,t);nhinBay(c,B,0,t,.8);};},
// 8. Bi, chúa ngủ gật
chua(){const c=lop({R:3.4,tam:[0,1.2,.2]});const b=c.nv('Bi',0,.5,.08);const ban=c.vat('Bàn học',0,1.02,0,1.0);
 return(t,d)=>{const n=doan(t,0,.45*d);b.dien('đứng thở',t);b.the({vaiP:[-1.0,0,.15],khuyuP:[-1.05,0,.2],vaiT:[-1.0,0,-.15],khuyuT:[-1.05,0,-.2],than:[.10,0,0]});
  if(t<.45*d){b.mat(n<.5?'buon':'ngu');b.the({dau:[.38*abs(sin(n*PI*1.5)),0,.12*n]});}else{const v=(t-.45*d)/(.55*d);b.mat('ngumim');b.the({dau:[.18,0,.16+.05*sin(t*4)]});b.g.position.y=.34*em(v);ban.position.y=.12*em(v)*(1+.2*sin(t*9));b.mui(.05+.16*em(v)*(.75-.25*cos(t*6)));}
  c.nhin([.25-.2*t/d,1.6,4.1-.45*em(t/d)],[0,1.42+.16*em((t/d-.45)*1.8),.3],40,0,t);if(t>.4*d)c.z(0,b.noi('dau',.28,.5,.1),t,.55);};},
// 9. mẹ dắt Bi như dắt diều
dat(){const c=new Canh('Phố thị trấn',{may:{R:7,tam:[0,2,-.3]}}).an('Đèn đường','Cột điện','Dây điện phố');const m=c.nv('Mẹ',0,.6,PI/2*.72),b=c.nv('Bi – bộ đồng phục đi học',0,.2,.25).mat('ngumim'),k=c.nv('Ông hàng xóm khó tính',-1.6,-.65,.8);
 return(t,d)=>{const X=-1.35+1.0*t;m.dien('đi',t*1.05).mat('cười mỉm');m.g.position.x=X;m.the({vaiT:[-2.35,0,.15],khuyuT:[-.30,0,0]});const bx=X-.95+.12*sin(t*1.6);b.g.position.x=bx;b.bay(t,3.75+.10*sin(t*2.2),'nam',-1);b.mui(.04+.09*(.5-.5*cos(t*5)));k.dien('đứng thở',t).mat('ngo');k.the({dau:[-.5,.25,0]});
  c.day(m.noi('banT',0,-.05,.05),b.noi('goiT',0,-.2,.03),-.10,.022,'#e0503a');c.nhin([X+.25,1.7,6.9],[X-.35,2.35,0],46,.02*sin(t*2),t);nhinBay(c,b,0,t,.85);};},
// 10. cận Bi bay trên mái nhà, chim đậu bụng
datGan(){const c=new Canh('Phố thị trấn – phố cổ mái ngói',{may:{R:5,tam:[0,3.4,-.3]}});const b=c.nv('Bi – bộ đồng phục đi học',0,0,.1).mat('ngu');const s=c.con('Chim sẻ');s.g.traverse(o=>{});s.g.scale.setScalar(.62);
 return(t,d)=>{const X=-.35+.55*t;b.g.position.x=X;b.bay(t,4.0,'nam',1);b.mui(.05+.12*(.5-.5*cos(t*5)));const p=b.noi('than',.26,.18,.02);s.g.position.set(p.x+.05,p.y+.02,p.z);s.g.rotation.y=.5+.5*sin(t*4);c.day(V(X+1.4,1.2,1.0),b.noi('goiT',0,-.2,.03),-.15,.02,'#e0503a');c.nhin([X+.1,4.25,3.9],[X+.02,4.02,-.2],42,-.03,t);nhinBay(c,b,0,t,.7);};},
// 11. diều mắc ngọn cây
dieu(){const c=lang();const M=c.nv('Mít, em gái Bi',-.15,1.15,.15);
 return(t,d)=>{const k=em(doan(t,.32*d,.80*d));M.dien('khóc',t);if(t>.25*d){M.the({vaiT:[-2.6,0,.25],khuyuT:[0,0,0],dau:[-.35,0,0],than:[0,0,0]});}
  c.nhin([.2,tron(1.15,2.6,k),tron(4.3,4.6,k)],[0,tron(1.05,4.75,k),tron(1,-1.6,k)],tron(40,44,k),0,t);c.D.rotation.z=.18+.10*sin(t*6);};},
// 12. cả làng bó tay
botay(){const c=lang();const L=[c.nv('Bác trưởng thôn',-.95,.55,.3),c.nv('Tí, bạn thân',-.05,1.25,PI),c.nv('Thầy Nghiêm',.95,.45,-.3),c.nv('Mẹ',.15,-.25,0)];
 return(t,d)=>{L[0].dien('gật và lắc đầu',1+t%.99).mat('đau');L[0].the({vaiP:[-.5,0,-.75],khuyuP:[-1.2,0,-.6],vaiT:[-.5,0,.75],khuyuT:[-1.2,0,.6]});L[1].dien('nhảy',t*1.15);L[1].g.rotation.y=PI+.2;L[2].dien('nhìn quanh',t*1.4).mat('nghi ngờ');L[3].dien('ngạc nhiên lùi lại',.4).mat('ngo');L[3].the({dau:[-.4,0,0]});
  c.nhin([.3-.4*t/d,1.5,6.7-.3*t/d],[0,1.95,-.2],46,0,t);c.D.rotation.z=.18+.08*sin(t*5);};},
// 13. Bi ngáp rồi khò
ngap(){const c=lang();const b=c.nv('Bi',0,1.0,.05),m=c.nv('Mít, em gái Bi',-.95,.35,.45),e=c.nv('Bác trưởng thôn',1.1,.1,-.35);
 return(t,d)=>{const a=.36*d,g=.70*d;m.dien('đứng thở',t).mat('khóc');e.dien('đứng thở',t+1).mat('nghi ngờ');
  if(t<a){b.dien('đứng thở',t).mat('ngo');b.the({dau:[-.42*em(t*5),0,0]});}
  else if(t<g){const n=(t-a)/(g-a);b.dien('đứng thở',t).mat('ngap');const h=em(n*2.2);b.the({dau:[-.30,0,.08*sin(n*6)],vaiP:[0,0,-.12-2.5*h],vaiT:[-1.5*h,0,.12],khuyuP:[0,0,-.5*h],khuyuT:[-1.9*h,0,-.45*h],than:[-.14*h,0,0]});}
  else{const n=(t-g)/(d-g);b.dien('đứng thở',t).mat('ngu');b.the({dau:[.34*nay(n*2.4),0,.14],vaiP:[.05,0,-.12],vaiT:[.05,0,.12],than:[.10,0,0]});b.mui(.125*nay(n*1.6));b.g.position.y=.22*em(n)**2;c.z(0,b.noi('dau',.25,.5,.1),t,.6);}
  c.nhin([.12,1.42,tron(4.3,3.75,em(t/d))],[0,1.45+.12*doan(t,g,d),.6],40,0,t);};},
// 14. bay vèo
veo(){const c=lang();const b=c.nv('Bi',.1,1.0,.05).mat('ngu'),m=c.nv('Mít, em gái Bi',-.95,.35,.45),e=c.nv('Bác trưởng thôn',1.1,.1,-.35);
 return(t,d)=>{const v=em(t/d*1.05),y=1.1+4.0*v*v*(.4+.6*v);b.bay(t*2,y,'dung',.4);b.the({vaiP:[.35,0,-.25],vaiT:[.35,0,.25],dau:[.28,0,.1]});b.mui(.10);for(const k of[m,e]){k.dien('đứng thở',t).mat('ngo');k.the({dau:[-.6*v,0,0],vaiP:[-.9*v,0,-.7*v],vaiT:[-.9*v,0,.7*v]});}
  c.nhin([.25,tron(1.0,3.6,v),4.6],[.05,tron(1.35,y+.25,.92),0],46,.05*sin(t*9)*(1-v),t);c.bui(doan(t,0,.6),.1,-.05,1,20,1.0,.18);c.nhanh=v;c.gio(t,b.g.position.x,y);};},
// 15. gỡ diều
go(){const c=lang();const b=c.nv('Bi',.55,.25,-.25).mat('ngumim');const goc=c.D.parent;
 return(t,d)=>{const n=em(doan(t,0,.42*d)),r=doan(t,.45*d,d);b.bay(t*1.5,tron(3.6,5.05,n)+.35*em(r),'dung',.5);b.the({vaiP:[-1.9*n,0,-.35],khuyuP:[-.15,0,0],dau:[.18,.1,.15]});b.mui(.05+.09*(.5-.5*cos(t*5)));
  if(r>0){if(c.D.parent===goc){b.cam(c.D);c.D.position.set(0,-.12,.10);c.D.scale.setScalar(.95/b.ti);}c.D.rotation.set(1.6,0,.15+.12*sin(t*8));}else c.D.rotation.z=.18+.16*sin(t*18)*n;
  c.la(r,-.05,5.2,-.4);c.nhin([.65,5.0+.2*r,4.4],[.18,4.95+.3*r,-.4],42,0,t);c.z(0,b.noi('dau',.28,.5,.1),t,.6);};},
// 16. cả làng vỗ tay
votay(){const c=lang();const L=[c.nv('Mít, em gái Bi',-.12,1.55,.05),c.nv('Bác trưởng thôn',-.98,.55,.25),c.nv('Mẹ',.95,.5,-.25),c.nv('Tí, bạn thân',-.62,1.25,.2),c.nv('Thầy Nghiêm',.05,-.15,0),c.nv('Cốm, bạn mới chuyển đến',.66,1.3,-.2)];L.forEach(v=>v.mat('vui'));
 return(t,d)=>{L.forEach((v,i)=>{v.dien('vỗ tay',t*1.25+i*.37,1);v.the({dau:[-.22,0,.08*sin(t*9+i)]});v.g.position.y=.10*abs(sin(t*8+i*1.3));});c.nhin([.35-.5*t/d,1.0,5.3-.5*em(t/d)],[0,1.42,.2],46,.012*sin(t*31),t,1);c.giay(t);};},
// 17. sóng tiếng vỗ dội tới Bi
doi(){const c=lang();const b=c.nv('Bi',0,.3,-.05).mat('ngu');b.cam(c.D);c.D.position.set(0,-.12,.10);c.D.scale.setScalar(.95);
 return(t,d)=>{const r=.03+.10*em(t/d);b.bay(t,5.4,'dung',.4);b.the({vaiP:[-1.9,0,-.4],khuyuP:[-.15,0,0]});c.D.rotation.set(1.6,0,.15+.1*sin(t*9));b.g.position.x=r*sin(t*47);b.g.position.y+=r*.6*sin(t*39);b.mui(.15+.03*sin(t*50)*em(t/d));if(t>.62*d)b.mat(sin(t*40)>0?'buon':'ngu');c.song(V(0,3.9,.3),t);c.nhin([.2,5.1,4.1-.5*em(t/d)],[.02,5.55,0],44,.02*sin(t*37)*em(t/d),t);};},
// 18. tỉnh ngủ mất rồi
tinh(){const c=lang();const b=c.nv('Bi',0,.3,-.02).mat('tinh');b.cam(c.D);c.D.position.set(0,-.12,.10);c.D.scale.setScalar(.95);
 return(t,d)=>{const g=.55*d;b.bay(.6,5.5,'dung',0);b.q.rotation.set(0,0,0);b.p.g.rotation.set(0,0,0);b.the({than:[0,0,0],vaiP:[-1.9,0,-.4],khuyuP:[-.15,0,0],vaiT:[-.3,0,1.1],khuyuT:[-.6,0,0],chanP:[0,0,-.1],chanT:[0,0,.1],goiP:[.1,0,0],goiT:[.1,0,0],dau:[t<g?0:.30*em((t-g)*6),0,0]});c.D.rotation.set(1.6,0,.15);
  b.mat(t<g?'tinh':'nhinXuong');b.mui(t<.09?.17+t*.8:0);const n=nay(doan(t,.05,.35));c.nhin([.05,5.75,tron(4.6,2.55,n)],[0,5.72,0],38,0,t,.4);};},
// 19. rơi
roi(){const c=lang();const b=c.nv('Bi',0,.9,-.05).mat('gao');b.cam(c.D);c.D.position.set(0,-.12,.10);c.D.scale.setScalar(.95);const R=c.vat('Đống rơm',0,.9,0,1.05);const m=c.nv('Mít, em gái Bi',-1.35,1.35,.6).mat('sợ');
 return(t,d)=>{const h=.62*d,n=t/h;if(t<h){const y=5.6-4.3*n*n;b.bay(t,y,'dung',0);b.q.rotation.set(.15,0,.35*sin(t*9));b.the({vaiP:[-2.6+.5*sin(t*32),0,-.6],vaiT:[-2.6-.5*sin(t*32),0,.6],chanP:[-.7*sin(t*30),0,-.2],chanT:[.7*sin(t*30),0,.2],dau:[-.1,0,0]});c.D.rotation.set(1.6,0,.3*sin(t*20));R.scale.setScalar(1.05);}
  else{const k=(t-h)/(d-h);b.g.visible=false;const s=1-.32*Math.exp(-k*5)*cos(k*16);R.scale.set(1.05*(2-s),1.05*s,1.05*(2-s));c.manh(k*.8+.02,0,1.0,.9,46);c.bui(k*.9+.02,0,.1,.9,34,1.9,.6);}
  m.dien('ngạc nhiên lùi lại',.5).mat(t<h?'ngo':'sợ');m.the({dau:[t<h?-.5*(1-n):.05,0,0]});const S=t<h?0:.09*Math.exp(-(t-h)*9);c.nhin([.2+S*sin(t*70),tron(3.0,1.5,em(n)),6.6],[-.1,tron(3.6,1.45,em(n))+S*cos(t*63),.6],46,S*.4*sin(t*50),t,.5);};},
// 20. chân thò khỏi đống rơm; Mít ngáp, gật, bay
ket(){const c=lang();c.vat('Đống rơm',.55,.6,0,1.05);const b=c.nv('Bi',.52,.75,.1).mat('ngu'),m=c.nv('Mít, em gái Bi',-.62,1.6,.25).mat('vui');c.D.scale.setScalar(.8);
 return(t,d)=>{b.dien('đứng thở',0,1);b.q.rotation.set(PI-.12,.3,.12);b.g.position.y=.40;const w=sin(t*11)*Math.exp(-t*.9);b.the({chanP:[-.35*w-.1,0,-.22],chanT:[.35*w-.25,0,.25],goiP:[.5+.3*w,0,0],goiT:[.7-.3*w,0,0]});
  const f=em(t/(.42*d));c.D.position.set(.55+.35*(1-f)*sin(t*6),tron(3.6,1.62,f),1.12);c.D.rotation.set(-.9*f,.2,.5*(1-f)*cos(t*6)+.25);
  const a=.34*d,g=.60*d;if(t<a){m.dien('cười ôm bụng',t);m.mat('vui');}else if(t<g){m.dien('đứng thở',t).mat('ngap');m.the({vaiT:[-1.6,0,.1],khuyuT:[-1.9,0,-.4],dau:[-.22,0,0]});}else{const v=(t-g)/(d-g);m.mat('ngu').bay(t,.72+1.9*em(v)*v,'dung',.8);m.mui(.10*em(v*2));c.z(0,m.noi('dau',.2,.5,.1),t,.7);}
  c.nhin([0,1.4,6.0-.3*em(t/d)],[.02,1.5+.35*em(doan(t,g,d)),.4],45,0,t);};},
};
// lớp học có trần gỗ xanh để thấy rõ chỗ thầy dính lên
function lop(may){const c=new Canh('Lớp học',{may}).an('Quạt trần');c.sc.traverse(m=>{if(m.name==='tran'&&m.material){m.material=m.material.clone();m.material.color.set('#8fc3d6');m.material.emissive?.set('#8fc3d6');m.material.emissiveIntensity=.22;}});let q='b 6.5,.14,.12@0,2.96,-2.42:#fff3dc';for(let i=-3;i<4;i++)q+=`;b .10,.07,6.6@${i*.95},3.03,.7:#6fa9be`;c.sc.add(dung(q));return c;}
// đường làng có cây to giữa khung và con diều mắc trên ngọn; dùng chung cho các cảnh sau
function lang(){const c=new Canh('Đường làng',{may:{R:7.5,tam:[0,2.6,-.4]}}).an('Cây cổ thụ','Đống rơm');c.vat('Cây cổ thụ',.05,-2.35,25,1.32);
 c.D=vat('Con diều');c.D.position.set(.05,4.75,-.65);c.D.rotation.set(-.15,.12,.18);c.D.scale.setScalar(1.15);c.sc.add(c.D);
 const la=new THREE.SphereGeometry(1,8,6),mL=new THREE.MeshStandardMaterial({roughness:.85}),mG=new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.75}),kh=new THREE.BoxGeometry(1,1,1);
 c.la=(u,x,y,z)=>{if(u<=0)return;hat(c,34,la,mL,(i,r)=>({p:[x+(r()-.5)*2.4+.3*sin(u*7+i),y+.6-r()*.9-2.6*u*(.5+r()),z+(r()-.2)*1.3],s:[.10,.014,.055],r:[sin(u*9+i),i+u*6,cos(u*8+i)],c:['#4f9d35','#6cb840','#8fce55'][i%3]}),4);};
 c.gio=(t,x,y)=>hat(c,26,kh,mG,(i,r)=>{const L=.5+r()*1.2,k=(t*2.4+r())%1;return{p:[x+(r()-.5)*3.4,y+2.6-k*5.6,-.6+(r()-.5)*2],s:[.018,L,.018]};},6);
 c.giay=t=>hat(c,60,kh,mL,(i,r)=>{const k=(t*.42+r())%1;return{p:[(r()-.5)*4.2+.2*sin(t*5+i),4.2*(1-k)-.2,(r()-.3)*2.6],s:[.075,.012,.05],r:[t*7+i,i,t*5],c:['#ff5d5d','#ffd23e','#46c7d8','#7ed957','#ff8ab0'][i%5]};},7);
 return c;}
