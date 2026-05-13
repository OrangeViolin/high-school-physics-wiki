import{TYPE_LABELS as y}from"@wiki/local/config/types.js";function d(e){return String(e).replace(/[&<>"']/g,s=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[s])}function f(){let e=document.getElementById("sidebar");e&&(e.hidden=!0);let s=document.getElementById("infobox");s&&(s.hidden=!0,s.innerHTML="");let a=document.getElementById("sidebar-portrait");a&&(a.hidden=!0,a.innerHTML="");let r=document.getElementById("sidebar-map");r&&(r.hidden=!0,r.innerHTML="");let o=document.getElementById("toc-sidebar");o&&(o.hidden=!0,o.innerHTML="",o._scrollSpy&&(window.removeEventListener("scroll",o._scrollSpy),o._scrollSpy=null))}import{BOOK_META as H}from"@wiki/local/config/hero.js";import{CORE_FEATURED as I,PREFACE_IDS as E,APPENDIX_IDS as v,HOME_SECTIONS as C,SKIP_TYPES as $,DISCLAIMER as S}from"@wiki/local/config/home.js";var R={premium:1e3,featured:500,standard:100,basic:10,stub:0};function j(e){e.renderHome=x,e.buildHeroHtml??=()=>"",e.startHeroAnimation??=()=>{},e.stopHeroAnimation??=()=>{},e.bindHomeSearch??=()=>{},log("home-plugin loaded")}async function x(e){e.fullRegistryReady&&await e.fullRegistryReady;let{bookCardsHtml:s,sections:a,entityCount:r,totalPages:o}=L(e.registry.pages),c=Object.values(e.registry.pages).filter(i=>i.type==="person").length,l=document.getElementById("article"),m=l.querySelector(".wiki-home > .home-body"),u=l.querySelector(".home-hero"),t=i=>e.t?.(i)??i;if(m&&u){let i=l.querySelector(".hero-count");i&&(i.textContent=`${o} ${t("all_pages").toLowerCase()} \xB7 ${r} entries \xB7 ${c} ${t("person").toLowerCase()}s`),m.innerHTML=b(s,a,o,t)}else{let i=e.buildHeroHtml?.(r,o,c)??"";l.innerHTML=`<div class="wiki-home">
      ${i}
      <div class="home-body">${b(s,a,o,t)}</div>
    </div>`,document.body.classList.add("is-home"),f(),document.getElementById("crumb").textContent=t("home"),document.title=e.siteName||document.title,e.startHeroAnimation?.()}document.getElementById("src-info").textContent="pages.json",document.getElementById("broken-info").textContent="",e.bindHomeSearch?.(e)}function L(e){let s=Object.keys(e),a=s.map(t=>({id:t,...e[t]})),r=t=>(R[t.quality]||0)+(t.quality_score||0)+(t.featured?500:0),o=a.filter(t=>!$.has(t.type||"")).filter(t=>t.featured||(t.quality||"stub")!=="stub").sort((t,i)=>r(i)-r(t)),c=new Set(I),l=o.filter(t=>c.has(t.id)),m=o.filter(t=>!c.has(t.id)),u=C.flatMap(t=>{let i=t.featuredOnly?l:m;if(t.types&&(i=i.filter(n=>t.types.includes(n.type||""))),t.requireImage&&(i=i.filter(n=>n.image||n.img)),!i.length)return[];let h=t.limit?i.slice(0,t.limit):i;return[{title:t.title,subtitle:t.subtitle,cardsHtml:h.map(A).join("")}]});return{bookCardsHtml:H.map(t=>_(t,e)).join(""),sections:u,entityCount:a.filter(t=>!$.has(t.type||"")).length,totalPages:s.length}}function b(e,s,a,r=o=>o){let o=s.map(({title:c,subtitle:l,cardsHtml:m})=>{if(!m)return"";let u=l?`<span class="home-section-sub">${d(l)}</span>`:"";return`<div class="home-section-header">
        <h2 class="home-section-title">${d(c)}</h2>
        ${u}
      </div>
      <div class="featured-grid">${m}</div>`}).join("");return`<div class="home-books">${e}</div>
    ${o}
    <nav class="home-links">
      <a href="#${encodeURIComponent("Special:AllPages")}" class="home-link">${r("all_pages")} (${a}) \u2192</a>
      <a href="#${encodeURIComponent("Special:Recent")}"   class="home-link">${r("home_more_recent")}</a>
      <a href="#${encodeURIComponent("Special:Random")}"   class="home-link">${r("home_random")}</a>
    </nav>
    <p class="home-disclaimer">${S}</p>`}function _({label:e,subtitle:s,min:a,max:r},o){let c=n=>parseInt(n.replace(/\D/g,""))||0,l=Object.entries(o).filter(([n,p])=>p.type==="chapter"&&/^第\d+章/.test(n)&&c(n)>=a&&c(n)<=r).sort(([n],[p])=>c(n)-c(p)),m=l[0]?.[0]??null,u=m?`#${encodeURIComponent(m)}`:"#",t=E.filter(n=>o[n]).map(n=>`<a class="bc-chap bc-chap--pre" href="#${encodeURIComponent(n)}" title="${d(o[n].description||"")}">${n}</a>`).join(""),i=l.map(([n,p])=>{let g=p.description?p.description.replace(/^第\d+章：?/,""):"";return`<a class="bc-chap" href="#${encodeURIComponent(n)}" title="${d(g)}">\u7B2C${c(n)}\u7AE0</a>`}).join(""),h=v.filter(n=>o[n]).map(n=>`<a class="bc-chap bc-chap--app" href="#${encodeURIComponent(n)}" title="${d(o[n].description||"")}">${n}</a>`).join("");return`<div class="book-card">
    <a class="bc-icon" href="${u}" aria-label="${d(e)}">AI</a>
    <div class="bc-body">
      <div class="bc-head">
        <a class="bc-title" href="${u}">${d(e)}</a>
        <span class="bc-sub">${d(s)}</span>
      </div>
      <div class="bc-chapters">${t}${i}${h}</div>
    </div>
  </div>`}function A(e){let s=y[e.type]||e.type||"",a=e.quality?` card-q-${e.quality}`:"",r=e.type?` card-t-${e.type}`:"",o=s?`<div class="card-eyebrow">${d(s)}</div>`:"",c=e.image?`<div class="card-thumb"><img src="${d(e.image)}" alt="${d(e.label)}" loading="lazy"></div>`:"",l=e.description?`<div class="card-desc">${d(e.description)}</div>`:"";return`<a class="featured-card entity-card${a}${r}" href="#${encodeURIComponent(e.id)}">
    ${c}<div class="card-header"><h3>${d(e.label)}</h3>${o}</div>${l}
  </a>`}export{j as init,x as renderHome};
