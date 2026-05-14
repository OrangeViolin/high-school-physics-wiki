var _="route-map",I="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css",k="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js",C="data/place_coords.json",g=null,S=0,y=null;function T(){return window.L?Promise.resolve():g||(g=new Promise((o,r)=>{if(!document.querySelector('link[href*="leaflet"]')){let t=document.createElement("link");t.rel="stylesheet",t.href=I,document.head.appendChild(t)}let n=document.createElement("script");n.src=k,n.onload=o,n.onerror=r,document.head.appendChild(n)}),g)}function A(o,r){return(o.places||r||"").split(/[→,\n]+/).map(t=>t.trim()).filter(Boolean)}function z(o,r,n,t){let a=c=>c*Math.PI/180,p=a(t-r),l=Math.sin(p)*Math.cos(a(n)),u=Math.cos(a(o))*Math.sin(a(n))-Math.sin(a(o))*Math.cos(a(n))*Math.cos(p);return(Math.atan2(l,u)*180/Math.PI+360)%360}function P(o,r,n,t){return[(o+n)/2,(r+t)/2]}function j(o,r){let n=String(o),t=n.length>3?"9px":n.length>2?"10px":"11px",a=n.length>3?30:n.length>2?26:22;return window.L.divIcon({html:`<div style="
      width:${a}px;height:22px;border-radius:11px;
      background:${r};border:2px solid #fff;
      color:#fff;font-size:${t};font-weight:bold;
      display:flex;align-items:center;justify-content:center;
      box-shadow:0 1px 3px rgba(0,0,0,.4);padding:0 2px;
    ">${n}</div>`,className:"",iconSize:[a,22],iconAnchor:[a/2,11]})}function N(o){return window.L.divIcon({html:`<div style="
      width:0;height:0;
      border-left:6px solid transparent;
      border-right:6px solid transparent;
      border-bottom:12px solid #c0392b;
      transform:rotate(${o}deg);
      transform-origin:center 8px;
      opacity:0.85;
    "></div>`,className:"",iconSize:[12,12],iconAnchor:[6,6]})}function R(o){if(!y)return null;let r=y[o];if(Array.isArray(r)&&r.length>=2){let[n,t]=[Number(r[0]),Number(r[1])];if(isFinite(n)&&isFinite(t))return{lon:n,lat:t}}return null}function F(o,r,n){T().then(()=>{let t=window.L,a=document.getElementById(o);if(!a)return;let p=r.map((e,i)=>{let s=R(e);return s?{name:e,lat:s.lat,lon:s.lon,idx:i+1}:{name:e,lat:null,lon:null,idx:i+1}}),l=p.filter(e=>e.lat!==null),u=p.filter(e=>e.lat===null);if(u.length){let e=document.getElementById(o+"-missing");if(e){let i=window._routeMapT?.("map_missing_coords")??"\u5750\u6807\u7F3A\u5931";e.textContent=i+"\uFF1A"+u.map(s=>`${s.idx}.${s.name}`).join("\u3001")}}if(l.length<1){let e=window._routeMapT?.("no_coord")??"\u65E0\u53EF\u7528\u5750\u6807\u6570\u636E";a.innerHTML=`<p style="color:#999;padding:8px">${e}</p>`;return}let c=t.map(a,{scrollWheelZoom:!1});t.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",{attribution:"\xA9 OpenStreetMap",maxZoom:12}).addTo(c);let d=l.map(e=>[e.lat,e.lon]);t.polyline(d,{color:"#c0392b",weight:2.5,opacity:.8}).addTo(c);for(let e=0;e<l.length-1;e++){let i=l[e],s=l[e+1];if(i.lat===s.lat&&i.lon===s.lon)continue;let h=z(i.lat,i.lon,s.lat,s.lon),[w,b]=P(i.lat,i.lon,s.lat,s.lon);t.marker([w,b],{icon:N(h),interactive:!1}).addTo(c)}let x=l[0].idx,f=l[l.length-1].idx,m=new Map;l.forEach(e=>{let i=`${e.lat},${e.lon}`;m.has(i)||m.set(i,{lat:e.lat,lon:e.lon,name:e.name,indices:[]}),m.get(i).indices.push(e.idx)}),m.forEach(({lat:e,lon:i,name:s,indices:h})=>{let w=h.includes(x),b=h.includes(f),L=w?"#27ae60":b?"#8e44ad":"#2980b9",$=h.join(","),v=t.marker([e,i],{icon:j($,L)}).addTo(c),M=h.map(E=>`${E}.`).join(" ");v.bindPopup(`<b>${M} <a href="#${encodeURIComponent(s)}">${s}</a></b>`)}),c.fitBounds(t.latLngBounds(d),{padding:[24,24]})}).catch(t=>console.error("[route-map] Leaflet \u52A0\u8F7D\u5931\u8D25:",t))}var B={name:_,version:"1.0.0",description:"::: route \u5757\u6E32\u67D3\u4E3A\u5E26\u7BAD\u5934\u7684 Leaflet \u8DEF\u7EBF\u5730\u56FE",async init(o,{COORDS_URL:r=C}={}){window._routeMapT=t=>o.t?.(t)??t,fetch(r).then(t=>t.json()).then(t=>{y=t}).catch(t=>console.warn("[route-map] \u5750\u6807\u6570\u636E\u52A0\u8F7D\u5931\u8D25:",t)),o.hooks.onAfterRender.add(async(t,a)=>{let p=/<div class="semantic-block" data-block-type="route" data-meta='([^']*)' hidden><\/div>/g;if(!p.test(t))return t;p.lastIndex=0;let l=[];return t=t.replace(p,(u,c)=>{let d={};try{d=JSON.parse(c.replace(/&#39;/g,"'"))}catch{return u}let x=A(d,""),f=d.title||"",m=`route-map-${++S}`,e=d.width||"100%",i=d.height||"260px",s=i==="square"?`width:${e};aspect-ratio:1/1;`:`width:${e};height:${i};`;return l.push({mapId:m,places:x,title:f}),`
          <div class="route-map-wrap">
            ${f?`<div class="route-map-title">${f}</div>`:""}
            <div id="${m}" style="${s}border-radius:4px;overflow:hidden;"></div>
            <div id="${m}-missing" style="font-size:11px;color:#999;margin-top:3px;"></div>
          </div>`}),l.length&&setTimeout(()=>{for(let{mapId:u,places:c,title:d}of l)F(u,c,d)},0),t});let n=document.createElement("style");n.textContent=`
      .route-map-wrap { margin: 12px 0; }
      .route-map-title {
        font-size: 13px; font-weight: bold;
        color: #555; margin-bottom: 4px;
      }
    `,document.head.appendChild(n)}};export{B as default};
