// Inserts for the 921–930 shot list. All positions are in scene space.
import {THREE as T,vat,SV,chu3D} from '../phim/may-phim.js';
const {sin,cos,PI,abs,min,max}=Math;
const ease=x=>{x=max(0,min(1,x));return x*x*(3-2*x)};
const cream=0xfff3cc,blue=0x127fc9,gold=0xffbd27,red=0xe72939,ink=0x162740;
export function prepare(q){
 const i=q.i,n=q.tap;
 if(i>=q.end)return;
 // Keep important props visible even on shots previously framed as a face close-up.
 if(q.may.kieu==='can'&&(
   (n===921&&(i<=4||i>=11&&i<=36||i>=45&&i<=59))||
   (n===922&&(i<=13||i>=54))||(n===923&&(i<=2||i>=49&&i<=53))||
   (n===924&&(i<=2||i>=51&&i<=58))||
   (n===925&&(i<=4||i>=23&&i<=32||i>=56))||
   (n===926&&i>=23)||(n===927&&(i<=5||i>=60))||
   (n===928&&i<=34)||(n===929&&i<=30)||(n===930&&(i<=5||i>=42))
 ))q.may={kieu:'trung'};
 if(n===921&&i>=5&&i<=9) q.mon[0]={...q.mon[0],ma:'BO',ten:'Bố',d:'ngồi'};
 if(n===921&&i===10) q.mon=q.mon.filter(m=>m.ma!=='BO');
 if(n===921&&i>=49&&i<=51) q.mon[1]={...q.mon[1],ma:'MI',ten:'Mít, em gái Bi'};
 if(n===921&&i===61) q.mon.push({...q.mon[0],x:0,z:-.35,ma:'BO',ten:'Bố'});
 if(n===926&&((i>=23&&i<=53)||i>=60&&i<=64)){
   q.mon=q.mon.filter(o=>o.loai==='nv');
   if(i>=28&&i<=53)q.mon.sort((a,b)=>Number(b.ma==='BI')-Number(a.ma==='BI'));
   q.mon.push({loai:'con',ten:'Vịt',x:0,z:.45,r:20,k:1.12,f:[]});
   if([28,29,31,42,45,46,49,51,53].includes(i)){q.mon.push({...q.mon[1],ma:'BR',ten:'Bà bán rau',x:.95,z:-.35,d:'đi'});q.mon[0].x=-.31;q.mon[1].x=.39}
 }
 if(n===929&&i>=54&&i<=57)q.mon[1]={...q.mon[1],ma:'BO',ten:'Bố'};
}
export function insert(c,M,q){
 const n=q.tap,i=q.i;
 if(!(n>=921&&n<=930)||i>=q.end)return ()=>{};
 const group=new T.Group();c.sc.add(group);
 const anim=[],geo=[new T.BoxGeometry(),new T.SphereGeometry(.5,24,14),new T.CylinderGeometry(.5,.5,1,28),new T.TorusGeometry(.5,.058,8,36)];
 const paint=color=>new T.MeshStandardMaterial({color,roughness:.57});
 function add(o,x,y,z,parent=group){parent.add(o);o.position.set(x,y,z);return o}
 function mesh(k,x,y,z,w,h,b,m,parent){const a=add(new T.Mesh(geo[k],paint(m)),x,y,z,parent);a.scale.set(w,h,b);a.castShadow=true;return a}
 const box=(...a)=>mesh(0,...a),oval=(...a)=>mesh(1,...a),ring=(x,y,z,r,m)=>mesh(3,x,y,z,r,r,r,m);
 const actor=k=>M.find(m=>m.o.ma===k),prop=M.find(m=>m.o.loai==='vat');
 const on=(...ids)=>ids.includes(i),range=(a,b)=>i>=a&&i<=b;
 function asset(name,x,y,z,w,animal=false){
   const a=animal?SV[name]().g:vat(name),b=new T.Box3().setFromObject(a),d=b.getSize(new T.Vector3()),k=w/max(d.x,d.y,d.z,.01);
   const g=add(new T.Group(),x,y,z);g.add(a);a.scale.multiplyScalar(k);a.position.sub(b.getCenter(new T.Vector3()).multiplyScalar(k));return g
 }
 const hide=()=>{if(prop)prop.g.visible=false};
 const move=(o,x0,y0,x1,y1)=>anim.push((u,t)=>{o.position.x=x0+(x1-x0)*u;o.position.y=y0+(y1-y0)*u+.2*sin(PI*u);o.rotation.z=-u*PI*2});
 if(n===921){
  if(on(9,21,51)){
   const flash=oval(0,1,.85,.08,.08,.08,cream);flash.material.emissive.setHex(0xfffaea);
   anim.push(u=>flash.scale.setScalar(.01+.49*Math.pow(sin(PI*u),10)));
  }
  const dad=actor('BO');
  if(dad&&(i<=4||range(11,51))){
   hide();const x=dad.o.x*.73,z=.38;
   box(x,1,z,.9,1.25,.04,0x165a78);box(x,1,z+.025,.83,1.17,.03,0xe2faff);
   for(const s of [-1,1])box(x,.99+s*.585,z+.2,.9,.06,.08,gold);
   anim.push((u,t)=>{const g=dad.g;g.scale.set(.54,.54,.12);g.position.set(x+.045*sin(4*t),.46,z+.12);g.rotation.set(0,0,.045*sin(t*4));if(i===51){g.scale.lerp(new T.Vector3(1,1,1),u);g.position.y*=1-u;g.position.z+=u*.3}});
  }
  if(range(45,50)||range(56,59)){
   hide();const page=add(new T.Group(),.04,.96,.86);
   box(0,0,0,.52,.66,.02,cream,page);
   for(const [s,str] of [[1,'0'],[-1,'10']]){
    const k=add(chu3D(str,'#db2539',{co:.22,day:.015}),0,.075,.024*s,page);k.rotation.y=s<0?PI:0;
   }
   anim.push((u,t)=>page.rotation.y=(i===56?u:i>56?1:0)*PI+.09*sin(t*3));
  }
 }
 if(n===922&&(on(0,1,4,5,7,8,9,10,11,12,13,16,17,18,22,26,30,31,35,36,38,41,42,46)||range(54,62))){
  hide();box(0,1.6,-.45,1.93,1.18,.08,0x824421);box(0,1.6,-.395,1.83,1.08,.04,0x084841);
  const count=i>=55?3:1;
  if(count===3) {
   group.position.z=.99;group.position.y=-.56;
   group.scale.set(.76,.83,1);
  }
  for(let j=0;j<count;j++)oval((j-(count-1)/2)*.51,1.8,-.33,.11,.11,.06,cream);
  if(i!==54&&i!==55){
   const ball=asset('Quả bóng đá',0,.25,.25,.38);
   anim.push((u,t)=>{let r=on(17,18,46)?1-u:on(0,8,22,30,35,38)?u:1;
    ball.position.set(count===3?.52*sin(4*t-1.57):.18*(1-r),count===3?1.64+.18*abs(sin(4*t)):.23+1.41*r,.37-.47*r);ball.rotation.z=t*3});
   if(range(10,13))move(asset('Đồng hồ treo tường',0,0,.03,.45),.84,2,.12,1.46);
   if(range(38,42))for(const s of [-1,1])move(ring(0,0,.14,.24,ink),s*.75,.25,s*.22,1.35)
  }
 }
 if(n===923&&range(44,49)){
  hide();box(0,.92,.73,.82,.39,.06,ink);
  add(chu3D('2 : 2','#ffcc34',{co:.16,day:.014}),0,.92,.78);
 }
 if(n===923&&on(0,1,5,6,12,13,14,19,20,21,23,24,25,26,27,28,36,37,38,50,51,52,53,64)){
  hide();const ball=asset('Quả bóng đá',0,.2,.55,.32);
  const finish=on(52,53,64);
  for(const s of [-1,1]){
   box(.93*s,.02,.54,.046,.035,2.36,cream);
   const rim=ring(.93*s,.48,.52,.75,0x2ce9f4);rim.rotation.y=1.1;
   anim.push((u,t)=>rim.scale.setScalar(.70+.12*sin(6*t)))
  }
  if(finish)asset('Khung thành',0,.58,-.85,1.86);
  const trail=Array.from({length:6},(_,j)=>oval(0,0,.5,.11-j*.013,.11-j*.013,.11-j*.013,gold));
  const roll=(a,u,t)=>{const h=on(19,20,21)?.46:.22;
   if(finish)a.position.set(-.94+.97*u,.2+.26*sin(PI*u),.92-1.76*u);
   else a.position.set(1.94*((t*(range(23,28)?1.45:on(13,14)?.4:.8)+.5)%1)-.97,h+.09*abs(sin(6*t)),.56+(i===51?u*.38:0))};
  anim.push((u,t)=>{roll(ball,u,t);ball.rotation.z=-9*t;trail.forEach((a,j)=>roll(a,max(0,u-.042*(j+1)),max(0,t-.035*(j+1))))});
 }
 if(n===924&&(on(0,1,2,13,14,15,16,18,24,25,26,27,30,33,37,38,39)||range(51,58))){
  hide();const scoop=i>=51;
  for(const s of [-1,1]){
   const g=add(new T.Group(),0,.84,.77);g.rotation.z=.11*s;
   oval(.205*s,0,0,.41,.40,.40,0xd17a22,g);
   const cut=mesh(2,0,0,.02,.41,.07,.4,0xd6862a,g);cut.rotation.z=PI/2;
   const core=oval(-s*.04,0,.02,.05,.34,.34,cream,g);
   anim.push((u,t)=>{g.position.x=s*(.08+.24*(scoop?1:u));g.rotation.y=s*(scoop?1:u)*1.20;core.scale.y=core.scale.z=.32*(scoop?1-u*.68:1-u*.97)});
  }
  if(scoop){
   const spoon=add(new T.Group(),0,.89,.93);oval(0,0,0,.26,.07,.18,0xbccde1,spoon);box(.22,.035,0,.39,.03,.05,0xbccde1,spoon);oval(0,.08,0,.23,.16,.17,cream,spoon);
   anim.push((u,t)=>{spoon.position.y=.8+.49*u;spoon.rotation.z=.25-.45*u});
  }else for(let j=0;j<10;j++){let crumb=oval(0,0,.95,.025,.034,.023,gold);anim.push((u,t)=>{crumb.position.x=.38*sin(j*3)*u;crumb.position.y=.9+sin(PI*u)*.19-u*u*(.45+.035*j)})}
 }
 if(n===925&&(on(0,1,2,10,11,12,13,14,15,16,23,24,25,26,27,28,29,30,31,32,40,41,42,43,44,46,47,48)||range(56,65))){
  hide();const seat=i<25||i>=62,dx=seat?.34:.59;
  const wood=0xb05c2f,top=seat?.64:.85;
  const plank=box(0,top,.66,dx*2,.10,.56,wood);
  if(seat)box(0,top+.26,.41,.65,.49,.08,wood);
  for(const s of [-1,1])for(const j of [-1,1]){
   const leg=box((dx-.055)*s,top/2,.66+j*.21,.09,top,.09,wood);
   if(s===1&&j===1&&seat)anim.push(u=>{const a=i>=62?.02:i>=12&&i<=16?u:1-u;leg.scale.y=max(.01,a*top);leg.position.y=top-leg.scale.y/2});
  }
  if(range(56,61))box(0,.42,.93,.11,.84,.11,wood);
  if(i>=62)asset('Nạng',.39,.4,.96,.84).rotation.z=-.16;
  group.position.y=.18;const yarn=oval(-.55,.26,1,.28,.28,.28,red);
  anim.push((u,t)=>{if(!seat&&i<50){plank.scale.x=.04+dx*2*(i>=40?u:1-u);plank.position.x=plank.scale.x/2-dx}
   yarn.position.x=-.48+.13*sin(3*t);c.day(yarn.position.clone().add(group.position),new T.Vector3(.29,top+.18,.9),.25,.018,'#de263d')});
 }
 if(n===926&&(range(23,53)||range(60,64))){
  const duck=M.find(m=>m.o.loai==='con'),line=M.filter(m=>m.a);
  if(!duck)return ()=>{};
  const order=i<39?[duck,...line]:[line[0],duck,...line.slice(1)];
  order.forEach((m,j)=>anim.push((u,t)=>{
   const f=(t-.32*j)*4.7,g=m.g,hop=range(45,53),right=i>=39;
   const z=g.position.z;
   g.position.x=(right?1:-1)*((order.length-1)*.30-.60*j+u*.24-.12);
   g.position.z=z+(order.length-1-j)*.08+(m===duck?.33:0);
   g.rotation.y=right?.92:-.92;g.rotation.z=.13*sin(f);
   g.position.y+=(hop?.26:.065)*max(0,sin(f))+(m===duck?.035:0);
   if(i>=60)g.rotation.y=.1;
  }));
 }
 if(n===927&&(on(0,1,2,5,6,7,11,12,13,14,17,18,19,20,21,24,28,29,30,31,32,33,36,37,38,43,44,48,50,51,56,57,60)||range(62,67))){
  hide();const x=0,y=.84,z=.77;
  box(x,y,z,.67,.24,.46,0xff9834);box(x,y+.125,z,.64,.025,.44,cream);
  for(const s of [-1,1])oval(.145*s,y+.16,z,.15,.075,.15,gold);
  const lid=add(new T.Group(),x,y+.15,z-.23);box(0,.025,.23,.71,.055,.51,0x0c9591,lid);
  const shut=on(5,11,12,13,14,44,50,51,60,62,63),noisy=on(0,1,2,18,19,20,30,31,37,38,43,64,65);
  anim.push((u,t)=>{lid.rotation.x=(shut?1-u:u)*1.56;lid.rotation.z=noisy?.035*sin(28*t):0});
  if(noisy)for(let j=0;j<3;j++){const r=ring(0,1,1,.12,[red,gold,0x27d7ff][j]);anim.push((u,t)=>{
    const v=(t*1.35+j/3)%1;r.scale.setScalar(.12+v*.53);r.position.y=1.04+v*.57;r.visible=v<.92;r.rotation.x=1.07
  })}
 }
 if(n===928&&(i<3||range(7,34)||range(41,45)||range(49,54)||range(61,65))){
  hide();box(0,.63,.75,1.5,.09,.69,0x955329);
  for(const s of [-1,1]){
   oval(s*.39,.79,.8,.56,.3,.52,0x1572a0);
   const broth=oval(s*.39,.90,.8,.49,.067,.47,0xc37227);
   for(let j=0;j<4;j++){const r=ring(s*.39,.94+.01*j,.8,.39-j*.052,cream);r.rotation.x=PI*.42;
    anim.push((u,t)=>{const a=i<35?(s===1?u:1-u):.95;r.scale.setScalar((.39-j*.052)*(.12+.88*a));r.rotation.y=.09*sin(t*4+j);broth.position.y=.875+.035*a})}
  }
  if(i<35)anim.push((u,t)=>{c.day(new T.Vector3(-.4,.94,.79),new T.Vector3(.4,.94,.79),-.58-.12*sin(4*t),.022,'#fff4c9')});
  if(i===0||i>=41){
   box(0,.81,1.13,1.33,.1,.045,gold);
   for(let j=0;j<21;j++)box((j-10)*.062,.835,1.16,.011,j%5===0?.072:.034,.01,ink);
   if(i===65)box(0,1.07,.95,1.29,.046,.048,0x2bba42).rotation.z=.18
  }
 }
 if(n===929){
  const dad=actor('BO');
  if(i<=5||range(8,12)||range(29,39)){
   hide();const bike=asset('Xe máy',0,.54,.6,1.26);bike.rotation.y=1.2;
   const cloth=box(0,.92,1,.39,.29,.05,cream),parts=[];
   bike.traverse(o=>{if(o.isMesh&&o.material?.color){const m=o.material.color;if(m.r>m.b*1.35&&m.r>m.g*1.15||m.r>.54&&m.g>.54&&m.b>.54){o.material=o.material.clone();parts.push(o.material)}}});
   anim.push((u,t)=>{const a=i>=29?u:1-u;for(const m of parts)m.color.setHex(0xffffff).lerp(new T.Color(red),a);
    cloth.position.x=-.44+.89*u;cloth.material.color.setHex(red).lerp(new T.Color(cream),a)})
  }
  if(dad&&range(12,29)){
   const stripe=box(0,0,0,.51,.16,.07,red);
   anim.push((u,t)=>{stripe.position.copy(dad.a.noi('than',0,.035,.19));stripe.quaternion.copy(dad.a.J.than.getWorldQuaternion(new T.Quaternion()));stripe.scale.x=i===29?.52*(1-u):.52})
  }
  if(dad&&i>=54)for(const k of [-1,1]){
   const tip=oval(0,0,0,.26,.075,.095,k<0?blue:gold);
   anim.push((u,t)=>{tip.position.copy(dad.a.noi('dau',k*.106,.092,.465));tip.rotation.z=k*.18+.11*sin(8*t);tip.scale.x=.25*(i===54?u:1)})
  }
 }
 if(n===930&&(i<=4||range(12,16)||range(24,34)||range(42,51)||range(59,64))){
  hide();for(const m of M)if(m.o.loai==='con')m.g.visible=false;
  box(0,.085,1.18,3.05,.08,1.12,0x2baeb8);
  for(let j=0;j<3;j++){
   const ripple=ring(-.4,.14+j*.012,1,.23,0x8cddec);ripple.rotation.x=PI/2;
   anim.push((u,t)=>ripple.scale.setScalar(.20+.66*((t*.8+j/3)%1)));
  }
  const fish=asset('Cá',-.42,.25,1,.52,true),trash=range(42,51);
  const b=trash?add(new T.Group(),0,0,0):asset(i>=59?'Bát đũa':range(12,16)?'Ổ bánh mì':'Đôi dép tổ ong',0,0,.66,.43);
  if(trash){mesh(2,0,0,0,.14,.31,.14,0x59daee,b);mesh(2,0,.17,0,.09,.05,.09,blue,b);ring(-.36,.31,1,.59,0x45bf8b).rotation.x=1.1;box(-.61,.28,1,.63,.05,.05,0x835231).rotation.z=.3}
  anim.push((u,t)=>{fish.position.x=-.47+.12*sin(t*4);fish.position.y=.24+.06*cos(6*t);fish.rotation.y=1.1+.28*cos(7*t);
   b.position.set(.5-.82*u,.76+.12*sin(u*PI)-.46*u,.88);b.rotation.z=trash?4*u:.3*u;
   c.day(fish.position,b.position,.06,.008,'#ffeeb2')});
 }
 return t=>{for(const f of anim)f(ease(t/q.giay),t)};
}
