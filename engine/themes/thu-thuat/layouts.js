/* Theme thu-thuat · layout "proc": một mô hình giải phẫu (cm) dùng chung cho khung 3D và khung siêu âm.
   Trục: x ra ngoài (phía bên phải người bệnh), y lên phía da (da = 0), c xuống phía chân (three: z = -c).
   Mọi hình là hàm của thời gian render(t): không Math.random, không đồng hồ thật. */
(()=>{
const T=THREE, PI=Math.PI, W3=1104,H3=692, UW=624,UH=468;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)), mix=(a,b,p)=>a+(b-a)*p, sm=p=>{p=cl(p);return p*p*(3-2*p);};
const G=(v,s)=>Math.exp(-v*v/(2*s*s));
/* ---- số ngẫu nhiên có hạt giống ---- */
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
/* ---- giải phẫu (cm) ---- */
const V={y:-1.52,a:.66,b:.42}, A={x:-1.42,y:-2.05,r:.33};
const VT=V.y+V.b, VB=V.y-V.b;                 // thành trước, thành sau tĩnh mạch
const ENT=VT;                                 // điểm vào da: c = -(độ sâu thành trước), góc 45°
const LAY=[['da',0,-.17],['mo',-.17,-.45],['co',-.45,-.92],['sau',-.92,-3.3]];
const P3=(x,y,c)=>new T.Vector3(x,y,-c);
// Dưới khối cổ: đường giữa đo trên BodyParts3D (mm gốc -> cm cảnh, cùng phép đổi với tools/giai-phau/xuat_bp3d.py)
const BP=(X,Y,Z)=>[-X*.118-3.1506,-Y*.118-15.444,-(Z-1417)*.118-1.10];
const CEN=[[0,V.y,-5],[0,V.y,-2],[0,V.y,1],[0,V.y,3.9],BP(-25.6,-118.4,1352),BP(-22.4,-122,1337),BP(-19.2,-123,1323),BP(-17,-119.5,1309),BP(-15.4,-116.4,1295),BP(-15.4,-115,1277),BP(-14.8,-117.5,1268)];
const DEEP=[BP(-13,-123,1254),BP(-9,-128,1236),BP(1,-134,1218),BP(14,-145,1208),BP(26,-155,1202),BP(37,-161,1198),BP(45,-162.5,1194.5)];
/* ---- trạng thái theo mốc: keys:[{at, d:<thời lượng chuyển, giây>, <biến>:giá trị}];
   riêng độ sâu kim (biến d) khai ở keyx:[{at, v:{d:cm}, s:<thời lượng>}] ---- */
const CAM={dau:[5.8,6,10.4,-.7,-1.2,.2],ben:[10.2,2.3,3.4,0,-.72,-.25],bom:[13.6,4.6,5.4,0,.75,1.15],gan:[7.4,.7,-.3,0,-1.35,-.55],xuyen:[7,.9,2.7,0,-1.35,-.45],
  rong:[19.5,29.5,-10.4,-4.2,.9,-13.2],tim:[11.5,24.5,-15.6,-5.2,1.1,-19.4],
  nong:[13.5,5.2,3.2,0,.75,.35],tay:[44,14,2.5,0,6.6,2.5],dayra:[44,14,4.5,0,8.4,4.5]};
const INIT={cam:'dau',press:0,lift:0,cp:0,follow:0,d:-.75,ang:45,blood:0,syr:0,back:0,nd:1,wire:0,cath:0,wide:0,dil:-20,spin:0,hr:0,skin:0,sca:0,air:0};
function mkState(sc){const K={};
  for(const k in INIT)K[k]=[{t:-9,v:(sc.start0||{})[k]??INIT[k],d:0}];
  (sc.keys||[]).forEach(q=>{const t=parseT(q.at,sc)+(q.plus||0);for(const k in q)if(k in INIT&&k!=='d')K[k].push({t,v:q[k],d:q.d??1.2,lin:q.lin});});
  (sc.keyx||[]).forEach(q=>{for(const k in q.v)K[k].push({t:parseT(q.at,sc),v:q.v[k],d:q.s??1.2,lin:q.lin});});
  for(const k in K){K[k].sort((a,b)=>a.t-b.t);if(k==='cam')K[k].forEach(o=>o.v=Array.isArray(o.v)?o.v:CAM[o.v]);}
  return lt=>{const s={};for(const k in K){let v=K[k][0].v;for(const q of K[k]){if(lt<q.t)break;const u=q.d?cl((lt-q.t)/q.d):1,p=q.lin?u:sm(u);
    v=Array.isArray(v)?v.map((a,i)=>mix(a,q.v[i],p)):mix(v,q.v,p);}s[k]=v;}s.full=!!sc.full;s.art=!!sc.art;s.slide=!(sc.still!=null&&lt>=parseT(sc.still,sc));return derive(s,lt);};}
function derive(s,lt){s.t=lt;s.ax=mix(A.x,-.06,s.hr);s.ay=mix(A.y,-2.32,s.hr);const ta=Math.tan(s.ang*PI/180);s.ta=ta;
  s.tipC=ENT+s.d/ta; s.cc=s.cp; s.th=0;
  if(s.follow>0&&s.d>.02){const c2=Math.max(s.tipC,-.42),t2=Math.atan((c2-s.tipC)/Math.max(.2,s.d));s.cc=mix(s.cp,c2,s.follow);s.th=t2*s.follow;}
  // thành trước lõm theo đầu kim rồi bật lại khi kim xuyên qua
  const e=s.d+VT; s.ind=s.nd<.5||s.back>.3||e<0||s.wire>0?0:e<.17?e:cl(.17*(1-(e-.17)/.03));
  s.pul=Math.pow(Math.max(0,Math.sin(((lt/.78)%1)*PI*1.6)),2)*(((lt/.78)%1)<.625?1:0);
  s.resp=Math.sin(lt*2*PI/3.6);
  return s;}
/* ---- biến dạng chung của mô (ấn đầu dò + kim đẩy lõm) ---- */
const PM=.70;
const anchor=x=>mix(-1.5,VB+.02,sm((x+1.15)/.5));
const wc=(c,cp)=>1/(1+Math.pow(Math.abs((c-cp)/1.15),4));
function dispY(x,y,c,s){let u=0;
  if(s.press>0){const an=anchor(x);u-=s.press*PM*wc(c,s.cc)*(1/(1+Math.pow(Math.abs(x/2.5),6)))*cl((y-an)/(VT-an));}
  if(s.ind>0){const h=y>VT?Math.exp((VT-y)/.18):cl((y-VB)/(VT-VB));u-=s.ind*1.0*G(x,.2)*G(c-s.tipC,.24)*h;}
  return u;}
function invY(x,y,c,s){let q=y;for(let i=0;i<5;i++)q=y-dispY(x,q,c,s);return q;}

/* ================= MÔ HÌNH 3D ================= */
let M=null;
function tex(w,h,fn,rx,ry){const cv=document.createElement('canvas');cv.width=w;cv.height=h;fn(cv.getContext('2d'),w,h);const t=new T.CanvasTexture(cv);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t;}
function layTex(k){const R=rng(({da:3,mo:5,co:7,sau:11})[k]);
  return tex(256,256,(g,w,h)=>{
    g.fillStyle=({da:'#d9a184',mo:'#e6c069',co:'#a8443f',sau:'#c98a72'})[k];g.fillRect(0,0,w,h);
    if(k==='mo')for(let i=0;i<260;i++){const x=R()*w,y=R()*h,r=7+R()*11;for(const ox of[-w,0,w])for(const oy of[-h,0,h]){g.beginPath();g.ellipse(x+ox,y+oy,r,r*.8,R()*3,0,7);g.fillStyle=`rgba(255,${218+R()*24|0},${128+R()*40|0},.5)`;g.fill();g.strokeStyle='rgba(176,128,48,.35)';g.stroke();}}
    else if(k==='co')for(let i=0;i<220;i++){const y=R()*h;g.strokeStyle=R()<.5?'rgba(70,16,18,.32)':'rgba(236,140,124,.26)';g.lineWidth=1+R()*2.4;g.beginPath();g.moveTo(0,y);g.bezierCurveTo(w*.3,y+4,w*.7,y-4,w,y);g.stroke();}
    else for(let i=0;i<1500;i++){g.fillStyle=R()<.5?'rgba(255,226,206,.10)':'rgba(96,40,30,.09)';g.beginPath();g.arc(R()*w,R()*h,1+R()*(k==='sau'?6:2),0,7);g.fill();}
  },k==='da'?1:.5,k==='da'?1:.5);}
