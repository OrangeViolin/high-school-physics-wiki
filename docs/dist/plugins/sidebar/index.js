import{TYPE_LABELS as y}from"@wiki/local/config/types.js";function o(e){return String(e).replace(/[&<>"']/g,i=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[i])}var g={async init(e){e.renderSidebar=(i,r)=>p(i,r,e)}};function p(e,i,r){m(e,r),u(e,r);let n=document.getElementById("sidebar"),t=document.getElementById("sidebar-portrait"),a=document.getElementById("sidebar-map");n&&(n.hidden=(!i||i.hidden)&&(!t||t.hidden)&&(!a||a.hidden))}function m(e,i){let r=document.getElementById("sidebar-portrait");if(!r)return;let n=[];if(Array.isArray(e.images)&&e.images.length?n=e.images.map(t=>({src:t.file||t.src||"",caption:t.caption||"",credit:t.credit||""})):e.image&&(n=[{src:e.image,caption:e.image_caption||"",credit:e.image_credit||""}]),!n.length){r.hidden=!0,r.innerHTML="";return}r.hidden=!1,r.innerHTML=n.map((t,a)=>`
    <div class="portrait-item${a>0?" portrait-item--sep":""}">
      <a href="${o(t.src)}" target="_blank" rel="noopener" class="portrait-zoom" title="${i?.t?.("map_zoom")??"Click to enlarge"}">
        <img src="${o(t.src)}"
             alt="${o(t.caption||e.label||"")}"
             loading="lazy"
             onerror="this.closest('.portrait-item').style.display='none'">
      </a>
      ${t.caption?`<figcaption>${o(t.caption)}${t.credit?`<br><span class="credit">${o(t.credit)}</span>`:""}</figcaption>`:""}
    </div>`).join("")}function u(e,i){let r=document.getElementById("sidebar-map");if(!r)return;let n=e.coords;if(!Array.isArray(n)||n.length<2){r.hidden=!0,r.innerHTML="";return}let[t,a]=n,c=e.coords_name||e.label||"",d=e.coords_source?`<span class="map-source">${o(e.coords_source)}</span>`:"",s=.4,l=`https://www.openstreetmap.org/export/embed.html?bbox=${`${t-s},${a-s},${t+s},${a+s}`}&layer=mapnik&marker=${a},${t}`;r.hidden=!1,r.innerHTML=`
    <iframe
      src="${l}"
      style="width:100%;height:180px;border:none;display:block;"
      loading="lazy"
      title="${o(c)} ${i?.t?.("map_iframe_title")??"Map"}"
      referrerpolicy="no-referrer">
    </iframe>
    <div class="map-caption">${o(c)}${d}</div>`}export{g as default};
