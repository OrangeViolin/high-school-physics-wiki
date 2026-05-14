import{TYPE_LABELS as v}from"@wiki/local/config/types.js";function s(){let t=document.getElementById("sidebar");t&&(t.hidden=!0);let e=document.getElementById("infobox");e&&(e.hidden=!0,e.innerHTML="");let i=document.getElementById("sidebar-portrait");i&&(i.hidden=!0,i.innerHTML="");let n=document.getElementById("sidebar-map");n&&(n.hidden=!0,n.innerHTML="");let o=document.getElementById("toc-sidebar");o&&(o.hidden=!0,o.innerHTML="",o._scrollSpy&&(window.removeEventListener("scroll",o._scrollSpy),o._scrollSpy=null))}import{EYEBROW as l,TITLE as d,TAGLINE as c,DOC_TITLE as a,SEARCH_PLACEHOLDER as p}from"@wiki/local/config/hero.js";var H={async init(t,e){let i=null,n=e.buildHeroBackground??(()=>""),o=e.startHeroAnimation??(()=>{});t.startHeroAnimation=()=>o(r=>{i=r}),t.stopHeroAnimation=()=>{i&&(i(),i=null)},t.buildHeroHtml=(r,m,h)=>f(r,m,h,n,t),t.heroDocTitle=a,t.renderHeroShell=()=>{let r=document.getElementById("article");r.dataset.type="",r.innerHTML=`<div class="wiki-home">
        <div class="home-hero">
          ${n()}
          <div class="hero-overlay">
            <div class="hero-eyebrow">${l}</div>
            <h1 class="hero-title">${d}</h1>
            <div class="hero-tagline">${c} \xB7 <span class="hero-count"></span></div>
            ${u(t)}
          </div>
        </div>
        <div class="home-body"></div>
      </div>`,document.body.classList.add("is-home"),s(),document.getElementById("crumb").textContent=t.t?.("home")??"Home",document.title=a,t.startHeroAnimation()}}};function u(t){let e=t?.t?.("fts_toggle")??"Full-text search";return`<div class="hero-search">
    <input id="wiki-search" type="search"
      placeholder="${p}"
      autocomplete="off" autofocus>
    <div class="search-mode-toggle">
      <label class="mode-opt">
        <input type="checkbox" id="fts-toggle"> ${e}
      </label>
    </div>
    <ul id="search-results" hidden></ul>
  </div>`}function f(t,e,i,n,o){let r=o?.lang==="zh"?`\u5171\u6536\u5F55 ${e} \u9875 \xB7 ${t} \u4E2A\u8BCD\u6761 \xB7 ${i} \u4F4D\u4EBA\u7269`:o?.lang==="ja"?`${e} \u30DA\u30FC\u30B8 \xB7 ${t} \u9805\u76EE \xB7 ${i} \u4EBA\u7269`:`${e} pages \xB7 ${t} entries \xB7 ${i} people`;return`<div class="home-hero">
    ${n()}
    <div class="hero-overlay">
      <div class="hero-eyebrow">${l}</div>
      <h1 class="hero-title">${d}</h1>
      <div class="hero-tagline">${c} \xB7 <span class="hero-count">${r}</span></div>
      ${u(o)}
    </div>
  </div>`}export{H as default};