function tube(pts,rad,seg=160,rs=28){ // ống dọc theo đường cong, bán kính là hàm (u)->[ngang,dọc]
  const cv=new T.CatmullRomCurve3(pts.map(p=>P3(...p)),false,'centripetal');cv.arcLengthDivisions=1200;const pos=[],idx=[],up=new T.Vector3(0,1,0);
  for(let i=0;i<=seg;i++){const u=i/seg,p=cv.getPointAt(u),t=cv.getTangentAt(u),sd=new T.Vector3().crossVectors(up,t).normalize(),n=new T.Vector3().crossVectors(t,sd),[a,b]=rad(u,p);
    for(let j=0;j<=rs;j++){const q=j/rs*2*PI;pos.push(...p.clone().addScaledVector(sd,Math.cos(q)*a).addScaledVector(n,Math.sin(q)*b).toArray());}}
  for(let i=0;i<seg;i++)for(let j=0;j<rs;j++){const a=i*(rs+1)+j,b=a+rs+1;idx.push(a,a+1,b,b,a+1,b+1);}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setIndex(idx);g.computeVertexNormals();g.userData.base=Float32Array.from(pos);g.userData.curve=cv;return g;}
function build(){
  const r=new T.WebGLRenderer({antialias:true,alpha:true});r.setSize(W3,H3,false);r.setPixelRatio(1.5);r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1.18;
  const S=new T.Scene(),cam=new T.PerspectiveCamera(32,W3/H3,.1,200);
  S.add(new T.HemisphereLight(0xdcebff,0x40302a,1.5));
  const L1=new T.DirectionalLight(0xfff1e0,2.5);L1.position.set(9,13,8);S.add(L1);
  const L2=new T.DirectionalLight(0x9fc6ff,1.2);L2.position.set(5,2,-14);S.add(L2);
  const m={r,S,cam};
  const std=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.6,...o});
  /* khối mô cắt lớp, cắt dọc qua giữa tĩnh mạch (x = 0) */
  m.tis=new T.Group();S.add(m.tis);m.def=[];const X0=-3.5,CA=-3.3,CB=4.5;
  for(const [k,y0,y1] of LAY){const s=new T.Shape();s.moveTo(X0,y0);
    const nx=14;for(let i=1;i<=nx;i++)s.lineTo(mix(X0,0,i/nx),y0);
    if(k==='sau'){for(let i=0;i<=20;i++){const q=PI/2+i/20*PI;s.lineTo(Math.cos(q)*(V.a+.03),V.y+Math.sin(q)*(V.b+.03));}
      const h=new T.Path();h.absarc(A.x,A.y,A.r,0,2*PI,true);s.holes.push(h);}
    s.lineTo(0,y1);for(let i=1;i<=nx;i++)s.lineTo(mix(0,X0,i/nx),y1);s.closePath();
    const g=new T.ExtrudeGeometry(s,{depth:CB-CA,steps:52,bevelEnabled:false,curveSegments:24});g.translate(0,0,-CB);g.userData.base=Float32Array.from(g.attributes.position.array);
    if(k==='sau'){const b=g.userData.base,f=g.userData.hole=new Uint8Array(b.length/3);for(let i=0;i<f.length;i++)f[i]=Math.hypot(b[i*3]-A.x,b[i*3+1]-A.y)<A.r+.02?1:0;}
    const me=new T.Mesh(g,new T.MeshStandardMaterial({map:layTex(k),roughness:k==='da'?.75:.62,side:k==='sau'?T.DoubleSide:T.FrontSide}));m.tis.add(me);m.def.push(g);}
  // nửa ngoài đã cắt bỏ: chỉ để bóng mờ
  const gh=new T.Mesh(new T.BoxGeometry(2.6,.17,CB-CA),std(0xe8b79c,{transparent:true,opacity:.13,depthWrite:false}));gh.position.set(1.3,-.085,-(CA+CB)/2);m.tis.add(gh);
  /* tĩnh mạch: thành trong đục, thành ngoài trong suốt để thấy kim và dây */
  const vr=(u,p)=>{const c=-p.z,w=sm((c-4)/4),q=sm((c-9.5)/3.2);return [mix(mix(V.a,.76,w),1.2,q),mix(mix(V.b,.84,w),1.18,q)];};
  m.vg=tube(CEN,vr,240,32);m.def.push(m.vg);
  m.vb=new T.Mesh(m.vg,std(0x4a78bd,{side:T.FrontSide,roughness:.45}));m.vf=new T.Mesh(m.vg,std(0x7fb2f0,{side:T.BackSide,transparent:true,opacity:.26,depthWrite:false,roughness:.25}));m.vf.renderOrder=5;S.add(m.vb,m.vf);
  // chiều tam giác của tube(): kiểm bằng pháp tuyến, đổi mặt nếu cần
  {const n=m.vg.attributes.normal,p=m.vg.attributes.position,i=8*33;const out=n.getY(i+8)*(p.getY(i+8)-V.y)>0;m.vb.material.side=out?T.BackSide:T.FrontSide;m.vf.material.side=out?T.FrontSide:T.BackSide;}
  /* động mạch cảnh */
  m.ag=tube([[A.x,A.y,-4.4],[A.x,A.y,0],[A.x,A.y,4],BP(-15.5,-110,1352),BP(-11.5,-115,1330),BP(-6,-121,1314),BP(0,-124,1303)],()=>[A.r,A.r],120,24);
  m.art=new T.Mesh(m.ag,std(0xd23b3b,{side:T.DoubleSide,roughness:.4}));S.add(m.art);
  /* ngực: tĩnh mạch chủ trên, tim, xương đòn */
  m.wide=new T.Group();S.add(m.wide);m.wm=[];
  const wm=(c,op,o={})=>{/* vật liệu mờ dần theo biến wide */const q=std(c,{transparent:true,opacity:op,depthWrite:false,...o});q.userData.op=op;m.wm.push(q);return q;};
