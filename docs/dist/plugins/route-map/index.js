var _="route-map",C="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css",I="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js",k="data/place_coords.json",g=null,S=0,y=null;function T(){return window.L?Promise.resolve():g||(g=new Promise((o,a)=>{if(!document.querySelector('link[href*="leaflet"]')){let t=document.createElement("link");t.rel="stylesheet",t.href=C,document.head.appendChild(t)}let n=document.createElement("script");n.src=I,n.onload=o,n.onerror=a,document.head.appendChild(n)}),g)}function A(o,a){return(o.places||a||"").split(/[→,\n]+/).map(t=>t.trim()).filter(Boolean)}function z(o,a,n,t){let s=c=>c*Math.PI/180,p=s(t-a),l=Math.sin(p)*Math.cos(s(n)),u=Math.cos(s(o))*Math.sin(s(n))-Math.sin(s(o))*Math.cos(s(n))*Math.cos(p);return(Math.atan2(l,u)*180/Math.PI+360)%360}function N(o,a,n,t){return[(o+n)/2,(a+t)/2]}function P(o,a){let n=String(o),t=n.length>3?"9px":n.length>2?"10px":"11px",s=n.length>3?30:n.length>2?26:22;return window.L.divIcon({html:`<div style="
      width:${s}px;height:22px;border-radius:11px;
      background:${a};border:2px solid #fff;
      color:#fff;font-size:${t};font-weight:bold;
      display:flex;align-items:center;justify-content:center;
      box-shadow:0 1px 3px rgba(0,0,0,.4);padding:0 2px;
    ">${n}</div>`,className:"",iconSize:[s,22],iconAnchor:[s/2,11]})}function j(o){return window.L.divIcon({html:`<div style="
      width:0;height:0;
      border-left:6px solid transparent;
      border-right:6px solid transparent;
      border-bottom:12px solid #c0392b;
      transform:rotate(${o}deg);
      transform-origin:center 8px;
      opacity:0.85;
    "></div>`,className:"",iconSize:[12,12],iconAnchor:[6,6]})}function R(o){if(!y)return null;let a=y[o];if(Array.isArray(a)&&a.length>=2){let[n,t]=[Number(a[0]),Number(a[1])];if(isFinite(n)&&isFinite(t))return{lon:n,lat:t}}return null}function F(o,a,n){T().then(()=>{let t=window.L,s=document.getElementById(o);if(!s)return;let p=a.map((e,i)=>{let r=R(e);return r?{name:e,lat:r.lat,lon:r.lon,idx:i+1}:{name:e,lat:null,lon:null,idx:i+1}}),l=p.filter(e=>e.lat!==null),u=p.filter(e=>e.lat===null);if(u.length){let e=document.getElementById(o+"-missing");if(e){let i=window._routeMapT?.("map_missing_coords")??"Missing coords";e.textContent=i+"\uFF1A"+u.map(r=>`${r.idx}.${r.name}`).join("\u3001")}}if(l.length<1){let e=window._routeMapT?.("no_coord")??"No coordinate data";s.innerHTML=`<p style="color:#999;padding:8px">${e}</p>`;return}let c=t.map(s,{scrollWheelZoom:!1});t.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",{attribution:"\xA9 OpenStreetMap",maxZoom:12}).addTo(c);let d=l.map(e=>[e.lat,e.lon]);t.polyline(d,{color:"#c0392b",weight:2.5,opacity:.8}).addTo(c);for(let e=0;e<l.length-1;e++){let i=l[e],r=l[e+1];if(i.lat===r.lat&&i.lon===r.lon)continue;let f=z(i.lat,i.lon,r.lat,r.lon),[w,b]=N(i.lat,i.lon,r.lat,r.lon);t.marker([w,b],{icon:j(f),interactive:!1}).addTo(c)}let x=l[0].idx,h=l[l.length-1].idx,m=new Map;l.forEach(e=>{let i=`${e.lat},${e.lon}`;m.has(i)||m.set(i,{lat:e.lat,lon:e.lon,name:e.name,indices:[]}),m.get(i).indices.push(e.idx)}),m.forEach(({lat:e,lon:i,name:r,indices:f})=>{let w=f.includes(x),b=f.includes(h),L=w?"#27ae60":b?"#8e44ad":"#2980b9",$=f.join(","),v=t.marker([e,i],{icon:P($,L)}).addTo(c),M=f.map(E=>`${E}.`).join(" ");v.bindPopup(`<b>${M} <a href="#${encodeURIComponent(r)}">${r}</a></b>`)}),c.fitBounds(t.latLngBounds(d),{padding:[24,24]})}).catch(t=>console.error("[route-map] Leaflet load failed:",t))}var B={name:_,version:"1.0.0",description:"::: route \u5757\u6E32\u67D3\u4E3A\u5E26\u7BAD\u5934\u7684 Leaflet \u8DEF\u7EBF\u5730\u56FE",async init(o,{COORDS_URL:a=k}={}){window._routeMapT=t=>o.t?.(t)??t,fetch(a).then(t=>t.json()).then(t=>{y=t}).catch(t=>console.warn("[route-map] Coordinate data load failed:",t)),o.hooks.onAfterRender.add(async(t,s)=>{let p=/<div class="semantic-block" data-block-type="route" data-meta='([^']*)' hidden><\/div>/g;if(!p.test(t))return t;p.lastIndex=0;let l=[];return t=t.replace(p,(u,c)=>{let d={};try{d=JSON.parse(c.replace(/&#39;/g,"'"))}catch{return u}let x=A(d,""),h=d.title||"",m=`route-map-${++S}`,e=d.width||"100%",i=d.height||"260px",r=i==="square"?`width:${e};aspect-ratio:1/1;`:`width:${e};height:${i};`;return l.push({mapId:m,places:x,title:h}),`
          <div class="route-map-wrap">
            ${h?`<div class="route-map-title">${h}</div>`:""}
            <div id="${m}" style="${r}border-radius:4px;overflow:hidden;"></div>
            <div id="${m}-missing" style="font-size:11px;color:#999;margin-top:3px;"></div>
          </div>`}),l.length&&setTimeout(()=>{for(let{mapId:u,places:c,title:d}of l)F(u,c,d)},0),t});let n=document.createElement("style");n.textContent=`
      .route-map-wrap { margin: 12px 0; }
      .route-map-title {
        font-size: 13px; font-weight: bold;
        color: #555; margin-bottom: 4px;
      }
    `,document.head.appendChild(n)}};export{B as default};
