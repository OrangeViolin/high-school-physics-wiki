import{TYPE_LABELS as b}from"@wiki/local/config/types.js";function i(e){return String(e).replace(/[&<>"']/g,r=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[r])}var $={async init(e){e.renderSidebar=l}};function l(e,r){p(e),m(e);let n=document.getElementById("sidebar"),t=document.getElementById("sidebar-portrait"),o=document.getElementById("sidebar-map");n&&(n.hidden=(!r||r.hidden)&&(!t||t.hidden)&&(!o||o.hidden))}function p(e){let r=document.getElementById("sidebar-portrait");if(!r)return;let n=[];if(Array.isArray(e.images)&&e.images.length?n=e.images.map(t=>({src:t.file||t.src||"",caption:t.caption||"",credit:t.credit||""})):e.image&&(n=[{src:e.image,caption:e.image_caption||"",credit:e.image_credit||""}]),!n.length){r.hidden=!0,r.innerHTML="";return}r.hidden=!1,r.innerHTML=n.map((t,o)=>`
    <div class="portrait-item${o>0?" portrait-item--sep":""}">
      <a href="${i(t.src)}" target="_blank" rel="noopener" class="portrait-zoom" title="\u70B9\u51FB\u653E\u5927">
        <img src="${i(t.src)}"
             alt="${i(t.caption||e.label||"")}"
             loading="lazy"
             onerror="this.closest('.portrait-item').style.display='none'">
      </a>
      ${t.caption?`<figcaption>${i(t.caption)}${t.credit?`<br><span class="credit">${i(t.credit)}</span>`:""}</figcaption>`:""}
    </div>`).join("")}function m(e){let r=document.getElementById("sidebar-map");if(!r)return;let n=e.coords;if(!Array.isArray(n)||n.length<2){r.hidden=!0,r.innerHTML="";return}let[t,o]=n,s=e.coords_name||e.label||"",c=e.coords_source?`<span class="map-source">${i(e.coords_source)}</span>`:"",a=.4,d=`https://www.openstreetmap.org/export/embed.html?bbox=${`${t-a},${o-a},${t+a},${o+a}`}&layer=mapnik&marker=${o},${t}`;r.hidden=!1,r.innerHTML=`
    <iframe
      src="${d}"
      style="width:100%;height:180px;border:none;display:block;"
      loading="lazy"
      title="${i(s)}\u5730\u56FE"
      referrerpolicy="no-referrer">
    </iframe>
    <div class="map-caption">${i(s)}${c}</div>`}export{$ as default};