const b64=(t,A)=>{const q=atob(t),u=new Uint8Array(q.length);for(let i=0;i<q.length;i++)u[i]=q.charCodeAt(i);return new A(u.buffer);};
  const geo=k=>{const d=window.BP3D[k],q=b64(d.p,Int16Array),v=new Float32Array(q.length);for(let i=0;i<q.length;i+=3){v[i]=q[i]/800;v[i+1]=q[i+1]/800;v[i+2]=-q[i+2]/800;}
    const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(v,3));g.setIndex(new T.BufferAttribute(b64(d.i,d.b?Uint32Array:Uint16Array),1));g.computeVertexNormals();return g;};
  // vẽ trong suốt sạch: ghi độ sâu trước, rồi mới tô mặt gần nhất
  m.org={};const org=(k,c,op,ord,o={})=>{const g=geo(k),z=new T.Mesh(g,new T.MeshBasicMaterial({colorWrite:false}));z.renderOrder=ord;z.material.transparent=true;const e=new T.Mesh(g,wm(c,op,{depthFunc:T.LessEqualDepth,roughness:.5,...o}));e.renderOrder=ord+.1;const G0=new T.Group();G0.add(z,e);m.wide.add(G0);m.org[k]=G0;return G0;};
  org('la',0xc8564c,.26,10);org('lv',0xc23a30,.34,11);org('ao',0xd8483f,.62,12);org('ra',0x3f7fe0,.55,13);org('pt',0x6f9fe6,.5,13.4);org('tri',0xf3e4cf,.85,13.8);org('rv',0x4a8cf0,.50,14);
  org('epi',0xd9786a,.17,16,{roughness:.38});org('lbcv',0x5b8fe0,.55,12.5);org('rscv',0x5b8fe0,.55,12.6);
  for(const k of ['rcl','lcl'])org(k,0xe9dcc0,1,1,{roughness:.7});
  /* hồng cầu trôi trong tĩnh mạch */
  m.rn=150;m.rbc=new T.InstancedMesh(new T.SphereGeometry(.05,10,8),std(0xb03040,{roughness:.4}),m.rn);{const R=rng(77);m.rs=[...Array(m.rn)].map(()=>[R(),Math.sqrt(R())*.8,R()*2*PI,.8+R()*.4]);}S.add(m.rbc);
  /* đầu dò và mặt cắt */
  m.pr=new T.Group();S.add(m.pr);
  {const sh=new T.Shape();sh.moveTo(-2,0);sh.lineTo(2,0);sh.quadraticCurveTo(2.2,.1,2.2,.4);sh.lineTo(2.1,1.5);sh.quadraticCurveTo(1.2,2.1,1.05,2.9);sh.lineTo(.95,6);sh.lineTo(-.95,6);sh.lineTo(-1.05,2.9);sh.quadraticCurveTo(-1.2,2.1,-2.1,1.5);sh.lineTo(-2.2,.4);sh.quadraticCurveTo(-2.2,.1,-2,0);
   const g=new T.ExtrudeGeometry(sh,{depth:.5,bevelEnabled:true,bevelSize:.1,bevelThickness:.12,bevelSegments:4,curveSegments:10});g.translate(0,.1,-.25);m.pr.add(new T.Mesh(g,std(0xaab7c2,{roughness:.5})));
   const f=new T.Mesh(new T.BoxGeometry(3.9,.1,.42),std(0x2b3640));f.position.y=.03;m.pr.add(f);
   const mk=new T.Mesh(new T.SphereGeometry(.11,16,12),std(0x2dd4bf,{emissive:0x2dd4bf,emissiveIntensity:.7}));mk.position.set(-1.9,1.2,.4);m.pr.add(mk);}
  m.bm=new T.Group();S.add(m.bm);
  {const g=new T.PlaneGeometry(3.8,3.1);g.translate(0,-1.55,0);m.beam=new T.Mesh(g,new T.MeshBasicMaterial({color:0x37d6ea,transparent:true,opacity:.22,side:T.DoubleSide,depthWrite:false}));m.beam.renderOrder=6;m.bm.add(m.beam);
   m.bed=new T.LineSegments(new T.EdgesGeometry(g),new T.LineBasicMaterial({color:0x7cf0ff,transparent:true,opacity:.95}));m.bed.renderOrder=7;m.bm.add(m.bed);}
  /* kim + bơm tiêm: gốc ở đầu kim, thân chạy theo +y cục bộ */
  m.nd=new T.Group();S.add(m.nd);const st=std(0xe8eef3,{metalness:.85,roughness:.22,emissive:0x5a6a75,emissiveIntensity:.55});
  const cyl=(r0,r1,h,y,mt,par)=>{const e=new T.Mesh(new T.CylinderGeometry(r0,r1,h,28),mt);e.position.y=y;par.add(e);return e;};
  cyl(.065,.065,4.1,2.3,st,m.nd);{const e=cyl(.065,.006,.26,.13,st,m.nd);e.material=st;}
  cyl(.2,.12,.55,4.55,std(0xf08a3c,{roughness:.4}),m.nd);
  m.sy=new T.Group();m.nd.add(m.sy);m.S0=-2.2; // bơm tiêm vẽ theo toạ độ kim dài, dời về đốc kim
  m.bl=new T.Mesh(new T.CylinderGeometry(.4,.4,1,28),std(0x7c0f1c,{roughness:.3}));m.sy.add(m.bl);
  cyl(.46,.46,4.6,9.4,std(0xdff1fb,{transparent:true,opacity:.30,roughness:.1,depthWrite:false}),m.sy);cyl(.13,.3,.3,7.05,std(0xcfe3ee,{transparent:true,opacity:.6}),m.sy);cyl(.75,.75,.1,11.7,std(0xdff1fb,{transparent:true,opacity:.55}),m.sy);
  m.pl=new T.Group();m.sy.add(m.pl);cyl(.41,.41,.28,0,std(0x20262c),m.pl);cyl(.16,.16,4.4,2.3,std(0xeef4f8),m.pl);cyl(.55,.55,.12,4.5,std(0xeef4f8),m.pl);
  /* dây dẫn và catheter: cùng một đường đi, tính chiều dài từ da (góc kim đã hạ còn 30°) */
  const a=30*PI/180,tc=ENT-V.y/Math.tan(a),dir=[0,Math.sin(a),-Math.cos(a)];
  const OUT=[[9,18,5],[8,18.5,1],[7,18.8,-3],[6,18.5,-7],[4.5,17.5,-11],[3,15.5,-14],[1.5,12,-15],[.4,8,-13],[0,dir[1]*9,ENT+dir[2]*9],[0,dir[1]*5,ENT+dir[2]*5],[0,dir[1]*2,ENT+dir[2]*2],[0,0,ENT]];
  const VE=[[0,V.y*.5,ENT-V.y*.5/Math.tan(a)],[0,V.y+.1,tc-.15],[0,V.y-.08,tc+.9],...CEN.filter(p=>p[2]>4),...DEEP];
  const AR=[[0,-.95,ENT+1.05],[-.03,-1.85,ENT+2.05],[-.06,-2.26,ENT+2.75],[-.06,-2.33,ENT+3.6],[-.06,-2.32,4.4],[-.06,-2.32,9]];
  const mkL=(pts,r,mt,rs)=>{const g=tube(pts,()=>[r,r],900,rs);const e=new T.Mesh(g,mt);S.add(e);return e;};
  const mw=std(0xf4f7f9,{metalness:.6,roughness:.25,emissive:0x8a97a0,emissiveIntensity:.6,side:T.DoubleSide}),mc=std(0x6fe0d2,{roughness:.35,emissive:0x1d7a70,emissiveIntensity:.35,side:T.DoubleSide});
  m.PA=[VE,AR].map(q=>{const pts=[...OUT,...q],o={};o.wi=mkL(pts,.04,mw,8);o.ca=mkL(pts,.115,mc,16);
    o.wx=new T.Mesh(o.wi.geometry,new T.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.75,depthTest:false}));o.wx.renderOrder=30;o.cx=new T.Mesh(o.ca.geometry,new T.MeshBasicMaterial({color:0x86f0e2,transparent:true,opacity:.55,depthTest:false}));o.cx.renderOrder=29;S.add(o.wx,o.cx);
    const cv=o.cv=o.wi.geometry.userData.curve;o.LT=cv.getLength();let best=9,u0=0;for(let i=0;i<=6000;i++){const e=cv.getPointAt(i/6000).distanceTo(P3(0,0,ENT));if(e<best){best=e;u0=i/6000;}}o.L0=u0*o.LT;return o;});
  m.sel=k=>{const o=m.PA[1-k];for(const e of ['wi','ca','wx','cx'])o[e].visible=false;Object.assign(m,m.PA[k]);};m.sel(0);
  m.at=q=>m.cv.getPointAt(cl((q+m.L0)/m.LT));m.tan=q=>m.cv.getTangentAt(cl((q+m.L0)/m.LT));
  /* que nong: ống dài 11 cm, đầu thuôn, dựng lại theo vị trí trên dây */
  {const g=new T.BufferGeometry(),n=70,k=18,idx=[];for(let i=0;i<n;i++)for(let j=0;j<k;j++){const a=i*(k+1)+j,b=a+k+1;idx.push(a,a+1,b,b,a+1,b+1);}g.setAttribute('position',new T.BufferAttribute(new Float32Array((n+1)*(k+1)*3),3));g.setIndex(idx);
   const mt=std(0xf6a13a,{roughness:.38,side:T.DoubleSide,emissive:0x6b3a05,emissiveIntensity:.35});m.dl=new T.Mesh(g,mt);m.dl.frustumCulled=false;S.add(m.dl);
   m.dh=new T.Group();S.add(m.dh);cyl(.2,.15,.8,.35,mt,m.dh);cyl(.27,.27,.16,.78,mt,m.dh);for(const z of [0,1]){const w=new T.Mesh(new T.BoxGeometry(.85,.42,.07),mt);w.position.y=.35;w.rotation.y=z*PI/2;w.visible=!z;m.dh.add(w);}}
  /* vết rạch và dao */
  m.cut=new T.Mesh(new T.CircleGeometry(1,28),new T.MeshBasicMaterial({color:0x6b1016}));m.cut.rotation.x=-PI/2;m.cut.position.set(-.01,.012,-ENT);S.add(m.cut);
  m.kn=new T.Group();S.add(m.kn);{const sh=new T.Shape();sh.moveTo(0,0);sh.quadraticCurveTo(.30,.35,.32,.75);sh.lineTo(.32,1.35);sh.lineTo(0,1.5);sh.closePath();const g=new T.ExtrudeGeometry(sh,{depth:.025,bevelEnabled:false});g.translate(0,0,-.0125);g.rotateY(PI/2);m.kn.add(new T.Mesh(g,std(0xe9eff4,{metalness:.8,roughness:.2,emissive:0x66757f,emissiveIntensity:.6,side:T.DoubleSide})));
   const h=new T.Mesh(new T.BoxGeometry(.13,4.6,.34),std(0x7f8f9c,{metalness:.55,roughness:.35}));h.position.set(0,3.6,-.16);m.kn.add(h);m.kn.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),new T.Vector3(.28,.8,-.55).normalize());}
  /* bọt khí trôi theo dòng máu về thất phải */
  m.an=110;m.air=new T.InstancedMesh(new T.SphereGeometry(.15,14,10),new T.MeshBasicMaterial({color:0xf4fbff,transparent:true,opacity:.82,depthTest:false}),m.an);m.air.renderOrder=31;m.air.frustumCulled=false;{const R=rng(909);m.as=[...Array(m.an)].map(()=>[R(),R(),R()*2*PI,R(),R()]);}S.add(m.air);
  m.jt=new T.Mesh(new T.TorusGeometry(.17,.04,8,20,PI*1.05),mw);S.add(m.jt);
  m.hub=new T.Group();S.add(m.hub);cyl(.2,.14,.7,.3,std(0x3f8fe0,{roughness:.4}),m.hub);for(const [i,c] of [[-1,0xd8dde2],[0,0x3f8fe0],[1,0xf5f7f8]]){const e=cyl(.07,.07,1.7,1.35,std(c),m.hub);e.rotation.z=i*.35;e.position.x=-i*.3;}
  return m;}
