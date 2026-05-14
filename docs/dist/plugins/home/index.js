import{TYPE_LABELS as y}from"@wiki/local/config/types.js";function d(t){return String(t).replace(/[&<>"']/g,s=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[s])}function f(){let t=document.getElementById("sidebar");t&&(t.hidden=!0);let s=document.getElementById("infobox");s&&(s.hidden=!0,s.innerHTML="");let r=document.getElementById("sidebar-portrait");r&&(r.hidden=!0,r.innerHTML="");let a=document.getElementById("sidebar-map");a&&(a.hidden=!0,a.innerHTML="");let o=document.getElementById("toc-sidebar");o&&(o.hidden=!0,o.innerHTML="",o._scrollSpy&&(window.removeEventListener("scroll",o._scrollSpy),o._scrollSpy=null))}import{BOOK_META as g}from"@wiki/local/config/hero.js";import{CORE_FEATURED as E,PREFACE_IDS as I,APPENDIX_IDS as v,HOME_SECTIONS as C,SKIP_TYPES as b}from"@wiki/local/config/home.js";var S={premium:1e3,featured:500,standard:100,basic:10,stub:0};function k(t){t.renderHome=_,t.buildHeroHtml??=()=>"",t.startHeroAnimation??=()=>{},t.stopHeroAnimation??=()=>{},t.bindHomeSearch??=()=>{},log("home-plugin loaded")}async function _(t){t.fullRegistryReady&&await t.fullRegistryReady;let{bookCardsHtml:s,sections:r,entityCount:a,totalPages:o}=R(t.registry.pages),c=Object.values(t.registry.pages).filter(i=>i.type==="person").length,l=document.getElementById("article"),m=l.querySelector(".wiki-home > .home-body"),u=l.querySelector(".home-hero"),e=i=>t.t?.(i)??i;if(m&&u){let i=l.querySelector(".hero-count");i&&(i.textContent=`${o} ${e("all_pages").toLowerCase()} \xB7 ${a} entries \xB7 ${c} ${e("person").toLowerCase()}s`),m.innerHTML=$(s,r,o,e)}else{let i=t.buildHeroHtml?.(a,o,c)??"";l.innerHTML=`<div class="wiki-home">
      ${i}
      <div class="home-body">${$(s,r,o,e)}</div>
    </div>`,document.body.classList.add("is-home"),f(),document.getElementById("crumb").textContent=e("home"),document.title=t.siteName||document.title,t.startHeroAnimation?.()}document.getElementById("broken-info").textContent="",t.bindHomeSearch?.(t)}function R(t){let s=Object.keys(t),r=s.map(e=>({id:e,...t[e]})),a=e=>(S[e.quality]||0)+(e.quality_score||0)+(e.featured?500:0),o=r.filter(e=>!b.has(e.type||"")).filter(e=>e.featured||(e.quality||"stub")!=="stub").sort((e,i)=>a(i)-a(e)),c=new Set(E),l=o.filter(e=>c.has(e.id)),m=o.filter(e=>!c.has(e.id)),u=C.flatMap(e=>{let i=e.featuredOnly?l:m;if(e.types&&(i=i.filter(n=>e.types.includes(n.type||""))),e.requireImage&&(i=i.filter(n=>n.image||n.img)),!i.length)return[];let h=e.limit?i.slice(0,e.limit):i;return[{title:e.title,subtitle:e.subtitle,cardsHtml:h.map(L).join("")}]});return{bookCardsHtml:g.map(e=>x(e,t)).join(""),sections:u,entityCount:r.filter(e=>!b.has(e.type||"")).length,totalPages:s.length}}function $(t,s,r,a=o=>o){let o=s.map(({title:c,subtitle:l,cardsHtml:m})=>{if(!m)return"";let u=l?`<span class="home-section-sub">${d(l)}</span>`:"";return`<div class="home-section-header">
        <h2 class="home-section-title">${d(c)}</h2>
        ${u}
      </div>
      <div class="featured-grid">${m}</div>`}).join("");return`<div class="home-books">${t}</div>
    ${o}
    <nav class="home-links">
      <a href="#${encodeURIComponent("Special:AllPages")}" class="home-link">${a("all_pages")} (${r}) \u2192</a>
      <a href="#${encodeURIComponent("Special:Recent")}"   class="home-link">${a("home_more_recent")}</a>
      <a href="#${encodeURIComponent("Special:Random")}"   class="home-link">${a("home_random")}</a>
    </nav>
    `}function x({label:t,subtitle:s,min:r,max:a},o){let c=n=>parseInt(n.replace(/\D/g,""))||0,l=Object.entries(o).filter(([n,p])=>p.type==="chapter"&&/^第\d+章/.test(n)&&c(n)>=r&&c(n)<=a).sort(([n],[p])=>c(n)-c(p)),m=l[0]?.[0]??null,u=m?`#${encodeURIComponent(m)}`:"#",e=I.filter(n=>o[n]).map(n=>`<a class="bc-chap bc-chap--pre" href="#${encodeURIComponent(n)}" title="${d(o[n].description||"")}">${n}</a>`).join(""),i=l.map(([n,p])=>{let H=p.description?p.description.replace(/^第\d+章：?/,""):"";return`<a class="bc-chap" href="#${encodeURIComponent(n)}" title="${d(H)}">\u7B2C${c(n)}\u7AE0</a>`}).join(""),h=v.filter(n=>o[n]).map(n=>`<a class="bc-chap bc-chap--app" href="#${encodeURIComponent(n)}" title="${d(o[n].description||"")}">${n}</a>`).join("");return`<div class="book-card">
    <a class="bc-icon" href="${u}" aria-label="${d(t)}">AI</a>
    <div class="bc-body">
      <div class="bc-head">
        <a class="bc-title" href="${u}">${d(t)}</a>
        <span class="bc-sub">${d(s)}</span>
      </div>
      <div class="bc-chapters">${e}${i}${h}</div>
    </div>
  </div>`}function L(t){let s=y[t.type]||t.type||"",r=t.quality?` card-q-${t.quality}`:"",a=t.type?` card-t-${t.type}`:"",o=s?`<div class="card-eyebrow">${d(s)}</div>`:"",c=t.image?`<div class="card-thumb"><img src="${d(t.image)}" alt="${d(t.label)}" loading="lazy"></div>`:"",l=t.description?`<div class="card-desc">${d(t.description)}</div>`:"";return`<a class="featured-card entity-card${r}${a}" href="#${encodeURIComponent(t.id)}">
    ${c}<div class="card-header"><h3>${d(t.label)}</h3>${o}</div>${l}
  </a>`}export{k as init,_ as renderHome};
