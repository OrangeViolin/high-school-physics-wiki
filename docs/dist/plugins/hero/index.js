import{TYPE_LABELS as E}from"@wiki/local/config/types.js";function s(){let t=document.getElementById("sidebar");t&&(t.hidden=!0);let o=document.getElementById("infobox");o&&(o.hidden=!0,o.innerHTML="");let e=document.getElementById("sidebar-portrait");e&&(e.hidden=!0,e.innerHTML="");let i=document.getElementById("sidebar-map");i&&(i.hidden=!0,i.innerHTML="");let n=document.getElementById("toc-sidebar");n&&(n.hidden=!0,n.innerHTML="",n._scrollSpy&&(window.removeEventListener("scroll",n._scrollSpy),n._scrollSpy=null))}import{EYEBROW as l,TITLE as d,TAGLINE as c,DOC_TITLE as a,SEARCH_PLACEHOLDER as p}from"@wiki/local/config/hero.js";var g={async init(t,o){let e=null,i=o.buildHeroBackground??(()=>""),n=o.startHeroAnimation??(()=>{});t.startHeroAnimation=()=>n(r=>{e=r}),t.stopHeroAnimation=()=>{e&&(e(),e=null)},t.buildHeroHtml=(r,h,m)=>f(r,h,m,i),t.heroDocTitle=a,t.renderHeroShell=()=>{let r=document.getElementById("article");r.dataset.type="",r.innerHTML=`<div class="wiki-home">
        <div class="home-hero">
          ${i()}
          <div class="hero-overlay">
            <div class="hero-eyebrow">${l}</div>
            <h1 class="hero-title">${d}</h1>
            <div class="hero-tagline">${c} \xB7 <span class="hero-count"></span></div>
            ${u()}
          </div>
        </div>
        <div class="home-body"></div>
      </div>`,document.body.classList.add("is-home"),s(),document.getElementById("crumb").textContent="\u9996\u9875",document.title=a,t.startHeroAnimation()}}};function u(){return`<div class="hero-search">
    <input id="wiki-search" type="search"
      placeholder="${p}"
      autocomplete="off" autofocus>
    <div class="search-mode-toggle">
      <label class="mode-opt">
        <input type="checkbox" id="fts-toggle"> \u5168\u6587\u68C0\u7D22
      </label>
    </div>
    <ul id="search-results" hidden></ul>
  </div>`}function f(t,o,e,i){return`<div class="home-hero">
    ${i()}
    <div class="hero-overlay">
      <div class="hero-eyebrow">${l}</div>
      <h1 class="hero-title">${d}</h1>
      <div class="hero-tagline">${c} \xB7 <span class="hero-count">\u5171\u6536\u5F55 ${o} \u9875 \xB7 ${t} \u4E2A\u8BCD\u6761 \xB7 ${e} \u4F4D\u4EBA\u7269</span></div>
      ${u()}
    </div>
  </div>`}export{g as default};