const setOp=(m,op)=>m.traverse(e=>{if(e.material){const q=e.material;if(q.userData.o0==null){q.userData.o0=q.opacity;q.userData.t0=q.transparent;}q.opacity=q.userData.o0*op;q.transparent=q.userData.t0||op<.995;}});
let lastDef='';
function draw3(s,ctx){const m=M||(M=build());m.sel(s.art?1:0);
  /* biến dạng mô, chỉ tính lại khi có thay đổi */
  const key=[s.press,s.cc,s.ind,s.tipC,s.hr].map(v=>v.toFixed(3)).join(); const k2=s.press||s.ind||s.hr?key:'phang';
  if(k2!==lastDef){lastDef=k2;for(const g of m.def){const b=g.userData.base,p=g.attributes.position.array;for(let i=0;i<b.length;i+=3){const h=g.userData.hole&&g.userData.hole[i/3];if(g.userData.hole)p[i]=h?mix(b[i],A.x,s.hr*.98):b[i];p[i+1]=(-b[i+2]>5)?b[i+1]:(h?mix(b[i+1],A.y,s.hr*.98):b[i+1])+dispY(b[i],b[i+1],-b[i+2],s);}g.attributes.position.needsUpdate=true;}m.vg.computeVertexNormals();}
  const ar=1+.055*s.pul;{const g=m.ag,b=g.userData.base,p=g.attributes.position.array,cv=g.userData.curve;if(!g.userData.cen){g.userData.cen=[];for(let i=0;i<=120;i++)g.userData.cen.push(cv.getPointAt(i/120));}
    for(let i=0;i<=120;i++){const o=g.userData.cen[i];for(let j=0;j<=24;j++){const k=(i*25+j)*3;{const w=s.hr*cl((6.5+b[k+2])/2);p[k]=mix(o.x+s.ax-A.x,s.ax,w)+(b[k]-o.x)*ar;p[k+1]=mix(o.y+s.ay-A.y,s.ay,w)+(b[k+1]-o.y)*ar;}p[k+2]=o.z+(b[k+2]-o.z)*ar;}}g.attributes.position.needsUpdate=true;}
  /* hồng cầu */
  {const o=new T.Object3D(),cv=m.vg.userData.curve,up=new T.Vector3(0,1,0);for(let i=0;i<m.rn;i++){const [a,r,q,v]=m.rs[i],u=(a+s.t*.03*v)%1,p=cv.getPointAt(u),t=cv.getTangentAt(u),sd=new T.Vector3().crossVectors(up,t).normalize(),n=new T.Vector3().crossVectors(t,sd);
    const c=-p.z,w=sm((c-4)/5),far=c>5.1&&s.wide<.75;p.addScaledVector(sd,Math.cos(q)*r*mix(V.a,.76,w)*.9).addScaledVector(n,Math.sin(q)*r*mix(V.b,.76,w)*.9);if(c<5)p.y+=dispY(p.x,p.y,c,s);o.position.copy(p);o.scale.set(far?0:1,far?0:.55,far?0:1);o.rotation.set(s.t*v+a*9,q,0);o.updateMatrix();m.rbc.setMatrixAt(i,o.matrix);}m.rbc.instanceMatrix.needsUpdate=true;}
  /* ngoài khối mô, mạch máu chỉ dài thêm ra khi máy quay lùi về toàn cảnh */
  {const cut=(g,cb)=>{const cv=g.userData.curve,n=g.index.count/6/(g===m.vg?32:24);if(!g.userData.n0){let i=0;while(i<n&&-cv.getPointAt(i/n).z<cb)i++;g.userData.n0=i;g.userData.n=n;}g.setDrawRange(0,Math.round(mix(g.userData.n0,n,sm(s.wide)))*g.index.count/n);};cut(m.vg,5.3);cut(m.ag,5.1);}
  /* ngực + tim đập */
  m.wide.visible=s.wide>.01;for(const q of m.wm)q.opacity=q.userData.op*s.wide;for(const [k,a] of [['rv',.05],['lv',.06],['epi',.03]]){const h=1-a*s.pul,g=m.org[k];g.scale.setScalar(h);g.position.set(-4.5*(1-h),0,-20.5*(1-h));}m.wx.visible=(s.wide>.3||s.art)&&(s.wire>.05||(s.full&&s.wire>-37));m.wx.material.opacity=.75*Math.max(s.wide,s.art?1:0);
  /* đầu dò */
  const sk=-s.press*PM;m.pr.position.set(0,sk+s.lift*7,-s.cc);m.pr.rotation.x=-s.th;m.bm.position.set(0,sk-.01,-s.cc);m.bm.rotation.x=-s.th;
  if(s.spin>0){m.pr.rotation.set(0,s.spin*PI/2,0);m.bm.rotation.set(0,s.spin*PI/2,0);}
  m.pr.visible=s.lift<.98;m.bm.visible=s.lift<.05;
  /* kim */
  m.nd.visible=s.nd>.02;setOp(m.nd,s.nd);const an=s.ang*PI/180,nd=new T.Vector3(0,Math.sin(an),Math.cos(an));
  m.nd.position.copy(P3(0,-s.d,s.tipC)).addScaledVector(nd,s.back);m.nd.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),nd);
  m.sy.position.y=m.S0+s.syr*5;m.sy.visible=s.syr<.97&&s.nd>.02;if(m.sy.visible&&s.syr>0)setOp(m.sy,1-s.syr);
  const bh=.05+s.blood*2.1;m.bl.scale.y=bh;m.bl.position.y=7.12+bh/2;m.bl.visible=s.blood>.01;m.pl.position.y=7.3+s.blood*2.1;
  /* dây dẫn, catheter */
  const rs=(me,len,on,from)=>{me.visible=on;if(!on)return;const g=me.geometry,n=900,per=g.index.count/n;const i0=Math.round(cl((m.L0-from)/m.LT)*n),i1=Math.round(cl((m.L0+len)/m.LT)*n);g.setDrawRange(i0*per,Math.max(0,i1-i0)*per);};
  const wOn=s.wire>.05||(s.full&&s.wire>-37),cOn=s.full?s.cath>-26:s.cath>.05,cB=s.full?20-s.cath:.2+cl(16-s.cath,0,5); // cB: đốc catheter cách da bao nhiêu cm
  rs(m.wi,s.wire,wOn,s.full?38-s.wire:s.cath>.05?9:8.5);rs(m.ca,s.cath,cOn,cB);
  m.cx.visible=s.wide>.3&&cOn;m.cx.material.opacity=.5*s.wide;
  /* que nong */
  m.dl.visible=m.dh.visible=s.dil>-12;if(m.dl.visible){const p=m.dl.geometry.attributes.position.array,up=new T.Vector3(0,1,0);let o=0;for(let i=0;i<=70;i++){const u=i/70*11,q=s.dil-u,c=m.at(q),t=m.tan(q),sd=new T.Vector3().crossVectors(up,t).normalize(),n=new T.Vector3().crossVectors(t,sd),r=.05+.095*sm(u/1.5);for(let j=0;j<=18;j++){const w=j/18*2*PI,x=Math.cos(w)*r,y=Math.sin(w)*r;p[o++]=c.x+sd.x*x+n.x*y;p[o++]=c.y+sd.y*x+n.y*y;p[o++]=c.z+sd.z*x+n.z*y;}}
    m.dl.geometry.attributes.position.needsUpdate=true;m.dl.geometry.computeVertexNormals();const e=s.dil-11,t=m.tan(e).negate();m.dh.position.copy(m.at(e));m.dh.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),t).multiply(new T.Quaternion().setFromAxisAngle(new T.Vector3(0,1,0),.9*Math.sin(s.dil*2.6)));}
  m.cut.visible=s.skin>.02;m.cut.scale.set(s.dil>0?.17:.05+.02*s.skin,.05+.2*s.skin,1);
  m.kn.visible=s.sca>.02;if(m.kn.visible){const f=1-s.sca;m.kn.position.set(f*1.6,-.12+f*4.5,-ENT-.1*s.skin-f*1.5);setOp(m.kn,cl(s.sca*2));}
  /* bọt khí */
  m.air.visible=s.air>.005;if(m.air.visible){const o=new T.Object3D();for(let i=0;i<m.an;i++){const [a,b,q,c,d]=m.as[i],e=25+6.2*b,x=.6+s.air*52-a*20,on=x>.6,u=Math.min(x,e),p=m.at(u),stop=x>=e,r=(.2+.5*sm((u-4)/16)+.75*sm((u-23)/4))*c;p.x+=Math.cos(q)*r;p.y+=Math.sin(q)*r+(stop?.45+.06*Math.sin(s.t*7+q):0);p.z+=Math.cos(q*2)*r*.6;o.position.copy(p);o.scale.setScalar(on?.45+.9*d:0);o.updateMatrix();m.air.setMatrixAt(i,o.matrix);}m.air.instanceMatrix.needsUpdate=true;}
  m.jt.visible=s.wire>4||(s.full&&wOn&&s.wire<s.cath-20);if(m.jt.visible){const p=m.at(s.wire),t=m.tan(s.wire);m.jt.position.copy(p);const y=new T.Vector3(0,1,0),z=new T.Vector3().crossVectors(t,y).normalize(),y2=new T.Vector3().crossVectors(z,t);m.jt.matrixAutoUpdate=true;m.jt.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(y2.clone().negate(),t,z));m.jt.position.addScaledVector(y2,.17);}
  m.hub.visible=cOn;if(m.hub.visible){const q=-cB,p=m.at(q),t=m.tan(q).negate();m.hub.position.copy(p);m.hub.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),t);}
  /* máy quay */
  const q=s.cam;m.cam.position.set(q[0],q[1],q[2]);m.cam.up.set(0,1,0);m.cam.lookAt(q[3],q[4],q[5]);m.cam.updateMatrixWorld();
  m.r.render(m.S,m.cam);ctx.clearRect(0,0,W3,H3);ctx.drawImage(m.r.domElement,0,0,W3,H3);}
