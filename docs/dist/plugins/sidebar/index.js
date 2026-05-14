import{TYPE_LABELS as b}from"@wiki/local/config/types.js";function a(e){return String(e).replace(/[&<>"']/g,i=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[i])}var g={async init(e){e.renderSidebar=(i,r)=>p(i,r,e)}};function p(e,i,r){m(e,r),u(e,r);let n=document.getElementById("sidebar"),t=document.getElementById("sidebar-portrait"),o=document.getElementById("sidebar-map");n&&(n.hidden=(!i||i.hidden)&&(!t||t.hidden)&&(!o||o.hidden))}function m(e,i){let r=document.getElementById("sidebar-portrait");if(!r)return;let n=[];if(Array.isArray(e.images)&&e.images.length?n=e.images.map(t=>({src:t.file||t.src||"",caption:t.caption||"",credit:t.credit||""})):e.image&&(n=[{src:e.image,caption:e.image_caption||"",credit:e.image_credit||""}]),!n.length){r.hidden=!0,r.innerHTML="";return}r.hidden=!1,r.innerHTML=n.map((t,o)=>`
    <div class="portrait-item${o>0?" portrait-item--sep":""}">
      <a href="${a(t.src)}" target="_blank" rel="noopener" class="portrait-zoom" title="${i?.t?.("map_zoom")??"Click to enlarge"}">
        <img src="${a(t.src)}"
             alt="${a(t.caption||e.label||"")}"
             loading="lazy"
             onerror="this.closest('.portrait-item').style.display='none'">
      </a>
      ${t.caption?`<figcaption>${a(t.caption)}${t.credit?`<br><span class="credit">${a(t.credit)}</span>`:""}</figcaption>`:""}
    </div>`).join("")}function u(e,i){let r=document.getElementById("sidebar-map");if(!r)return;let n=e.coords;if(!Array.isArray(n)||n.length<2){r.hidden=!0,r.innerHTML="";return}let[t,o]=n,c=e.coords_name||e.label||"",d=e.coords_source?`<span class="map-source">${a(e.coords_source)}</span>`:"",s=.4,l=`https://www.openstreetmap.org/export/embed.html?bbox=${`${t-s},${o-s},${t+s},${o+s}`}&layer=mapnik&marker=${o},${t}`;r.hidden=!1,r.innerHTML=`
    <iframe
      src="${l}"
      style="width:100%;height:180px;border:none;display:block;"
      loading="lazy"
      title="${a(c)} ${i?.t?.("map_iframe_title")??"Map"}"
      referrerpolicy="no-referrer">
    </iframe>
    <div class="map-caption">${a(c)}${d}</div>`}export{g as default};
