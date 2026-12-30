// Máy dựng phim: diễn viên biết ngủ bay, dây, chữ Z, bụi, máy quay có nhịp thở. Mỗi cảnh quay là {giay?, mo(){...}} trả về hàm ve(t,d).
import * as L from '../tai-san/kho/loi.js';
import {canhQuay} from '../tai-san/kho/canh-quay.js';
import {VAI} from '../tai-san/kho/dan-vai.js';
import {SV} from '../tai-san/kho/con-vat.js';
import {DONGTAC,BIEUCAM} from '../tai-san/kho/nhan-vat.js';
import {veMat} from '../tai-san/kho/nguoi.js';
import {vat} from '../tai-san/kho/boi-canh.js';
import {hat,chu3D,quang,HU} from '../tai-san/kho/hieu-ung.js';
import {NLUC,DIEN} from '../tai-san/kho/dai/kho-dai.js';   // nối 1.434 món hình của kho phim dài vào các bảng tra
export {L,vat,hat,chu3D,quang,SV,HU,NLUC,DIEN};
export const {THREE,dung,rng}=L;
export const {sin,cos,PI,min,max,abs}=Math;
export const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z);
export const kep=(x,a=0,b=1)=>min(b,max(a,x)),em=t=>{t=kep(t);return t*t*(3-2*t);},doan=(t,a,b)=>kep((t-a)/(b-a)),nay=t=>{t=kep(t);return 1+2.7*(t-1)**3+1.7*(t-1)**2;},tron=(a,b,k)=>a+(b-a)*k;
export const MAT={...BIEUCAM,ngu:{mat:.05,mieng:'ngu',may:-.15},ngumim:{mat:.05,mieng:'cuoi',may:-.1},buon:{mat:.42,mieng:'long',may:-.2,mayNghieng:.12},ngap:{mat:.05,vui:true,mieng:'ngap',may:.7},tinh:{mat:1.12,mieng:'o',may:1.25,nhin:[0,0]},nhinXuong:{mat:1.1,mieng:'run',may:1.1,mayNghieng:.3,nhin:[0,.9],them:['moHoi']},gao:{mat:1.1,mieng:'gao',may:1.2,mayNghieng:.32,nhin:[0,.3]},vui:{mieng:'cuoiTo',matKieu:'cung',may:.6},ngo:{mieng:'o',may:.9,nhin:[0,-.9]},ngoCuoi:{mieng:'cuoiTo',may:.8,nhin:[0,-.9]}};
const bong=new THREE.MeshPhysicalMaterial({color:'#bfe8ff',roughness:.05,transparent:true,opacity:.55,clearcoat:1,depthWrite:false,emissive:'#7fc8ff',emissiveIntensity:.18});
const cau=new THREE.SphereGeometry(1,20,14);
export class Nv{
 constructor(sc,ten,x=0,z=0,ry=0){this.p=VAI[ten]();this.J=this.p.J;this.ti=this.J.dau.getWorldPosition(V()).y/1.03;this.g=new THREE.Group();this.q=new THREE.Group();this.tam=.85*this.ti;this.q.position.y=this.tam;this.q.add(this.p.g);this.p.g.position.y=-this.tam;this.g.add(this.q);this.g.position.set(x,0,z);this.g.rotation.y=ry;sc.add(this.g);this.k=new Map();this.b=new THREE.Mesh(cau,bong);this.b.visible=false;this.J.dau.add(this.b);}
 mat(ten){if(this.m===ten)return this;this.m=ten;const v=this.J.matVe;if(!this.k.has(ten)){const e=typeof ten==='string'?MAT[ten]:ten;this.k.set(ten,L.tex(veMat({...(this.p.o?.mat||{}),matKieu:undefined,vui:false,them:[],...e})));if(!this.rieng){v.material=v.material.clone();this.rieng=1;}}v.material.map=this.k.get(ten);v.material.needsUpdate=true;return this;}
 dien(ten,t,giuMat){const r=DONGTAC[ten](this.J,t)||{};const g=this.p.g;g.position.set(r.x||0,(r.y||0)-this.tam,r.z||0);g.rotation.set(r.rx||0,r.ry||0,r.rz||0);this.q.rotation.set(0,0,0);if(typeof r.cam==='string'&&!giuMat)this.mat(r.cam);return this;}
 the(o){for(const k in o)this.J[k].rotation.set(...o[k]);return this;}
 // ngủ bay: y là cao độ tâm người; kieu 'dung' nghiêng nghiêng, 'nam' nằm nghiêng quay mặt ra, 'sap' úp xuống đất
 bay(t,y,kieu='dung',s=1){DONGTAC['lơ lửng'](this.J,t);this.p.g.position.set(0,-this.tam,0);this.p.g.rotation.set(0,0,0);const a=sin(t*1.7),b=sin(t*1.1+1);
  if(kieu==='nam'){this.the({than:[.12,0,.05*a],dau:[.05,0,-.25*s+.05*a],vaiP:[-.75,0,-.25],vaiT:[-.55,0,.35+.1*a],khuyuP:[-.5,0,0],khuyuT:[-.4,0,0],chanP:[-.35,0,-.02],chanT:[-.75+.08*a,0,.05],goiP:[.55,0,0],goiT:[1.0,0,0]});this.q.rotation.set(.05*b,0,s*(1.38+.05*b));}
  else if(kieu==='sap'){this.the({than:[0,0,.04*a],dau:[.1,0,.15+.05*a],vaiP:[-1.35+.06*a,0,-.25],vaiT:[-1.35-.06*a,0,.25],khuyuP:[-.12,0,0],khuyuT:[-.12,0,0],chanP:[-1.05+.05*a,0,-.12],chanT:[-1.0-.05*a,0,.12],goiP:[.35,0,0],goiT:[.4,0,0]});this.q.rotation.set(1.5,0,0);}
  else this.q.rotation.set(.10+.04*b,0,s*(.28+.06*b));
  this.g.position.y=y-this.tam+.05*a;return this;}
 mui(r){this.b.visible=r>.004;this.b.scale.setScalar(max(r,.001));this.b.position.set(.05,.19-r*.25,.285+r*.9);return this;}
 noi(ten,x=0,y=0,z=0){return this.J[ten].localToWorld(V(x,y,z));}
 cam(o,tay='banP'){this.J[tay].add(o);return o;}
}
// một cảnh quay: bối cảnh + nhóm tạm (xóa sau mỗi khung) + máy
export class Canh{
 constructor(ten,o={}){this.k=canhQuay(ten,o);this.sc=this.k.sc;this.cam=this.k.cam;this.cam.aspect=9/16;this.g=new THREE.Group();this.sc.add(this.g);this.may={R:6.5,tam:[0,1.4,-.4],...o.may};this.zs=[];}
 an(...ten){this.k.c.g.children.forEach(c=>{if(ten.includes(c.name))c.visible=false;});return this;}
 vat(ten,x=0,z=0,ry=0,k=1,y=0){const o=vat(ten);o.position.set(x,(o.position.y||0)+y,z);o.rotation.y=ry*PI/180;o.scale.setScalar(k);this.sc.add(o);return o;}
 con(ten){const c=SV[ten]();this.sc.add(c.g);return c;}
 nv(...a){return new Nv(this.sc,...a);}
 xoa(){for(const c of[...this.g.children]){this.g.remove(c);if(c.isInstancedMesh)c.dispose();else c.traverse(m=>m.isMesh&&m.userData.tam&&m.geometry.dispose());}}
 nhin(o,n,f=42,nghieng=0,t=0,tho=1){const c=this.cam;c.position.set(o[0]+.018*tho*sin(t*1.9),o[1]+.014*tho*sin(t*2.6+1),o[2]);c.fov=f;c.up.set(0,1,0);c.lookAt(n[0]+.010*tho*sin(t*2.3+2),n[1]+.010*tho*sin(t*1.7),n[2]);if(nghieng)c.rotateZ(nghieng);c.updateProjectionMatrix();}
 day(a,b,vong=.3,r=.018,m='#d9a860'){const c=a.clone().lerp(b,.5);c.y-=vong;const e=new THREE.Mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(a,c,b),24,r,6),this.md??=new THREE.MeshStandardMaterial({color:m,roughness:.9}));e.castShadow=true;e.userData.tam=1;this.g.add(e);}
 // hiệu ứng, năng lực hoặc cảnh diễn trong kho, gọi mỗi khung theo u 0..1. o: {x,y,z,k,ry, khongNguoi:true nếu phim đã có diễn viên riêng}
 hieu(ten,u,o={}){const f=HU[ten]||NLUC[ten]||DIEN[ten];if(!f)throw Error('không có hiệu ứng '+ten);const K=(this.nhoHieu??=new Map()),k=ten+(o.i||0);if(!K.has(k))K.set(k,new Map());const S={nho:K.get(k),g:new THREE.Group(),p:null,phim:true,khongNguoi:o.khongNguoi};S.g.position.set(o.x||0,o.y||0,o.z||0);S.g.rotation.y=o.ry||0;S.g.scale.setScalar(o.k||1);f.ve(kep(u),S);this.g.add(S.g);return S;}
 z(i,p,t,k=1){while(this.zs.length<=i){const L3=[0,1,2].map(j=>{const c=chu3D('Z',['#ffffff','#bfe0ff','#ffe9a8'][j],{co:.42,day:.06,long:['#6a8af0','#5a7ae0','#ffb23e'][j]});this.sc.add(c);return c;});this.zs.push(L3);}this.zs[i].forEach((c,j)=>{const u=(t*.55+j/3)%1;c.position.set(p.x+(.18+u*.42+.07*sin(u*8))*k,p.y+(.1+u*.95)*k,p.z+.15);c.quaternion.copy(this.cam.quaternion);c.rotateZ(-.2+.3*sin(u*6+j));c.scale.setScalar(k*(.55+u*.75)*(u<.15?u/.15+.01:u>.85?(1-u)/.15+.01:1));});}
 bui(u,x,y,z,n=26,R=1.2,cao=.5,m='#e6cf9c',sd=3,co=1){if(u<=0||u>=1)return;const M=new THREE.MeshStandardMaterial({roughness:1,transparent:true,opacity:.95*(1-u*u)});hat(this,n,cau,M,(i,r)=>{const a=r()*6.28,k=.35+r()*.65,e=1-(1-u)**2.6;return{p:[x+cos(a)*R*k*e,y+.08+cao*e*(.2+r()),z+sin(a)*R*k*e],s:co*(.06+r()*.10)*(.5+e*1.1),c:m};},sd);}
 manh(u,x,y,z,n=30,m=['#e9c96f','#d2a74a','#f4dc92'],sd=5,v=2.2){if(u<=0||u>=1)return;this.mm??=new THREE.MeshStandardMaterial({roughness:.9});hat(this,n,this.gb??=new THREE.BoxGeometry(1,1,1),this.mm,(i,r)=>{const a=r()*6.28,k=.4+r()*.9,h=1.2+r()*1.9;return{p:[x+cos(a)*v*k*u,max(.02,y+h*2*u-4.6*u*u),z+sin(a)*v*.8*k*u],s:[.20*(1-u*.4),.018,.03],r:[i+u*9,i*2,u*11],c:m[i%m.length]};},sd);}
 song(p,t,n=3){for(let i=0;i<n;i++){const u=(t*1.5+i/n)%1;const e=new THREE.Mesh(new THREE.TorusGeometry(.35+u*1.5,.035*(1-u)+.008,8,48),new THREE.MeshBasicMaterial({color:['#ffd23e','#ff8a3c','#ffffff'][i%3],transparent:true,opacity:.85*(1-u)}));e.userData.tam=1;e.position.set(p.x,p.y+u*2.3,p.z);e.rotation.x=PI/2-.35;this.g.add(e);}}
 chup(M,N=4){const m={...this.k.may,...this.may,N};return M.chup(this.sc,this.cam,m);}
}
