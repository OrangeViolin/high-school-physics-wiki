import{TYPE_LABELS as I}from"@wiki/local/config/types.js";function r(t){return String(t).replace(/[&<>"']/g,s=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[s])}function H(){let t=document.getElementById("sidebar");t&&(t.hidden=!0);let s=document.getElementById("infobox");s&&(s.hidden=!0,s.innerHTML="");let l=document.getElementById("sidebar-portrait");l&&(l.hidden=!0,l.innerHTML="");let a=document.getElementById("sidebar-map");a&&(a.hidden=!0,a.innerHTML="");let e=document.getElementById("toc-sidebar");e&&(e.hidden=!0,e.innerHTML="",e._scrollSpy&&(window.removeEventListener("scroll",e._scrollSpy),e._scrollSpy=null))}import{BOOK_META as O,BOOK_DISPLAY as T}from"@wiki/local/config/hero.js";import{CORE_FEATURED as U,PREFACE_IDS as C,APPENDIX_IDS as E,HOME_SECTIONS as P,SKIP_TYPES as x}from"@wiki/local/config/home.js";var M={premium:1e3,featured:500,standard:100,basic:10,stub:0};function F(t){t.renderHome=K,t.buildHeroHtml??=()=>"",t.startHeroAnimation??=()=>{},t.stopHeroAnimation??=()=>{},t.bindHomeSearch??=()=>{},console.log("[home] loaded")}var Z={init:F};async function K(t){t.fullRegistryReady&&await t.fullRegistryReady;let{bookCardsHtml:s,sections:l,entityCount:a,totalPages:e}=N(t.registry.pages),d=Object.values(t.registry.pages).filter(i=>i.type==="person").length,c=document.getElementById("article"),m=c.querySelector(".wiki-home > .home-body"),h=c.querySelector(".home-hero"),n=i=>t.t?.(i)??i;if(m&&h){let i=c.querySelector(".hero-count");i&&(i.textContent=`${e} ${n("all_pages").toLowerCase()} \xB7 ${a} ${n("hero_entries")} \xB7 ${d} ${n("person").toLowerCase()}`),m.innerHTML=S(s,l,e,n)}else{let i=t.buildHeroHtml?.(a,e,d)??"";c.innerHTML=`<div class="wiki-home">
      ${i}
      <div class="home-body">${S(s,l,e,n)}</div>
    </div>`,document.body.classList.add("is-home"),H(),document.getElementById("crumb").textContent=n("home"),document.title=t.siteName||document.title,t.startHeroAnimation?.()}document.getElementById("broken-info").textContent="",t.bindHomeSearch?.(t),J(t)}function N(t){let s=Object.keys(t),l=s.map(n=>({id:n,...t[n]})),a=n=>(M[n.quality]||0)+(n.quality_score||0)+(n.featured?500:0),e=l.filter(n=>!x.has(n.type||"")).filter(n=>n.featured||(n.quality||"stub")!=="stub").sort((n,i)=>a(i)-a(n)),d=new Set(U),c=e.filter(n=>d.has(n.id)),m=e.filter(n=>!d.has(n.id)),h=P.flatMap(n=>{let i=n.featuredOnly?c:m,o=n.types||(n.type?[n.type]:null);if(o&&(i=i.filter(f=>o.includes(f.type||""))),n.requireImage&&(i=i.filter(f=>f.image||f.img)),!i.length)return[];let u=n.limit?i.slice(0,n.limit):i;return[{title:n.title??n.label,subtitle:n.subtitle,cardsHtml:u.map(Q).join("")}]});return{bookCardsHtml:T==="strip"?D(t):O.map(n=>Y(n,t)).join(""),sections:h,entityCount:l.filter(n=>!x.has(n.type||"")).length,totalPages:s.length}}function S(t,s,l,a=e=>e){let e=s.map(({title:d,subtitle:c,cardsHtml:m})=>{if(!m)return"";let h=c?`<span class="home-section-sub">${r(c)}</span>`:"";return`<div class="home-section-header">
        <h2 class="home-section-title">${r(d)}</h2>
        ${h}
      </div>
      <div class="featured-grid">${m}</div>`}).join("");return`<div class="home-books">${t}</div>
    ${e}
    <nav class="home-links">
      <a href="#${encodeURIComponent("Special:AllPages")}" class="home-link">${a("all_pages")} (${l}) \u2192</a>
      <a href="#${encodeURIComponent("Special:Recent")}"   class="home-link">${a("home_more_recent")}</a>
      <a href="#${encodeURIComponent("Special:Random")}"   class="home-link">${a("home_random")}</a>
    </nav>
    `}function D(t){let s=C.filter(e=>t[e]).map(e=>`<a class="bc-chap bc-chap--pre" href="#${encodeURIComponent(e)}" title="${r(t[e].label||e)}">${r(_(t[e].label||e))}</a>`).join(""),l=Object.entries(t).filter(([,e])=>e.type==="chapter"&&e.chapter!=null).sort(([,e],[,d])=>+e.chapter-+d.chapter).map(([e,d])=>{let c=+d.chapter,m=(d.description||"").replace(/^第\d+章[：:]?\s*/,"");return`<a class="bc-chap" href="#${encodeURIComponent(e)}" title="${r(m)}">\u7B2C${c}\u7AE0</a>`}).join(""),a=E.filter(e=>t[e]).map(e=>`<a class="bc-chap bc-chap--app" href="#${encodeURIComponent(e)}" title="${r(t[e].label||e)}">${r(_(t[e].label||e))}</a>`).join("");return`<div class="book-card"><div class="bc-body"><div class="bc-chapters">${s}${l}${a}</div></div></div>`}function _(t,s=10){return t.length>s?t.slice(0,s)+"\u2026":t}function Y({label:t,subtitle:s,min:l,max:a},e){let d=Object.entries(e).filter(([,o])=>o.type==="chapter"&&o.chapter!=null&&+o.chapter>=l&&+o.chapter<=a).sort(([,o],[,u])=>+o.chapter-+u.chapter),c=d[0]?.[0]??null,m=c?`#${encodeURIComponent(c)}`:"#",h=C.filter(o=>e[o]).map(o=>`<a class="bc-chap bc-chap--pre" href="#${encodeURIComponent(o)}" title="${r(e[o].label||o)}">${r(_(e[o].label||o))}</a>`).join(""),n=d.map(([o,u])=>{let v=`\u7B2C${+u.chapter}\u7AE0`,k=(u.description||"").replace(/^第\d+章[：:]?\s*/,"");return`<a class="bc-chap" href="#${encodeURIComponent(o)}" title="${r(k)}">${v}</a>`}).join(""),i=E.filter(o=>e[o]).map(o=>`<a class="bc-chap bc-chap--app" href="#${encodeURIComponent(o)}" title="${r(e[o].label||o)}">${r(_(e[o].label||o))}</a>`).join("");return`<div class="book-card">
    <a class="bc-icon" href="${m}" aria-label="${r(t)}">AI</a>
    <div class="bc-body">
      <div class="bc-head">
        <a class="bc-title" href="${m}">${r(t)}</a>
        <span class="bc-sub">${r(s)}</span>
      </div>
      <div class="bc-chapters">${h}${n}${i}</div>
    </div>
  </div>`}async function J(t){try{let[s,l]=await Promise.all([fetch("data/knowledge_latest.json"),fetch("data/knowledge_timeline.jsonl")]);if(!s.ok)return;let a=await s.json(),e=[];l.ok&&(e=(await l.text()).trim().split(`
`).filter(Boolean).map(b=>JSON.parse(b)));let c=e.slice(-30).map(p=>p.K),m=Math.max(...c),h=Math.min(...c),n=m-h||1,i=120,o=28,u=2,f=c.map((p,b)=>{let q=u+b/(c.length-1||1)*(i-2*u),A=o-u-(p-h)/n*(o-2*u);return`${q.toFixed(1)},${A.toFixed(1)}`}).join(" "),v=`<svg width="${i}" height="${o}" viewBox="0 0 ${i} ${o}" xmlns="http://www.w3.org/2000/svg"><polyline fill="none" stroke="var(--accent)" stroke-width="1.5" points="${f}"/></svg>`,k=t.registry.pages,w=Object.entries(k).filter(([,p])=>p.type!=="chapter"&&(p.quality_score||0)>0).sort(([,p],[,b])=>(b.quality_score||0)-(p.quality_score||0)).slice(0,5).map(([p,b])=>`<a href="#${encodeURIComponent(p)}">${r(b.label||p)}</a>`).join(" "),R=a.total_bytes?(a.total_bytes/1024).toFixed(1):"?",B=a.link_hit_rate!=null?(a.link_hit_rate*100).toFixed(1):"?",L=a.quality_counts?.premium??"?",$=p=>t.t?.(p)??p,j=$("sp_statistics")==="sp_statistics"?"\u77E5\u8BC6\u91CF":$("sp_statistics"),y=document.createElement("div");y.id="k-panel",y.className="k-panel",y.innerHTML=`
      <h3>
        <a href="#Special:Statistics" class="k-title-link">${r(j)}</a>
        <span class="k-value">${(a.K??"?").toLocaleString()}</span>
        ${v}
      </h3>
      <div class="k-row">
        <span>${a.page_count??"?"} ${$("kpanel_pages")}</span>
        <span>${L} ${$("kpanel_premium")}</span>
        <span>${$("kpanel_link_hit")} ${B}%</span>
        <span>${R} KB</span>
      </div>
      <div class="k-row k-top">${$("kpanel_top")}: ${w}</div>
      <div class="k-row muted">${$("kpanel_snapshot")}: ${a.generated??""}</div>
    `;let g=document.querySelector(".home-body");g&&g.appendChild(y)}catch{}}function Q(t){let s=I[t.type]||t.type||"",l=t.quality?` card-q-${t.quality}`:"",a=t.type?` card-t-${t.type}`:"",e=s?`<div class="card-eyebrow">${r(s)}</div>`:"",d=t.image?`<div class="card-thumb"><img src="${r(t.image)}" alt="${r(t.label)}" loading="lazy"></div>`:"",c=t.description?`<div class="card-desc">${r(t.description)}</div>`:"";return`<a class="featured-card entity-card${l}${a}" href="#${encodeURIComponent(t.id)}">
    ${d}<div class="card-header"><h3>${r(t.label)}</h3>${e}</div>${c}
  </a>`}export{Z as default,K as renderHome};
