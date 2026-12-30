// Jerung putih: badan dibina sebagai medan jarak (SDF) lalu dijadikan satu jejaring bersambung
import * as THREE from 'three';import {C,noise,fbm,finGeo,interp} from './kit.js';import {swim,swimU,face} from './anim.js';
const SS=THREE.MathUtils.smoothstep,cl=x=>Math.max(0,Math.min(1,x));
const PF=[{x:3.1,t:.005,b:.005,w:.005,cy:.09},{x:3.05,t:.085,b:.065,w:.095,cy:.09},{x:3.0,t:.155,b:.125,w:.17,cy:.09},{x:2.8,t:.24,b:.195,w:.27,cy:.08},{x:2.5,t:.34,b:.29,w:.355,cy:.06},{x:2.1,t:.475,b:.43,w:.475,cy:.03},{x:1.6,t:.61,b:.56,w:.58,cy:.01},{x:1,t:.715,b:.67,w:.65,cy:0},{x:.4,t:.74,b:.7,w:.66,cy:0},{x:-.3,t:.67,b:.62,w:.585,cy:0},{x:-1,t:.51,b:.46,w:.43,cy:.02},{x:-1.7,t:.32,b:.29,w:.27,cy:.05},{x:-2.3,t:.175,b:.165,w:.165,cy:.075},{x:-2.7,t:.11,b:.105,w:.14,cy:.085},{x:-3.0,t:.075,b:.075,w:.075,cy:.09},{x:-3.1,t:.01,b:.01,w:.01,cy:.09}].sort((a,b)=>a.x-b.x);
const NL=1400,X0=-3.1,X1=3.1,LUT=['t','b','w','cy'].map(k=>Float32Array.from({length:NL+1},(_,i)=>interp(PF,X0+(X1-X0)*i/NL,k)));
const pr=(k,x)=>{const f=cl((x-X0)/(X1-X0))*NL,i=Math.min(NL-1,Math.floor(f));return LUT[k][i]+(LUT[k][i+1]-LUT[k][i])*(f-i)};
const smin=(a,b,k)=>{const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k*.25},smax=(a,b,k)=>-smin(-a,-b,k);
const ell=(x,y,z,a,b,c)=>{const k=Math.hypot(x/a,y/b,z/c),g=Math.hypot(x/a/a,y/b/b,z/c/c);return g<1e-6?-Math.min(a,b,c):k*(k-1)/g};
const body=(x,y,z)=>{const t=pr(0,x),b=pr(1,x),w=pr(2,x),dy=y-pr(3,x),h=dy>0?t:b;const n=2.15,r=Math.pow(Math.pow(Math.abs(dy)/h,n)+Math.pow(Math.abs(z)/w,n),1/n);let d=(r-1)*Math.min(h,w);if(x>X1)d=Math.max(d,x-X1);if(x<X0)d=Math.max(d,X0-x);return d};
let YC=.035,HY=-.09;const HX=2.0,ym=x=>{const t=cl((2.75-x)/.75);return -.125+YC*t*t};export const setCorner=v=>{YC=v;HY=-.125+v};
const EYE=[2.46,.215];
const head=(x,y,z)=>{let d=body(x,y,z);if(x>2.6)d=smin(d,ell(x-2.94,y-.1,z,.2,.158,.187),.05);d=smin(d,ell(x-.36,y-.72,z,.58,.17,.055),.14);
 const az=Math.abs(z);d=smin(d,ell(x-1.12,y+.34,az-.58,.34,.06,.16),.16);d=smin(d,ell(x+2.78,y-.09,z,.24,.2,.03),.1);d=smin(d,ell(x+2.4,y-.08,az-.12,.42,.022,.05),.07);
 d=smin(d,Math.hypot(x-EYE[0],y-EYE[1],az-.27)-.135,.09);
 if(x>1.25&&x<1.95&&y>-.38&&y<.3){for(let g=0;g<5;g++){const gx=1.83-g*.105-.09*(y+.1)*(y+.1)*3;const e=(x-gx)/.024;if(e*e<9)d+=.021*Math.exp(-e*e)*cl((.28-y)/.08)*cl((y+.36)/.08)}}return d};