const proj=(x,y,c)=>{const v=P3(x,y,c).project(M.cam);return [(v.x+1)/2*W3,(1-v.y)/2*H3];};

/* ================= SIÊU ÂM MÔ PHỎNG (lấy mẫu đúng mô hình trên) ================= */
const NX=312,NY=234,UXW=4,UYH=3;let NZ=null,uc=null;
function noise(){const R=rng(2024),n=NX*NY,f=[];for(let k=0;k<6;k++){const a=new Float32Array(n);for(let i=0;i<n;i++){const u=Math.max(1e-6,R());a[i]=Math.sqrt(-2*Math.log(u))*.56;}
  const b=new Float32Array(n);for(let y=0;y<NY;y++)for(let x=0;x<NX;x++){let q=0,w=0;const h=1+(y/NY*1.6|0);for(let d=-h;d<=h;d++){const xx=(x+d+NX)%NX;q+=a[y*NX+xx];w++;}b[y*NX+x]=q/w;}f.push(b);}return f;}
const ucv=()=>{const c=document.createElement('canvas');c.width=NX;c.height=NY;return c;};
function pathY(m,len,list){ /* chiếu dây/catheter lên mặt cắt dọc x=0 */const o=[];for(let q=0;q<=len;q+=.06){const p=m.at(q);if(Math.abs(p.x)<.35)o.push([-p.z,p.y]);else break;}return o;}
function drawU(ctx,s,mode,opt){
  if(!NZ)NZ=noise();if(!uc)uc=ucv();const g=uc.getContext('2d'),im=g.createImageData(NX,NY),D=im.data;
  const long=mode==='doc',ct=Math.cos(s.th),st=Math.sin(s.th),sk=-s.press*PM,rA=A.r*(1+.055*s.pul),va=V.a*(1+.05*s.resp),vb=V.b*(1+.07*s.resp);
  const cz=(s.cc+20)*5,k0=Math.floor(cz)%6,k1=(k0+1)%6,fz=cz-Math.floor(cz),n0=NZ[k0],n1=NZ[k1];
  // giao của kim với mặt cắt
  let dot=null;if(!long&&s.nd>.5&&s.back<.3&&s.d>.05){const q=(s.cc-ENT)/(1/s.ta+Math.tan(s.th));if(q>.04&&q<=s.d+.05)dot={e:(q)/ct,q};}
  if(!long&&s.wire>3&&s.back>.3)dot=null;
  // dây dẫn cắt ngang mặt siêu âm
  let wd=null;if(!long&&M&&s.wire>1&&(s.nd<.5||s.back>.3))for(let q=0;q<=s.wire;q+=.04){const p=M.at(q);if(-p.z>=s.cc){wd={x:p.x,e:-p.y};break;}}
  for(let ix=0;ix<NX;ix++){const h=(ix/NX-.5)*UXW;let shade=1,enh=1;
    for(let iy=0;iy<NY;iy++){const e=iy/NY*UYH,x=long?0:h,c=long?s.cc+h:s.cc-e*st,y=sk-e*ct,y0=(s.press>0||s.ind>0)?invY(x,y,c,s):y,d=-y0;
      let I=d<.17?.62:d<.45?.26+.16*Math.pow(Math.max(0,Math.sin(d*46+Math.sin(h*5)*1.3)),6):d<.92?.24+.16*Math.pow(Math.max(0,Math.sin(d*58+h*(long?.6:2.2)+Math.sin(h*3)*.8)),4):.40;
      I+=.55*G(d-.45,.018)+.55*G(d-.92,.02)+.35*G(d-.17,.02);
      if(!long&&h<-1.78&&d>.98&&d<2.2)I=.52;
      if(d>.95)I+=.10*Math.sin(h*4+d*9)*Math.sin(d*5-h*3);
      const bn=2.62+.24*s.hr+.07*Math.sin(h*2.1);if(d>bn)I=.95*G(d-bn,.035)+.10*Math.exp(-(d-bn)*3);
      const rv=Math.hypot(x/va,(y0-V.y)/vb);if(rv<1)I=.035;I+=(long?.5:.5*Math.abs((y0-V.y)/vb))*G((rv-1.02)*vb,.022);
      if(rv<1)enh=Math.min(1.38,enh+.006);
      if(!long||s.hr>.5){const ra=Math.hypot(x-s.ax,y0-s.ay)/rA;if(ra<1)I=.03;I+=(.22+.55*Math.abs((y0-s.ay)/rA))*G((ra-1.04)*rA,.026);if(ra<1)enh=Math.min(1.32,enh+.006);}
      if(I>.04||rv>=1)I*=d>.95?enh:1;
      const i=iy*NX+ix,nz=mix(n0[i],n1[i],fz)/Math.sqrt(1-1.2*fz*(1-fz));I=I*(.22+1.15*nz)*(1-.10*e)+.012;
      if(dot){const dx=h,dy=e-dot.e;I+=1.5*G(dx,.045)*G(dy,.032);if(dy>.05){I*=1-.55*G(dx,.05);for(let r=1;r<5;r++)I+=.42/r*G(dx,.05)*G(dy-r*.13,.016);}}
      if(wd){const dx=h-wd.x,dy=e-wd.e;I+=1.6*G(dx,.05)*G(dy,.04);if(dy>.05)for(let r=1;r<4;r++)I+=.25/r*G(dx,.05)*G(dy-r*.12,.016);}
      const o=i*4,v=255*Math.pow(cl(I),.80);D[o]=v*.93;D[o+1]=v*.97;D[o+2]=v;D[o+3]=255;}}
  g.putImageData(im,0,0);ctx.clearRect(0,0,UW,UH);ctx.imageSmoothingEnabled=true;ctx.imageSmoothingQuality='high';ctx.drawImage(uc,0,0,UW,UH);
  const X=h=>(h/UXW+.5)*UW,Y=e=>e/UYH*UH;
  if(long&&M){const pl=(pts,w,col)=>{ctx.lineCap='round';ctx.lineJoin='round';for(const [ww,a] of [[w*2.6,.25],[w,1]]){ctx.lineWidth=ww;ctx.strokeStyle=col;ctx.globalAlpha=a;ctx.beginPath();pts.forEach(([c,y],i)=>i?ctx.lineTo(X(c-s.cc),Y(-y)):ctx.moveTo(X(c-s.cc),Y(-y)));ctx.stroke();}ctx.globalAlpha=1;};
    if(s.wire>.1)pl(pathY(M,s.wire),4,'#fff');if(s.dil>.1)pl(pathY(M,s.dil),13,'rgba(255,205,140,.92)');if(s.cath>.1){const p=pathY(M,s.cath);pl(p,11,'rgba(255,255,255,.9)');pl(p,4,'#000');}}
  // thước độ sâu
  ctx.fillStyle='rgba(200,225,240,.75)';ctx.font='600 15px Inter';ctx.textAlign='right';for(let k=0;k<=3;k++){const yy=Math.min(UH-2,Math.max(2,Y(k)));ctx.fillRect(UW-12,yy-1,12,2);if(k&&k<3)ctx.fillText(k+' cm',UW-18,yy+5);if(k<3)ctx.fillRect(UW-7,Y(k+.5)-1,7,2);}
  const tag=(t,x,y,c,al,anc='center')=>{ctx.globalAlpha=al;ctx.font=`800 ${VERT?29:22}px Inter`;ctx.textAlign=anc;ctx.lineWidth=6;ctx.lineJoin='round';ctx.strokeStyle='rgba(3,7,12,.9)';ctx.strokeText(t,x,y);ctx.fillStyle=c;ctx.fillText(t,x,y);ctx.globalAlpha=1;};
  const eY=y0=>-(y0+dispY(0,y0,s.cc,s)-sk);
  if(opt.names>0){if(!long){if(s.hr>.35){tag('Tĩnh mạch',X(.82),Y(1.50),'#8cc6ff',opt.names,'left');tag('Động mạch',X(.5),Y(2.42),'#ff8f8f',opt.names,'left');}else{tag('Tĩnh mạch',X(.1),Y(eY(VB))+34,'#8cc6ff',opt.names);tag('Động mạch',X(s.ax),Y(-(s.ay-sk+dispY(s.ax,s.ay,s.cc,s))+A.r)+30,'#ff8f8f',opt.names);}}else{tag('Lòng tĩnh mạch',X(1.05),Y(-V.y)-16,'#8cc6ff',opt.names);if(s.hr>.5)tag('Động mạch cảnh',X(1.0),Y(2.46),'#ff8f8f',opt.names);if(s.wire>.1)tag('Dây dẫn',X(-1.0),Y(1.02)-34,'#fff',opt.names);}}
  if(wd&&opt.names>0){const inA=Math.hypot(wd.x-s.ax,-wd.e-s.ay)<A.r,cc=inA?'#fb7185':'#4ade80',x=X(wd.x),y=Y(wd.e);ctx.globalAlpha=opt.names;ctx.strokeStyle=cc;ctx.lineWidth=3.5;ctx.beginPath();ctx.arc(x,y,19,0,7);ctx.moveTo(x-20,y-8);ctx.lineTo(x-78,y-30);ctx.stroke();tag('Dây dẫn',x-86,y-28,cc,opt.names,'right');ctx.globalAlpha=1;}
  if(dot&&opt.dot>0){const tip=Math.abs(dot.q-s.d)<.07,cc=tip?'#4ade80':'#fb7185',x=X(0),y=Y(dot.e);ctx.globalAlpha=opt.dot;ctx.strokeStyle=cc;ctx.lineWidth=3.5;ctx.beginPath();ctx.arc(x,y,19,0,7);ctx.moveTo(x-20,y-8);ctx.lineTo(x-62,y-34);ctx.stroke();tag(tip?'Đầu kim':'Thân kim',x-70,y-34,cc,opt.dot,'right');ctx.globalAlpha=1;}
}
/* ================= ĐIỆN TIM: ngoại tâm thu khi dây chạm thất phải (> 29 cm trong mô hình) ================= */
const RVL=29;
function beats(sc,st){if(sc._b)return sc._b;const b=[];let t=-3,n=0,last=0;while(t<sc.dur+3){const irr=st(t).wire>RVL;if(irr&&!last){b.push({t:t-.24,v:1});last=1;t+=.86;}else{b.push({t,v:0});last=0;t+=.74;}n++;}return sc._b=b;}
function ecgV(t,B){let y=0;for(const b of B){const d=t-b.t;if(d<-.5||d>.7)continue;
  if(b.v)y+=1.25*G(d-.02,.045)-.75*G(d-.15,.055)-.32*G(d-.33,.08);
  else y+=.13*G(d+.16,.026)-.10*G(d+.026,.009)+1*G(d,.0115)-.24*G(d-.028,.011)+.26*G(d-.25,.045);}return y;}
