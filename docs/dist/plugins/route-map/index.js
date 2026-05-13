var k="route-map",I="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css",C="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js",S="data/place_coords.json",g=null,A=0,y=null;function T(){return window.L?Promise.resolve():g||(g=new Promise((r,i)=>{if(!document.querySelector('link[href*="leaflet"]')){let t=document.createElement("link");t.rel="stylesheet",t.href=I,document.head.appendChild(t)}let n=document.createElement("script");n.src=C,n.onload=r,n.onerror=i,document.head.appendChild(n)}),g)}function _(r,i){return(r.places||i||"").split(/[→,\n]+/).map(t=>t.trim()).filter(Boolean)}function z(r,i,n,t){let l=c=>c*Math.PI/180,p=l(t-i),s=Math.sin(p)*Math.cos(l(n)),u=Math.cos(l(r))*Math.sin(l(n))-Math.sin(l(r))*Math.cos(l(n))*Math.cos(p);return(Math.atan2(s,u)*180/Math.PI+360)%360}function P(r,i,n,t){return[(r+n)/2,(i+t)/2]}function j(r,i){let n=String(r),t=n.length>3?"9px":n.length>2?"10px":"11px",l=n.length>3?30:n.length>2?26:22;return window.L.divIcon({html:`<div style="
      width:${l}px;height:22px;border-radius:11px;
      background:${i};border:2px solid #fff;
      color:#fff;font-size:${t};font-weight:bold;
      display:flex;align-items:center;justify-content:center;
      box-shadow:0 1px 3px rgba(0,0,0,.4);padding:0 2px;
    ">${n}</div>`,className:"",iconSize:[l,22],iconAnchor:[l/2,11]})}function N(r){return window.L.divIcon({html:`<div style="
      width:0;height:0;
      border-left:6px solid transparent;
      border-right:6px solid transparent;
      border-bottom:12px solid #c0392b;
      transform:rotate(${r}deg);
      transform-origin:center 8px;
      opacity:0.85;
    "></div>`,className:"",iconSize:[12,12],iconAnchor:[6,6]})}function R(r){if(!y)return null;let i=y[r];if(Array.isArray(i)&&i.length>=2){let[n,t]=[Number(i[0]),Number(i[1])];if(isFinite(n)&&isFinite(t))return{lon:n,lat:t}}return null}function F(r,i,n){T().then(()=>{let t=window.L,l=document.getElementById(r);if(!l)return;let p=i.map((e,o)=>{let a=R(e);return a?{name:e,lat:a.lat,lon:a.lon,idx:o+1}:{name:e,lat:null,lon:null,idx:o+1}}),s=p.filter(e=>e.lat!==null),u=p.filter(e=>e.lat===null);if(u.length){let e=document.getElementById(r+"-missing");e&&(e.textContent="\u5750\u6807\u7F3A\u5931\uFF1A"+u.map(o=>`${o.idx}.${o.name}`).join("\u3001"))}if(s.length<1){l.innerHTML='<p style="color:#999;padding:8px">\u65E0\u53EF\u7528\u5750\u6807\u6570\u636E</p>';return}let c=t.map(l,{scrollWheelZoom:!1});t.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",{attribution:"\xA9 OpenStreetMap",maxZoom:12}).addTo(c);let d=s.map(e=>[e.lat,e.lon]);t.polyline(d,{color:"#c0392b",weight:2.5,opacity:.8}).addTo(c);for(let e=0;e<s.length-1;e++){let o=s[e],a=s[e+1];if(o.lat===a.lat&&o.lon===a.lon)continue;let m=z(o.lat,o.lon,a.lat,a.lon),[w,b]=P(o.lat,o.lon,a.lat,a.lon);t.marker([w,b],{icon:N(m),interactive:!1}).addTo(c)}let x=s[0].idx,f=s[s.length-1].idx,h=new Map;s.forEach(e=>{let o=`${e.lat},${e.lon}`;h.has(o)||h.set(o,{lat:e.lat,lon:e.lon,name:e.name,indices:[]}),h.get(o).indices.push(e.idx)}),h.forEach(({lat:e,lon:o,name:a,indices:m})=>{let w=m.includes(x),b=m.includes(f),$=w?"#27ae60":b?"#8e44ad":"#2980b9",v=m.join(","),L=t.marker([e,o],{icon:j(v,$)}).addTo(c),E=m.map(M=>`${M}.`).join(" ");L.bindPopup(`<b>${E} <a href="#${encodeURIComponent(a)}">${a}</a></b>`)}),c.fitBounds(t.latLngBounds(d),{padding:[24,24]})}).catch(t=>console.error("[route-map] Leaflet \u52A0\u8F7D\u5931\u8D25:",t))}var B={name:k,version:"1.0.0",description:"::: route \u5757\u6E32\u67D3\u4E3A\u5E26\u7BAD\u5934\u7684 Leaflet \u8DEF\u7EBF\u5730\u56FE",async init(r,{COORDS_URL:i=S}={}){fetch(i).then(t=>t.json()).then(t=>{y=t}).catch(t=>console.warn("[route-map] \u5750\u6807\u6570\u636E\u52A0\u8F7D\u5931\u8D25:",t)),r.hooks.onAfterRender.add(async(t,l)=>{let p=/<div class="semantic-block" data-block-type="route" data-meta='([^']*)' hidden><\/div>/g;if(!p.test(t))return t;p.lastIndex=0;let s=[];return t=t.replace(p,(u,c)=>{let d={};try{d=JSON.parse(c.replace(/&#39;/g,"'"))}catch{return u}let x=_(d,""),f=d.title||"",h=`route-map-${++A}`,e=d.width||"100%",o=d.height||"260px",a=o==="square"?`width:${e};aspect-ratio:1/1;`:`width:${e};height:${o};`;return s.push({mapId:h,places:x,title:f}),`
          <div class="route-map-wrap">
            ${f?`<div class="route-map-title">${f}</div>`:""}
            <div id="${h}" style="${a}border-radius:4px;overflow:hidden;"></div>
            <div id="${h}-missing" style="font-size:11px;color:#999;margin-top:3px;"></div>
          </div>`}),s.length&&setTimeout(()=>{for(let{mapId:u,places:c,title:d}of s)F(u,c,d)},0),t});let n=document.createElement("style");n.textContent=`
      .route-map-wrap { margin: 12px 0; }
      .route-map-title {
        font-size: 13px; font-weight: bold;
        color: #555; margin-bottom: 4px;
      }
    `,document.head.appendChild(n)}};export{B as default};