const chin=(x,y,z)=>smin(head(x,y,z),ell(x-2.3,y+.2,z,.41,.125,.33),.08);
const jawC=(x,y,z)=>{let d=smax(chin(x,y,z),y-ym(x)+.004,.025);d=Math.max(d+.07*(1-SS(x,1.78,2.12)),HX-.3-x);d=smax(d,x-2.7,.05);return smax(d,-ell(x-2.32,y+.09,z,.3,.085,.235),.03)};
export function field(th){const c=Math.cos(th),s=Math.sin(th);return(x,y,z)=>{const h=head(x,y,z);if(x<1.55||y>.12)return h;
  const cut=Math.max(y-ym(x),HX-x);let u=smax(h,-cut,.025);u=smax(u,-ell(x-2.2,y+.12,z,.27,.12,.19),.03);
  const px=x-HX,py=y-HY,qx=HX+c*px-s*py,qy=HY+s*px+c*py;return smin(u,jawC(qx,qy,z),.03+.17*(1-SS(x,1.95,2.45))*SS(HY-y,.05,.2))}}
export function mesh(f,h,lo,hi){const n=[0,1,2].map(i=>Math.ceil((hi[i]-lo[i])/h)+1),[nx,ny,nz]=n,G=new Float32Array(nx*ny*nz).fill(1),id=(i,j,k)=>(i*ny+j)*nz+k,B=8;
 for(let a=0;a<nx;a+=B)for(let b=0;b<ny;b+=B)for(let c=0;c<nz;c+=B){const m=f(lo[0]+(a+B/2)*h,lo[1]+(b+B/2)*h,lo[2]+(c+B/2)*h),far=Math.abs(m)>B*h*1.7;for(let i=a;i<Math.min(nx,a+B);i++)for(let j=b;j<Math.min(ny,b+B);j++)for(let k=c;k<Math.min(nz,c+B);k++)G[id(i,j,k)]=far?m:f(lo[0]+i*h,lo[1]+j*h,lo[2]+k*h)}
 const V=new Int32Array(nx*ny*nz).fill(-1),P=[],I=[];const E=[[0,1],[0,2],[0,4],[1,3],[1,5],[2,3],[2,6],[3,7],[4,5],[4,6],[5,7],[6,7]];
 for(let i=0;i<nx-1;i++)for(let j=0;j<ny-1;j++)for(let k=0;k<nz-1;k++){const g=[];let m=0;for(let q=0;q<8;q++){const v=G[id(i+(q&1),j+((q>>1)&1),k+(q>>2))];g.push(v);if(v<0)m|=1<<q}if(m===0||m===255)continue;let x=0,y=0,z=0,c=0;for(const[a,b]of E){if((g[a]<0)===(g[b]<0))continue;const t=g[a]/(g[a]-g[b]);x+=(a&1)+((b&1)-(a&1))*t;y+=((a>>1)&1)+(((b>>1)&1)-((a>>1)&1))*t;z+=(a>>2)+((b>>2)-(a>>2))*t;c++}V[id(i,j,k)]=P.length/3;P.push(lo[0]+(i+x/c)*h,lo[1]+(j+y/c)*h,lo[2]+(k+z/c)*h)}
 const Q=(a,b,c,d,f)=>f?I.push(a,b,c,a,c,d):I.push(a,c,b,a,d,c);
 for(let i=1;i<nx-1;i++)for(let j=1;j<ny-1;j++)for(let k=1;k<nz-1;k++){const o=G[id(i,j,k)]<0;if(o!==(G[id(i+1,j,k)]<0))Q(V[id(i,j-1,k-1)],V[id(i,j,k-1)],V[id(i,j,k)],V[id(i,j-1,k)],o);if(o!==(G[id(i,j+1,k)]<0))Q(V[id(i-1,j,k-1)],V[id(i-1,j,k)],V[id(i,j,k)],V[id(i,j,k-1)],o);if(o!==(G[id(i,j,k+1)]<0))Q(V[id(i-1,j-1,k)],V[id(i,j-1,k)],V[id(i,j,k)],V[id(i-1,j,k)],o)}
 return{P,I}}