function drawE(ctx,s,sc,st){ctx.fillStyle='#04090d';ctx.fillRect(0,0,UW,UH);ctx.strokeStyle='rgba(74,222,128,.10)';ctx.lineWidth=1;for(let x=0;x<=UW;x+=26){ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,UH);ctx.stroke();}for(let y=0;y<=UH;y+=26){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(UW,y);ctx.stroke();}
  const B=beats(sc,st),win=4.6,y0=270,am=130;
  ctx.shadowBlur=9;ctx.lineJoin='round';ctx.lineWidth=3.5;let prev=null;const seg=(a,b,c)=>{ctx.strokeStyle=c;ctx.shadowColor=c;ctx.beginPath();a.forEach((p,i)=>i?ctx.lineTo(...p):ctx.moveTo(...p));ctx.stroke();};
  let cur=[],cc=null;for(let x=0;x<=UW;x+=1.5){const t=s.t-win*(1-x/UW),v=ecgV(t,B),pv=B.some(b=>b.v&&t>b.t-.1&&t<b.t+.45),c=pv?'#fb7185':'#4ade80';if(c!==cc){if(cur.length){cur.push([x,y0-v*am]);seg(cur,0,cc);}cur=[];cc=c;}cur.push([x,y0-v*am]);}seg(cur,0,cc);ctx.shadowBlur=0;
  const on=B.some(b=>b.v&&s.t>b.t-.05&&s.t<b.t+2.2);ctx.font='800 26px Inter';ctx.textAlign='left';ctx.fillStyle=on?'#fb7185':'#4ade80';ctx.fillText(on?'Ngoại tâm thu thất':'Nhịp xoang',20,44);}

