// Alat gerakan: masa, enjut, renang (shader), buih hidup, percikan
import * as THREE from 'three';
export const cl=x=>Math.max(0,Math.min(1,x)),lerp=(a,b,t)=>a+(b-a)*t,S=(t,a,b)=>{const x=cl((t-a)/(b-a));return x*x*(3-2*x)},io=(t,a,b)=>{const x=cl((t-a)/(b-a));return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},out=(t,a,b)=>1-Math.pow(1-cl((t-a)/(b-a)),3),inn=(t,a,b)=>Math.pow(cl((t-a)/(b-a)),3),v3=(a,b,t)=>a.map((v,i)=>lerp(v,b[i],t));
export const wob=(t,s=0)=>Math.sin(t*1.3+s)*.5+Math.sin(t*2.17+s*2.3)*.3+Math.sin(t*3.7+s*.7)*.2;
export const look=(c,p,t,roll=0)=>{c.position.set(...p);c.up.set(Math.sin(roll),Math.cos(roll),0);c.lookAt(...t)};
export const spring=(t,t0,d=.32)=>{const x=(t-t0)/d;if(x<=0)return 0;if(x>=3)return 1;return 1-Math.exp(-4.2*x)*Math.cos(x*5.2)};
const M=new THREE.Matrix4(),Z=new THREE.Vector3(),UP=new THREE.Vector3(0,1,0);export const face=(o,d)=>{o.quaternion.setFromRotationMatrix(M.lookAt(new THREE.Vector3(...d).normalize(),Z,UP))};
// --- renang + rahang dalam shader. koordinat = ruang jerung (x ke depan)
const DEF=`uniform float uP,uB,uJ,uT;attribute float jw;vec3 gB;float wg(float x,float p){return x<1.?uB*pow((1.-x)/4.,1.5)*sin(p+(1.-x)*.75)*2.2:0.;}\n`;
const NRM=(ph)=>`{float c=cos(uJ*jw),s=sin(uJ*jw);objectNormal.xy=vec2(c*objectNormal.x+s*objectNormal.y,-s*objectNormal.x+c*objectNormal.y);float P=uP+${ph};float x=position.x;float dz=(wg(x+.01,P)-wg(x-.01,P))/.02;objectNormal=normalize(vec3(objectNormal.x-dz*objectNormal.z,objectNormal.y,objectNormal.z));}\n`;
const POS=(ph,adv)=>`{float c=cos(uJ*jw),s=sin(uJ*jw);vec2 h=vec2(2.0,uH);vec2 q=transformed.xy-h;transformed.xy=h+vec2(c*q.x+s*q.y,-s*q.x+c*q.y);transformed.z+=wg(transformed.x,uP+${ph});${adv}}\n`;
export function swim(m,u,inst=false){const ph=inst?'instanceMatrix[3].x*1.7+instanceMatrix[3].z*.9':'0.',adv=inst?'transformed.x+=uT*(.5+.35*fract(instanceMatrix[3].y*3.7));':'';const patch=(sh,n)=>{Object.assign(sh.uniforms,u);sh.vertexShader='uniform float uH;\n'+DEF+sh.vertexShader;if(n)sh.vertexShader=sh.vertexShader.replace('#include <beginnormal_vertex>','#include <beginnormal_vertex>\n'+NRM(ph));sh.vertexShader=sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n'+POS(ph,adv))};
 m.onBeforeCompile=s=>patch(s,true);m.customProgramCacheKey=()=>'swim'+inst+m.type;const d=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking});d.onBeforeCompile=s=>patch(s,false);d.customProgramCacheKey=()=>'swimd'+inst;return d}
export const swimU=(b=0,h=-.09)=>({uP:{value:0},uB:{value:b},uJ:{value:0},uT:{value:0},uH:{value:h}});
export const wag=(x,b,p)=>x<1?b*Math.pow((1-x)/4,1.5)*Math.sin(p+(1-x)*.75)*2.2:0;