const top=C('#3d474e'),mid=C('#59656c'),bel=C('#eef0ea'),gum=C('#c4545a'),thr=C('#3a0a10'),dk=C('#12181c');
const cache={};
function hull(th,h,shut){const key=th.toFixed(3)+h+YC+shut;if(cache[key])return cache[key];const f=field(th),{P,I}=mesh(f,h,[-3.16,-1.35,-.95],[3.2,1.0,.95]);const N=[],K=[],J=[],e=.006,c=Math.cos(th),s=Math.sin(th);
 for(let i=0;i<P.length;i+=3){const x=P[i],y=P[i+1],z=P[i+2];const a=f(x+e,y,z)-f(x-e,y,z),b=f(x,y+e,z)-f(x,y-e,z),d=f(x,y,z+e)-f(x,y,z-e),l=Math.hypot(a,b,d)||1;N.push(a/l,b/l,d/l);
  const px=x-HX,py=y-HY,qx=HX+c*px-s*py,qy=HY+s*px+c*py,jd=jawC(qx,qy,z),onJ=x>1.9&&Math.abs(jd)<.02&&qy<ym(qx)+.03;{const g=Math.max(.012,s*Math.max(0,qx-HX)),side=1-SS(qy-ym(qx),.25*g,.75*g);J.push((1-SS(Math.abs(jd),.03,.1))*SS(qx,1.82,2.16)*(x>1.7?side:0))}const outer=onJ?chin(qx,qy,z):head(x,y,z);const X=onJ?qx:x,Y=onJ?qy:y;
  const line=-.1+.05*Math.sin(X*1.7+.6)+.1*(noise(X*4.2,1.7,3)-.5)+.035*(noise(X*17,4.1,2)-.5)+.1*SS(X,2.35,2.75)+.13*SS(-X,1.4,2.5);const k=SS(Y,line-.025,line+.03)*(onJ?1-SS(x,1.95,2.12):1);
  const col=bel.clone().lerp(mid.clone().lerp(top,SS(Y,.0,.55)),k);const sp=fbm(X*5,Y*5,z*5,4)-.47,fine=noise(X*42,Y*42,z*42)-.5;col.multiplyScalar(1+(k>.5?.5:.12)*sp+(k>.5?.13:.04)*fine);
  if(X>1.25&&X<1.95&&Y>-.36&&Y<.28)for(let g=0;g<5;g++){const gx=1.83-g*.105-.09*(Y+.1)*(Y+.1)*3;const q=(X-gx)/.017;col.lerp(dk,.8*Math.exp(-q*q)*cl((.27-Y)/.05)*cl((Y+.35)/.05))}
  const inn=x>1.7?SS(-outer,.018,.04):0;if(inn>0){const deep=cl((2.42-x)/.45+(Math.abs(z)<.2?.05:0));col.lerp(shut?thr:gum.clone().lerp(thr,deep),inn)}K.push(col.r,col.g,col.b)}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('color',new THREE.Float32BufferAttribute(K,3));g.setAttribute('jw',new THREE.Float32BufferAttribute(J,1));g.setIndex(I);return cache[key]=g}
