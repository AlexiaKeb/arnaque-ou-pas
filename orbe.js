/* Le personnage en 3D des pages (présentation, fiches). Un seul WebGL, recopié dans chaque dessin visible.
   Sans WebGL, le dessin d'origine reste en place. Même goutte que dans l'appli (index.html). */
(()=>{const calme=matchMedia('(prefers-reduced-motion:reduce)').matches,gc=document.createElement('canvas');gc.width=gc.height=480;let g=null;try{g=gc.getContext('webgl',{alpha:true,premultipliedAlpha:true,antialias:false})}catch{}if(!g)return;
const sh=(t,x)=>{const s=g.createShader(t);g.shaderSource(s,x);g.compileShader(s);return s},P=g.createProgram();g.attachShader(P,sh(g.VERTEX_SHADER,"attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}"));
g.attachShader(P,sh(g.FRAGMENT_SHADER,`precision highp float;uniform float t,s;uniform vec3 c;uniform vec2 m;
void main(){vec2 p=(gl_FragCoord.xy/240.-1.)*1.28;float a=atan(p.y,p.x);
 float r=.985+.022*sin(a*3.+t*1.3)+.016*sin(a*5.-t*1.9)+.012*sin(a*2.-t*.8);
 float k=abs(fract(a/6.28318*15.+t*.05)-.5)*2.;r+=s*(.24*pow(k,2.2)*(.8+.2*sin(t*9.+floor(a*2.4)*2.))-.06);
 float d=length(p)/r,al=1.-smoothstep(.978,1.,d);if(al<=0.){gl_FragColor=vec4(0.);return;}
 float z=sqrt(max(0.,1.-d*d));vec3 n=normalize(vec3(p/r,z));
 n.xy+=.10*vec2(sin(n.y*5.+t*1.1),cos(n.x*5.-t*.9))*(1.-z*.6);n=normalize(n);
 float f=pow(1.-z,1.9);
 vec3 ir=.5+.5*cos(6.28318*(vec3(0.,.33,.62)+n.x*.30-n.y*.42+t*.05+f*.55));
 vec3 v=mix(vec3(.05,.082,.07),c*.30,.35*(1.-z)+.12);
 v+=f*mix(c,ir,.55)*1.15;
 vec2 l=vec2(-.42,.52)+m*.12;float h=1.-smoothstep(.10,.34,length((n.xy-l)*vec2(1.,1.5)));v+=h*.62*vec3(.95,1.,.98);
 float h2=1.-smoothstep(.02,.09,length(n.xy-vec2(-.68,.18)-m*.1));v+=h2*.5;
 v+=.30*c*smoothstep(.35,.95,-n.y)*smoothstep(.0,.6,1.-z);
 gl_FragColor=vec4(min(v,1.)*al,al);}`));
g.linkProgram(P);if(!g.getProgramParameter(P,g.LINK_STATUS))return;g.useProgram(P);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const A=g.getAttribLocation(P,'a');g.enableVertexAttribArray(A);g.vertexAttribPointer(A,2,g.FLOAT,false,0,0);
const U=n=>g.getUniformLocation(P,n),ut=U('t'),us=U('s'),uc=U('c'),um=U('m'),L=[],D=document.documentElement;let mx=0,my=0,perdu=false;
const css=document.createElement('style');css.textContent='.o3{position:relative;aspect-ratio:1;display:block}.o3>canvas{position:absolute;inset:-10%;width:120%;height:120%}.o3>svg{position:absolute;inset:0;width:100%!important;height:100%!important;margin:0!important;transform:none!important}.o3 .bob>path:first-child{display:none}';document.head.append(css);
const vu=new IntersectionObserver(l=>l.forEach(e=>{const o=L.find(o=>o.w==e.target);if(o)o.v=e.isIntersecting}),{rootMargin:'60px'});
function peint(o,t){o.s+=(o.S-o.s)*(calme?1:.09);o.c=o.c.map((x,i)=>x+(o.C[i]-x)*(calme?1:.09));g.uniform1f(ut,t+o.d);g.uniform1f(us,o.s);g.uniform3fv(uc,o.c);g.uniform2f(um,mx,-my);g.clear(g.COLOR_BUFFER_BIT);g.drawArrays(g.TRIANGLES,0,3);o.x.clearRect(0,0,480,480);o.x.drawImage(gc,0,0)}
// Habille chaque dessin ; l'humeur se lit dans le dessin (bouche ouverte = danger, paupières = méfiance)
self.orbe=()=>{document.querySelectorAll('svg.face').forEach(f=>{let w=f.parentNode.classList.contains('o3')?f.parentNode:null,o=w&&L.find(o=>o.w==w);if(!w){w=document.createElement('div');w.className='face o3';w.setAttribute('aria-hidden','true');f.replaceWith(w);const c=document.createElement('canvas');c.width=c.height=480;w.append(c,f);o={w,x:c.getContext('2d'),v:true,s:0,c:[.3,.95,.64],d:L.length*7};L.push(o);vu.observe(w)}
f.classList.remove('face');const r=f.querySelector('ellipse'),m=f.querySelector('path[d^="M28"]');o.S=r?1:m?.12:0;o.C=r?[1,.35,.28]:m?[1,.79,.24]:[.3,.95,.64];if(calme||perdu)requestAnimationFrame(()=>peint(o,1))})};
gc.addEventListener('webglcontextlost',()=>{perdu=true;css.textContent=css.textContent.replace('.o3 .bob>path:first-child{display:none}','');L.forEach(o=>o.w.querySelector('canvas').remove())});
orbe();if(!calme)requestAnimationFrame(function f(t){if(perdu)return;requestAnimationFrame(f);if(document.hidden)return;const y=D.style;mx+=((+y.getPropertyValue('--x')||0)-mx)*.1;my+=((+y.getPropertyValue('--y')||0)-my)*.1;L.forEach(o=>o.v&&peint(o,t/1000))})})();