/* ================= PHỔI TRƯỢT: màng phổi lấp lánh, phần nhu mô chạy theo nhịp thở ================= */
function drawL(ctx,s){if(!NZ)NZ=noise();if(!uc)uc=ucv();const g=uc.getContext('2d'),im=g.createImageData(NX,NY),D=im.data,pl=1.25,n=NZ[1],n2=NZ[3],sh=s.slide?Math.sin(s.t*2*PI/3.2)*20:0;
  for(let ix=0;ix<NX;ix++){const h=(ix/NX-.5)*UXW,rb=Math.max(G(h+1.75,.34),G(h-1.75,.34)),pd=pl+.03*Math.cos(h*1.4);
    for(let iy=0;iy<NY;iy++){const e=iy/NY*UYH,xs=((ix+sh)%NX+NX)%NX,x0=Math.floor(xs),f=xs-x0,q=e<pd-.03?n[iy*NX+ix]:mix(n2[iy*NX+x0],n2[iy*NX+(x0+1)%NX],f)/Math.sqrt(1-1.2*f*(1-f));
      let I=e<.17?.6:e<.5?.27:e<pd?.24+.12*Math.pow(Math.max(0,Math.sin(e*56+h*1.5)),4):.17*Math.exp(-(e-pd)*.55)+.05;I+=.5*G(e-.5,.02);
      I=I*(.2+1.15*q);const rib=e>.72?rb:0;if(rib>.35){I=e<.80?.85*(.5+.6*q):I*.16;}else I+=1.05*G(e-pd,.034)*(.45+.75*q)+.30*G(e-2*pd,.03)*(.5+.5*q);
      const o=(iy*NX+ix)*4,v=255*Math.pow(cl(I+.01),.8);D[o]=v*.93;D[o+1]=v*.97;D[o+2]=v;D[o+3]=255;}}
  g.putImageData(im,0,0);ctx.clearRect(0,0,UW,UH);ctx.imageSmoothingQuality='high';ctx.drawImage(uc,0,0,UW,UH);
  ctx.font='800 22px Inter';ctx.lineWidth=6;ctx.lineJoin='round';ctx.strokeStyle='rgba(3,7,12,.9)';ctx.textAlign='center';for(const [t,x,y,c] of [[s.slide?'Màng phổi trượt qua lại':'Màng phổi đứng yên',UW/2,pl/UYH*UH-22,s.slide?'#4ade80':'#fb7185'],['Xương sườn',86,92,'#dbe7f0'],['Xương sườn',UW-86,92,'#dbe7f0']]){ctx.strokeText(t,x,y);ctx.fillStyle=c;ctx.fillText(t,x,y);}}
function drawV(ctx,sc,lt){let v=sc.vit[0],w=v,u=1;sc.vit.forEach(q=>{const t=parseT(q.at,sc);if(lt>=t){w=v;v=q;u=cl((lt-t)/2.5);}});const f=k=>Math.round(mix(w[k],v[k],u));
  [['SpO₂',f('spo2')+'%',f('spo2')<90],['HA tâm thu',f('ha')+' mmHg',f('ha')<90]].forEach(([k,t,b],i)=>{const x=20+i*300,y=374;ctx.fillStyle='rgba(148,190,220,.10)';ctx.fillRect(x,y,284,82);ctx.textAlign='left';ctx.font='700 19px Inter';ctx.fillStyle='#a9b8c6';ctx.fillText(k,x+14,y+27);ctx.font='800 38px Inter';ctx.fillStyle=b?'#fb7185':'#5cb8f5';ctx.fillText(t,x+14,y+68);});}
/* ================= LAYOUT ================= */
const REC={};
const HUD={wire:['Dây dẫn, tính từ da',s=>Math.max(0,s.wire),18.01],cath:['Catheter, tính từ da',s=>Math.max(0,s.cath),99],dil:['Que nong, tính từ da',s=>Math.max(0,s.dil),99],d:['Độ sâu đầu kim',s=>Math.max(0,s.d),99]};
L.proc=sc=>{const st=mkState(sc);REC[sc.id]={sc,st};const N=sc.notes||[];
  return `<div class="ttp tt3" data-in="0.1"><canvas width="${W3}" height="${H3}" data-c3></canvas><svg width="${W3}" height="${H3}" data-sv>${
   (sc.lines3||[]).map((q,i)=>`<g data-ln="${i}"><line stroke="var(--${q.c||'amber'})" stroke-width="4" stroke-linecap="round" ${q.dash?'stroke-dasharray="9 10"':''}/></g>`).join('')}${
   (sc.labels||[]).map((q,i)=>`<g data-lb="${i}"><line stroke="${q.c?`var(--${q.c})`:'#dbe7f0'}" stroke-width="2.5"/>${q.ring?`<circle r="28" data-rg fill="rgba(255,255,255,.06)" stroke="var(--${q.c||'amber'})" stroke-width="4"/>`:`<circle r="5" fill="${q.c?`var(--${q.c})`:'#fff'}"/>`}<text class="ttl3" ${q.c?`style="fill:var(--${q.c})"`:''} text-anchor="${q.anc||((q.dx||0)<0?'end':'start')}">${esc(q.t)}</text></g>`).join('')}</svg>
   <div class="tthud">${(sc.hud||[]).map((h,i)=>`<div data-hd="${i}">${HUD[h.k][0]}<b></b></div>`).join('')}</div></div>
  <div class="ttp ttr" data-in="0.25"><div class="tth"><span data-ut></span><i>MÔ PHỎNG</i></div><canvas width="${UW}" height="${UH}" data-cu></canvas>
   <div class="ttn">${N.map((n,i)=>`<div class="card ${C(n.c)}" data-nt="${i}" style="border-color:var(--c)"><div><span class="tagc ${C(n.c)}">${esc(n.tag)}</span></div><div class="t">${esc(n.t)}</div></div>`).join('')}</div></div>`;};