const toothGeo=(()=>{const g=new THREE.ConeGeometry(.5,1,20,6);const p=g.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i)+.5,k=1+.35*y*(1-y);p.setXYZ(i,p.getX(i)*k,y,p.getZ(i)*k*.5)}g.computeVertexNormals();return g})();
export function shark({jaw=.12,bend=.35,phase=0,look=[.7,0,.7],lid=0,lidTilt=0,pupil=1,low=false,pect=0,teeth=true,corner=.035}={}){setCorner(corner);
 const G=new THREE.Group(),mat=new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.5,clearcoat:.28,clearcoatRoughness:.4}),parts=[];
 const add=(g,m,fn)=>{const o=new THREE.Mesh(g,m);fn&&fn(o);o.updateMatrix();parts.push(o);return o};add(hull(jaw,low?.03:.0115,!teeth),mat);
 const fc=(u)=>mid.clone().lerp(top,.75+u*.25).multiplyScalar(1-.18*u),fcb=sd=>(u,v,s)=>mid.clone().lerp(top,.7+u*.3).lerp(bel.clone().lerp(dk,SS(u,.76,.9)),SS(sd*s,-.1,.2));
 add(finGeo(.86,.92,.66,.085,fc,.04),mat,o=>o.position.set(.36,.6,0));
 for(const s of[1,-1]){add(finGeo(.66,1.62,.98,.075,fcb(s),.05),mat,o=>{o.position.set(1.1,-.31,s*.5);o.rotation.set(s*(2.2+pect),0,0)});add(finGeo(.32,.42,.28,.035,fcb(s),.05),mat,o=>{o.position.set(-1.02,-.3,s*.2);o.rotation.set(s*2.35,0,0)})}
 add(finGeo(.5,1.2,.86,.06,fc,.05),mat,o=>{o.position.set(-2.83,.06,0);o.rotation.z=-.06});add(finGeo(.46,1.0,.66,.055,fc,.05),mat,o=>{o.position.set(-2.83,.12,0);o.rotation.set(Math.PI,0,.06)});
 add(finGeo(.18,.17,.2,.02,fc,.05),mat,o=>o.position.set(-1.72,.33,0));add(finGeo(.18,.18,.2,.02,()=>bel,.05),mat,o=>{o.position.set(-1.86,-.17,0);o.rotation.x=Math.PI});
 const c=Math.cos(jaw),sn=Math.sin(jaw);const LJ=new THREE.Group();LJ.position.set(HX,HY,0);G.add(LJ);const eyes=[];
 if(teeth&&!low){const tm=new THREE.MeshPhysicalMaterial({color:'#fbf6e6',roughness:.3,clearcoat:.6});const row=(n,f,inset,len,up,amax,fx)=>{const pt=[];for(let i=0;i<=160;i++){const a=-amax+2*amax*i/160,dx=Math.cos(a),dz=Math.sin(a),cx=2.12;let r=.02;while(r<.8&&cx+dx*r<fx&&f(cx+dx*r,ym(cx+dx*r)+(up?0:-.012),dz*r)<-inset)r+=.004;pt.push([cx+dx*r,dz*r])}
   for(let q=0;q<14;q++)for(let i=1;i<160;i++){pt[i]=[(pt[i-1][0]+2*pt[i][0]+pt[i+1][0])/4,(pt[i-1][1]+2*pt[i][1]+pt[i+1][1])/4]}
   const L=[0];for(let i=1;i<=160;i++)L.push(L[i-1]+Math.hypot(pt[i][0]-pt[i-1][0],pt[i][1]-pt[i-1][1]));const gap=L[160]/(n-1);
   for(let i=0;i<n;i++){const t=Math.min(L[160]-1e-5,gap*i);let j=1;while(L[j]<t)j++;const u=(t-L[j-1])/(L[j]-L[j-1]),x=pt[j-1][0]+(pt[j][0]-pt[j-1][0])*u,z=pt[j-1][1]+(pt[j][1]-pt[j-1][1])*u;const p=pt[Math.max(0,j-4)],w=pt[Math.min(160,j+4)],ry=Math.atan2(w[1]-p[1],-(w[0]-p[0]));
    const e=Math.abs(2*i/(n-1)-1),k=len*(1-.42*e*e)*(i%2?.92:1),y=ym(x);const o=new THREE.Mesh(toothGeo,tm);o.scale.set(gap*.86*(1-.2*e*e),k+.03,gap*.95);
    if(up){o.position.set(x,y+.055,z);o.rotation.set(0,ry,0,'YXZ');o.rotateX(Math.PI-.1)}else{const X=x-HX,Y=y-.035-HY;o.position.set(c*X+sn*Y,-sn*X+c*Y,z);o.rotation.order='ZYX';o.rotation.set(0,ry,-jaw)}(up?G:LJ).add(o)}};
  row(16,head,.07,.16,true,1.62,2.64);row(13,chin,.06,.105,false,1.58,2.58)}
 if(!low){const em=new THREE.MeshPhysicalMaterial({color:'#fbfbf6',roughness:.12,clearcoat:1}),pm=new THREE.MeshPhysicalMaterial({color:'#050608',roughness:.06,clearcoat:1}),lm=new THREE.MeshPhysicalMaterial({color:'#465157',roughness:.5,clearcoat:.3});
  for(const s of[1,-1]){const e=new THREE.Group();e.position.set(EYE[0],EYE[1]+.01,s*.305);const R=.135;e.add(new THREE.Mesh(new THREE.SphereGeometry(R,40,32),em));const d=new THREE.Vector3(look[0],look[1],s*Math.max(.82,s*look[2])).normalize();const p=new THREE.Mesh(new THREE.SphereGeometry(R*1.012,40,24,0,Math.PI*2,0,.62*pupil),pm);p.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d);e.add(p);const hl=new THREE.Mesh(new THREE.SphereGeometry(R*1.022,20,12,0,Math.PI*2,0,.11),new THREE.MeshBasicMaterial({color:'#fff'}));hl.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.clone().add(new THREE.Vector3(.12,.17,0)).normalize());e.add(hl);
   {const L=new THREE.Mesh(new THREE.SphereGeometry(R*1.06,40,24,0,Math.PI*2,0,Math.PI*(.27+lid*.6)),lm);L.rotation.set(-s*.55,0,lidTilt);e.add(L);eyes.push({s,p,hl,L,R})}G.add(e);
   const n=new THREE.Mesh(new THREE.SphereGeometry(.022,14,10),new THREE.MeshStandardMaterial({color:'#0c1013',roughness:.7}));n.scale.set(1.6,.55,.6);n.position.set(2.93,.075,s*.2);n.rotation.y=s*.5;G.add(n)}}
 if(low)for(const sd of[1,-1]){const E=(r,x,y,z,c)=>{const g=new THREE.SphereGeometry(r,14,10),k=[],q=C(c);for(let i=0;i<g.attributes.position.count;i++)k.push(q.r,q.g,q.b);g.setAttribute('color',new THREE.Float32BufferAttribute(k,3));add(g,mat,o=>o.position.set(x,y,z))};E(.14,EYE[0],EYE[1],sd*.315,'#ffffff');E(.085,EYE[0]+.045,EYE[1],sd*.385,'#050608')}
 const u=swimU(bend,HY);u.uP.value=phase;const dm=swim(mat,u,false);
 for(const o of parts){o.geometry=o.geometry.clone().applyMatrix4(o.matrix);const n=o.geometry.attributes.position.count;if(!o.geometry.attributes.jw)o.geometry.setAttribute('jw',new THREE.Float32BufferAttribute(new Float32Array(n),1));o.position.set(0,0,0);o.rotation.set(0,0,0);o.customDepthMaterial=dm;o.frustumCulled=false;G.add(o)}
 let st={look:[...look],lid,lidTilt,pupil};const Y=new THREE.Vector3(0,1,0);
 G.userData={u,parts,LJ,eyes,base:jaw,pose(q={}){if(q.phase!==undefined)u.uP.value=q.phase;if(q.bend!==undefined)u.uB.value=q.bend;if(q.jaw!==undefined){u.uJ.value=q.jaw-jaw;LJ.rotation.z=-(q.jaw-jaw)}
  if(q.look||q.pupil!==undefined){const k=q.look??st.look;st.look=k;const pp=q.pupil??st.pupil;for(const e of eyes){const d=new THREE.Vector3(k[0],k[1],e.s*Math.max(.82,e.s*k[2])).normalize();e.p.quaternion.setFromUnitVectors(Y,d);if(Math.abs(pp-st.pupil)>.004){e.p.geometry.dispose();e.p.geometry=new THREE.SphereGeometry(e.R*1.012,40,24,0,Math.PI*2,0,.62*pp)}e.hl.quaternion.setFromUnitVectors(Y,d.clone().add(new THREE.Vector3(.12,.17,0)).normalize())}if(Math.abs(pp-st.pupil)>.004)st.pupil=pp}
  if(q.lid!==undefined&&Math.abs(q.lid-st.lid)>.003){st.lid=q.lid;for(const e of eyes){e.L.geometry.dispose();e.L.geometry=new THREE.SphereGeometry(e.R*1.06,40,24,0,Math.PI*2,0,Math.PI*(.27+q.lid*.6))}}if(q.lidTilt!==undefined)for(const e of eyes)e.L.rotation.z=q.lidTilt}};
 G.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true});return G}
