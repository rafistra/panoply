# ---- berkas model yang dipadatkan, hanya di halaman uji: satu pembuka untuk semua data ----
PJ=open('padat/buka.js').read().strip().rstrip(';')
tk("const bacaB=(x,T)=>{const s=atob(x),b=new Uint8Array(s.length);for(let i=0;i<b.length;i++)b[i]=s.charCodeAt(i);return new T(b.buffer)};",PJ+";const buka64=PDTM.buka64,bacaB=(x,T)=>new T(buka64(x).buffer);")
tk("s=atob(j.b),b=new Uint8Array(s.length);for(let i=0;i<s.length;i++)b[i]=s.charCodeAt(i);j.b=b;","b=buka64(j.b);j.b=b;")
tk("const t=atob(j.glb),b=new Uint8Array(t.length);for(let k=0;k<t.length;k++)b[k]=t.charCodeAt(k);","const b=buka64(j.glb);")
tk("const s=atob(j.d),b=new Uint8Array(s.length);for(let i=0;i<b.length;i++)b[i]=s.charCodeAt(i);const x=new THREE.Data3DTexture","const b=buka64(j.d);const x=new THREE.Data3DTexture")
tk("urai64=(b,T)=>{const s=atob(b),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return new T(u.buffer)};","urai64=(b,T)=>new T(buka64(b).buffer);")
tk("const u64=(s,T)=>{const x=atob(s),b=new Uint8Array(x.length);for(let i=0;i<b.length;i++)b[i]=x.charCodeAt(i);return new T(b.buffer)};","const u64=(s,T)=>new T(buka64(s).buffer);")
