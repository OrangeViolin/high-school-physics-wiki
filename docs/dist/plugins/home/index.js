import{TYPE_LABELS as y}from"@wiki/local/config/types.js";function l(t){return String(t).replace(/[&<>"']/g,i=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[i])}function f(){let t=document.getElementById("sidebar");t&&(t.hidden=!0);let i=document.getElementById("infobox");i&&(i.hidden=!0,i.innerHTML="");let r=document.getElementById("sidebar-portrait");r&&(r.hidden=!0,r.innerHTML="");let a=document.getElementById("sidebar-map");a&&(a.hidden=!0,a.innerHTML="");let o=document.getElementById("toc-sidebar");o&&(o.hidden=!0,o.innerHTML="",o._scrollSpy&&(window.removeEventListener("scroll",o._scrollSpy),o._scrollSpy=null))}import{BOOK_META as g}from"@wiki/local/config/hero.js";import{CORE_FEATURED as I,PREFACE_IDS as E,APPENDIX_IDS as v,HOME_SECTIONS as C,SKIP_TYPES as b,DISCLAIMER as S}from"@wiki/local/config/home.js";var R={premium:1e3,featured:500,standard:100,basic:10,stub:0};function j(t){t.renderHome=x,t.buildHeroHtml??=()=>"",t.startHeroAnimation??=()=>{},t.stopHeroAnimation??=()=>{},t.bindHomeSearch??=()=>{},log("home-plugin loaded")}async function x(t){t.fullRegistryReady&&await t.fullRegistryReady;let{bookCardsHtml:i,sections:r,entityCount:a,totalPages:o}=A(t.registry.pages),s=Object.values(t.registry.pages).filter(e=>e.type==="person").length,c=document.getElementById("article"),m=c.querySelector(".wiki-home > .home-body"),u=c.querySelector(".home-hero");if(m&&u){let e=c.querySelector(".hero-count");e&&(e.textContent=`\u5171\u6536\u5F55 ${o} \u9875 \xB7 ${a} \u4E2A\u8BCD\u6761 \xB7 ${s} \u4F4D\u4EBA\u7269`),m.innerHTML=$(i,r,o)}else{let e=t.buildHeroHtml?.(a,o,s)??"";c.innerHTML=`<div class="wiki-home">
      ${e}
      <div class="home-body">${$(i,r,o)}</div>
    </div>`,document.body.classList.add("is-home"),f(),document.getElementById("crumb").textContent="\u9996\u9875",document.title=t.siteName||document.title,t.startHeroAnimation?.()}document.getElementById("src-info").textContent="pages.json",document.getElementById("broken-info").textContent="",t.bindHomeSearch?.(t)}function A(t){let i=Object.keys(t),r=i.map(e=>({id:e,...t[e]})),a=e=>(R[e.quality]||0)+(e.quality_score||0)+(e.featured?500:0),o=r.filter(e=>!b.has(e.type||"")).filter(e=>e.featured||(e.quality||"stub")!=="stub").sort((e,d)=>a(d)-a(e)),s=new Set(I),c=o.filter(e=>s.has(e.id)),m=o.filter(e=>!s.has(e.id)),u=C.flatMap(e=>{let d=e.featuredOnly?c:m;if(e.types&&(d=d.filter(n=>e.types.includes(n.type||""))),e.requireImage&&(d=d.filter(n=>n.image||n.img)),!d.length)return[];let h=e.limit?d.slice(0,e.limit):d;return[{title:e.title,subtitle:e.subtitle,cardsHtml:h.map(L).join("")}]});return{bookCardsHtml:g.map(e=>B(e,t)).join(""),sections:u,entityCount:r.filter(e=>!b.has(e.type||"")).length,totalPages:i.length}}function $(t,i,r){let a=i.map(({title:o,subtitle:s,cardsHtml:c})=>{if(!c)return"";let m=s?`<span class="home-section-sub">${l(s)}</span>`:"";return`<div class="home-section-header">
        <h2 class="home-section-title">${l(o)}</h2>
        ${m}
      </div>
      <div class="featured-grid">${c}</div>`}).join("");return`<div class="home-books">${t}</div>
    ${a}
    <nav class="home-links">
      <a href="#${encodeURIComponent("Special:AllPages")}" class="home-link">\u5168\u90E8 ${r} \u9875 \u2192</a>
      <a href="#${encodeURIComponent("Special:Recent")}"   class="home-link">\u66F4\u591A\u4FEE\u8BA2\u8BB0\u5F55 \u2192</a>
      <a href="#${encodeURIComponent("Special:Random")}"   class="home-link">\u968F\u673A\u8BCD\u6761 \u2192</a>
    </nav>
    <p class="home-disclaimer">${S}</p>`}function B({label:t,subtitle:i,min:r,max:a},o){let s=n=>parseInt(n.replace(/\D/g,""))||0,c=Object.entries(o).filter(([n,p])=>p.type==="chapter"&&/^第\d+章/.test(n)&&s(n)>=r&&s(n)<=a).sort(([n],[p])=>s(n)-s(p)),m=c[0]?.[0]??null,u=m?`#${encodeURIComponent(m)}`:"#",e=E.filter(n=>o[n]).map(n=>`<a class="bc-chap bc-chap--pre" href="#${encodeURIComponent(n)}" title="${l(o[n].description||"")}">${n}</a>`).join(""),d=c.map(([n,p])=>{let H=p.description?p.description.replace(/^第\d+章：?/,""):"";return`<a class="bc-chap" href="#${encodeURIComponent(n)}" title="${l(H)}">\u7B2C${s(n)}\u7AE0</a>`}).join(""),h=v.filter(n=>o[n]).map(n=>`<a class="bc-chap bc-chap--app" href="#${encodeURIComponent(n)}" title="${l(o[n].description||"")}">${n}</a>`).join("");return`<div class="book-card">
    <a class="bc-icon" href="${u}" aria-label="${l(t)}">AI</a>
    <div class="bc-body">
      <div class="bc-head">
        <a class="bc-title" href="${u}">${l(t)}</a>
        <span class="bc-sub">${l(i)}</span>
      </div>
      <div class="bc-chapters">${e}${d}${h}</div>
    </div>
  </div>`}function L(t){let i=y[t.type]||t.type||"",r=t.quality?` card-q-${t.quality}`:"",a=t.type?` card-t-${t.type}`:"",o=i?`<div class="card-eyebrow">${l(i)}</div>`:"",s=t.image?`<div class="card-thumb"><img src="${l(t.image)}" alt="${l(t.label)}" loading="lazy"></div>`:"",c=t.description?`<div class="card-desc">${l(t.description)}</div>`:"";return`<a class="featured-card entity-card${r}${a}" href="#${encodeURIComponent(t.id)}">
    ${s}<div class="card-header"><h3>${l(t.label)}</h3>${o}</div>${c}
  </a>`}export{j as init,x as renderHome};
