import{TYPE_LABELS as y}from"@wiki/local/config/types.js";function l(t){return String(t).replace(/[&<>"']/g,s=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[s])}function f(){let t=document.getElementById("sidebar");t&&(t.hidden=!0);let s=document.getElementById("infobox");s&&(s.hidden=!0,s.innerHTML="");let r=document.getElementById("sidebar-portrait");r&&(r.hidden=!0,r.innerHTML="");let a=document.getElementById("sidebar-map");a&&(a.hidden=!0,a.innerHTML="");let n=document.getElementById("toc-sidebar");n&&(n.hidden=!0,n.innerHTML="",n._scrollSpy&&(window.removeEventListener("scroll",n._scrollSpy),n._scrollSpy=null))}import{BOOK_META as E}from"@wiki/local/config/hero.js";import{CORE_FEATURED as v,PREFACE_IDS as I,APPENDIX_IDS as C,HOME_SECTIONS as S,SKIP_TYPES as b}from"@wiki/local/config/home.js";var _={premium:1e3,featured:500,standard:100,basic:10,stub:0};function U(t){t.renderHome=R,t.buildHeroHtml??=()=>"",t.startHeroAnimation??=()=>{},t.stopHeroAnimation??=()=>{},t.bindHomeSearch??=()=>{},log("home-plugin loaded")}async function R(t){t.fullRegistryReady&&await t.fullRegistryReady;let{bookCardsHtml:s,sections:r,entityCount:a,totalPages:n}=x(t.registry.pages),d=Object.values(t.registry.pages).filter(i=>i.type==="person").length,c=document.getElementById("article"),m=c.querySelector(".wiki-home > .home-body"),p=c.querySelector(".home-hero"),e=i=>t.t?.(i)??i;if(m&&p){let i=c.querySelector(".hero-count");i&&(i.textContent=`${n} ${e("all_pages").toLowerCase()} \xB7 ${a} entries \xB7 ${d} ${e("person").toLowerCase()}s`),m.innerHTML=$(s,r,n,e)}else{let i=t.buildHeroHtml?.(a,n,d)??"";c.innerHTML=`<div class="wiki-home">
      ${i}
      <div class="home-body">${$(s,r,n,e)}</div>
    </div>`,document.body.classList.add("is-home"),f(),document.getElementById("crumb").textContent=e("home"),document.title=t.siteName||document.title,t.startHeroAnimation?.()}document.getElementById("broken-info").textContent="",t.bindHomeSearch?.(t)}function x(t){let s=Object.keys(t),r=s.map(e=>({id:e,...t[e]})),a=e=>(_[e.quality]||0)+(e.quality_score||0)+(e.featured?500:0),n=r.filter(e=>!b.has(e.type||"")).filter(e=>e.featured||(e.quality||"stub")!=="stub").sort((e,i)=>a(i)-a(e)),d=new Set(v),c=n.filter(e=>d.has(e.id)),m=n.filter(e=>!d.has(e.id)),p=S.flatMap(e=>{let i=e.featuredOnly?c:m;if(e.types&&(i=i.filter(u=>e.types.includes(u.type||""))),e.requireImage&&(i=i.filter(u=>u.image||u.img)),!i.length)return[];let o=e.limit?i.slice(0,e.limit):i;return[{title:e.title,subtitle:e.subtitle,cardsHtml:o.map(q).join("")}]});return{bookCardsHtml:E.map(e=>L(e,t)).join(""),sections:p,entityCount:r.filter(e=>!b.has(e.type||"")).length,totalPages:s.length}}function $(t,s,r,a=n=>n){let n=s.map(({title:d,subtitle:c,cardsHtml:m})=>{if(!m)return"";let p=c?`<span class="home-section-sub">${l(c)}</span>`:"";return`<div class="home-section-header">
        <h2 class="home-section-title">${l(d)}</h2>
        ${p}
      </div>
      <div class="featured-grid">${m}</div>`}).join("");return`<div class="home-books">${t}</div>
    ${n}
    <nav class="home-links">
      <a href="#${encodeURIComponent("Special:AllPages")}" class="home-link">${a("all_pages")} (${r}) \u2192</a>
      <a href="#${encodeURIComponent("Special:Recent")}"   class="home-link">${a("home_more_recent")}</a>
      <a href="#${encodeURIComponent("Special:Random")}"   class="home-link">${a("home_random")}</a>
    </nav>
    `}function L({label:t,subtitle:s,min:r,max:a},n){let d=Object.entries(n).filter(([,o])=>o.type==="chapter"&&o.chapter!=null&&+o.chapter>=r&&+o.chapter<=a).sort(([,o],[,u])=>+o.chapter-+u.chapter),c=d[0]?.[0]??null,m=c?`#${encodeURIComponent(c)}`:"#",p=I.filter(o=>n[o]).map(o=>`<a class="bc-chap bc-chap--pre" href="#${encodeURIComponent(o)}" title="${l(n[o].description||"")}">${o}</a>`).join(""),e=d.map(([o,u])=>{let h=+u.chapter,H=/^第\d+章/.test(o)?`\u7B2C${h}\u7AE0`:`Ch.${h}`,g=(u.description||"").replace(/^第\d+章[：:]?\s*/,"");return`<a class="bc-chap" href="#${encodeURIComponent(o)}" title="${l(g)}">${H}</a>`}).join(""),i=C.filter(o=>n[o]).map(o=>`<a class="bc-chap bc-chap--app" href="#${encodeURIComponent(o)}" title="${l(n[o].description||"")}">${o}</a>`).join("");return`<div class="book-card">
    <a class="bc-icon" href="${m}" aria-label="${l(t)}">AI</a>
    <div class="bc-body">
      <div class="bc-head">
        <a class="bc-title" href="${m}">${l(t)}</a>
        <span class="bc-sub">${l(s)}</span>
      </div>
      <div class="bc-chapters">${p}${e}${i}</div>
    </div>
  </div>`}function q(t){let s=y[t.type]||t.type||"",r=t.quality?` card-q-${t.quality}`:"",a=t.type?` card-t-${t.type}`:"",n=s?`<div class="card-eyebrow">${l(s)}</div>`:"",d=t.image?`<div class="card-thumb"><img src="${l(t.image)}" alt="${l(t.label)}" loading="lazy"></div>`:"",c=t.description?`<div class="card-desc">${l(t.description)}</div>`:"";return`<a class="featured-card entity-card${r}${a}" href="#${encodeURIComponent(t.id)}">
    ${d}<div class="card-header"><h3>${l(t.label)}</h3>${n}</div>${c}
  </a>`}export{U as init,R as renderHome};