L.xq=sc=>{const rb=[...Array(8)].map((_,i)=>{const y=120+i*62,w=175+Math.min(i,4)*22;return `<path d="M480 ${y} C${480-w*.6} ${y-34} ${480-w*1.25} ${y+18} ${480-w*1.32} ${y+92}"/><path d="M640 ${y} C${640+w*.6} ${y-34} ${640+w*1.25} ${y+18} ${640+w*1.32} ${y+92}"/>`;}).join('');
  return `<div class="ttp tt3" data-in="0.1" style="background:#05080c"><svg width="${W3}" height="${H3}" viewBox="0 0 1104 692"><defs><radialGradient id="xl" cx=".5" cy=".55" r=".6"><stop offset="0" stop-color="#0a1016"/><stop offset="1" stop-color="#2a343e"/></radialGradient><filter id="xb"><feGaussianBlur stdDeviation="9"/></filter><filter id="xs"><feGaussianBlur stdDeviation="2"/></filter></defs>
   <path d="M330 40 C240 60 170 130 150 260 C130 420 130 560 150 692 H970 C990 560 990 420 970 260 C950 130 880 60 790 40 Z" fill="#3a4651" filter="url(#xb)"/>
   <path d="M455 80 C360 70 290 150 262 290 C240 420 245 520 262 596 C330 560 420 556 476 590 C486 470 492 330 490 200 C488 130 480 90 455 80Z" fill="url(#xl)" filter="url(#xs)"/><path d="M665 80 C760 70 830 150 858 290 C880 420 875 520 858 596 C820 566 780 560 738 566 C752 470 700 360 640 300 C632 240 630 150 640 110 C645 92 652 84 665 80Z" fill="url(#xl)" filter="url(#xs)"/>
   <path d="M500 60 H622 V230 C690 300 762 420 742 580 C660 620 540 620 486 588 C470 520 470 440 492 372 Z" fill="#8a97a3" opacity=".62" filter="url(#xb)"/>
   <g fill="none" stroke="#aebac5" stroke-width="13" opacity=".26" filter="url(#xs)">${rb}</g><path d="M540 118 C450 84 350 96 250 60 M580 118 C670 84 770 96 870 60" stroke="#ccd6de" stroke-width="20" fill="none" opacity=".42" stroke-linecap="round" filter="url(#xs)"/>
   <g fill="none" stroke="#0b1117" stroke-linecap="round" opacity=".85" filter="url(#xs)"><path d="M560 20 V246" stroke-width="30"/><path d="M560 246 L494 300 M560 246 L640 306" stroke-width="20"/></g>
   <rect x="478" y="282" width="62" height="92" rx="16" fill="rgba(74,222,128,.20)" stroke="var(--green)" stroke-width="3" stroke-dasharray="9 8" data-in="${at(sc.zone_at)}"/>
   <path d="M418 0 C424 60 452 130 486 180 C508 214 510 262 509 318" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" data-a="draw" data-in="${at(sc.cat_at)}"/><circle cx="509" cy="320" r="8" fill="var(--teal)" data-in="${at(sc.zone_at)}"/>
   <g data-in="${at(sc.zone_at)}+1.2"><path d="M560 252 H700 M540 340 H700 M690 256 V336" stroke="var(--amber)" stroke-width="3" fill="none"/><text class="ttl3" x="712" y="246" style="fill:var(--amber)">Carina</text><text class="ttl3" x="712" y="304" style="fill:var(--amber)">khoảng 4 cm</text><text class="ttl3" x="712" y="350" style="fill:var(--amber)">Chỗ nối chủ trên – nhĩ phải</text></g>
   <g data-in="${at(sc.zone_at)}"><path d="M472 330 L330 380" stroke="var(--green)" stroke-width="3"/><text class="ttl3" x="322" y="390" text-anchor="end" style="fill:var(--green)">Vùng đặt đầu catheter</text></g>
   <text x="24" y="40" font-family="Inter" font-size="24" font-weight="800" fill="#dbe7f0">Phải</text><text x="24" y="668" font-family="Inter" font-size="19" font-weight="600" fill="#8ea0b0">Sơ đồ tự vẽ, không phải phim thật</text></svg></div>
  <div class="xqn">${(sc.notes||[]).map(n=>`<div class="card ${C(n.c)}" data-in="${at(n.at)}" data-a="left" data-hl="${at(n.at)}"><span class="tagc ${C(n.c)}">${esc(n.tag)}</span><div class="t">${esc(n.t)}</div></div>`).join('')}</div>`;};
const vis=(q,lt,sc,f=.35)=>{const a=parseT(q.at??0,sc),b=q.out!=null?parseT(q.out,sc):1e9;return cl((lt-a)/f)*cl((b-lt)/f);};
const UT={ngang:'Siêu âm · mặt cắt ngang',doc:'Siêu âm · mặt cắt dọc',ecg:'Monitor',phoi:'Siêu âm · ngực trước'};
function tick(rec,lt,el){const {sc,st}=rec,s=st(lt),$=q=>el.querySelector(q);
  draw3(s,$('[data-c3]').getContext('2d'));
  let mode='ngang';(sc.pane||[]).forEach(p=>{if(lt>=parseT(p.at,sc))mode=p.k;});$('[data-ut]').textContent=UT[mode];const cu=$('[data-cu]').getContext('2d');
  if(mode==='phoi')drawL(cu,s);else if(mode==='ecg'){drawE(cu,s,sc,st);if(sc.vit)drawV(cu,sc,lt);}else drawU(cu,s,mode,{names:sc.names===false?0:vis({at:sc.names??0,out:sc.names_out},lt,sc),dot:sc.dot!=null?vis({at:sc.dot,out:sc.dot_out},lt,sc):0});
  const pt=p=>p==='tip'?[0,-s.d,s.tipC]:p==='wire'?(v=>[v.x,v.y,-v.z])(M.at(s.wire)):p==='cath'?(v=>[v.x,v.y,-v.z])(M.at(s.cath)):p==='hub'?(v=>[v.x,v.y,-v.z])(M.at(s.cath-20)):p==='tail'?(v=>[v.x,v.y,-v.z])(M.at(s.wire-38)):p==='dil'?(v=>[v.x,v.y,-v.z])(M.at(s.dil)):p;
  (sc.labels||[]).forEach((q,i)=>{const g=$(`[data-lb="${i}"]`);g.style.opacity=vis(q,lt,sc);const [x,y]=proj(...pt(q.p)),X=x+(q.dx||0),Y=y+(q.dy||0),l=g.children[0],o=g.children[1],t=g.children[2];l.setAttribute('x1',x);l.setAttribute('y1',y);l.setAttribute('x2',X);l.setAttribute('y2',Y);if(q.ring){o.setAttribute('r',27+4*Math.sin(lt*4));const k=Math.hypot(X-x,Y-y)||1;l.setAttribute('x1',x+(X-x)*30/k);l.setAttribute('y1',y+(Y-y)*30/k);}o.setAttribute('cx',x);o.setAttribute('cy',y);t.setAttribute('x',X+((q.dx||0)<0?-8:8));t.setAttribute('y',Y+(Math.abs(q.dy||0)>Math.abs(q.dx||0)?((q.dy<0)?-8:26):8));});
  (sc.lines3||[]).forEach((q,i)=>{const l=$(`[data-ln="${i}"]`);l.style.opacity=vis(q,lt,sc);const [a,b]=proj(...q.a),[c,d]=proj(...q.b),e=l.children[0];e.setAttribute('x1',a);e.setAttribute('y1',b);e.setAttribute('x2',c);e.setAttribute('y2',d);});
  (sc.hud||[]).forEach((h,i)=>{const e=$(`[data-hd="${i}"]`),v=HUD[h.k][1](s);e.style.opacity=vis(h,lt,sc);e.lastChild.textContent=v.toFixed(h.k==='d'?1:0).replace('.',',')+' cm';e.classList.toggle('hot',v>HUD[h.k][2]);});
  (sc.notes||[]).forEach((n,i)=>{const nx=(sc.notes||[])[i+1];$(`[data-nt="${i}"]`).style.opacity=vis({at:n.at??0,out:n.out??(nx?nx.at:null)},lt,sc);});
}
window.PROC={REC,derive,get M(){return M;}};
const pv=window.THEME_TICK;
window.THEME_TICK=(t,cur,SC)=>{if(pv)pv(t,cur,SC);const S=SC[cur];if(!S||!REC[S.sc.id])return;tick(REC[S.sc.id],Math.max(0,t-S.sc.start),S.el);};
})();
