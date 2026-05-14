import{TYPE_LABELS as E}from"@wiki/local/config/types.js";function s(){let t=document.getElementById("sidebar");t&&(t.hidden=!0);let e=document.getElementById("infobox");e&&(e.hidden=!0,e.innerHTML="");let o=document.getElementById("sidebar-portrait");o&&(o.hidden=!0,o.innerHTML="");let i=document.getElementById("sidebar-map");i&&(i.hidden=!0,i.innerHTML="");let n=document.getElementById("toc-sidebar");n&&(n.hidden=!0,n.innerHTML="",n._scrollSpy&&(window.removeEventListener("scroll",n._scrollSpy),n._scrollSpy=null))}import{EYEBROW as a,TITLE as d,TAGLINE as c,DOC_TITLE as l,SEARCH_PLACEHOLDER as p}from"@wiki/local/config/hero.js";var g={async init(t,e){let o=null,i=e.buildHeroBackground??(()=>""),n=e.startHeroAnimation??(()=>{});t.startHeroAnimation=()=>n(r=>{o=r}),t.stopHeroAnimation=()=>{o&&(o(),o=null)},t.buildHeroHtml=(r,h,m)=>f(r,h,m,i,t),t.heroDocTitle=l,t.renderHeroShell=()=>{let r=document.getElementById("article");r.dataset.type="",r.innerHTML=`<div class="wiki-home">
        <div class="home-hero">
          ${i()}
          <div class="hero-overlay">
            <div class="hero-eyebrow">${a}</div>
            <h1 class="hero-title">${d}</h1>
            <div class="hero-tagline">${c} \xB7 <span class="hero-count"></span></div>
            ${u(t)}
          </div>
        </div>
        <div class="home-body"></div>
      </div>`,document.body.classList.add("is-home"),s(),document.getElementById("crumb").textContent=t.t?.("home")??"\u9996\u9875",document.title=l,t.startHeroAnimation()}}};function u(t){let e=t?.t?.("fts_toggle")??"\u5168\u6587\u68C0\u7D22";return`<div class="hero-search">
    <input id="wiki-search" type="search"
      placeholder="${p}"
      autocomplete="off" autofocus>
    <div class="search-mode-toggle">
      <label class="mode-opt">
        <input type="checkbox" id="fts-toggle"> ${e}
      </label>
    </div>
    <ul id="search-results" hidden></ul>
  </div>`}function f(t,e,o,i,n){let r=n?.lang==="en"?`${e} pages \xB7 ${t} entries \xB7 ${o} people`:`\u5171\u6536\u5F55 ${e} \u9875 \xB7 ${t} \u4E2A\u8BCD\u6761 \xB7 ${o} \u4F4D\u4EBA\u7269`;return`<div class="home-hero">
    ${i()}
    <div class="hero-overlay">
      <div class="hero-eyebrow">${a}</div>
      <h1 class="hero-title">${d}</h1>
      <div class="hero-tagline">${c} \xB7 <span class="hero-count">${r}</span></div>
      ${u(n)}
    </div>
  </div>`}export{g as default};
