import{TYPE_LABELS as H}from"@wiki/local/config/types.js";function l(t){return String(t).replace(/[&<>"']/g,a=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[a])}function k(){let t=document.getElementById("sidebar");t&&(t.hidden=!0);let a=document.getElementById("infobox");a&&(a.hidden=!0,a.innerHTML="");let c=document.getElementById("sidebar-portrait");c&&(c.hidden=!0,c.innerHTML="");let s=document.getElementById("sidebar-map");s&&(s.hidden=!0,s.innerHTML="");let n=document.getElementById("toc-sidebar");n&&(n.hidden=!0,n.innerHTML="",n._scrollSpy&&(window.removeEventListener("scroll",n._scrollSpy),n._scrollSpy=null))}import{BOOK_META as L}from"@wiki/local/config/hero.js";import{CORE_FEATURED as j,PREFACE_IDS as T,APPENDIX_IDS as A,HOME_SECTIONS as O,SKIP_TYPES as x}from"@wiki/local/config/home.js";var P={premium:1e3,featured:500,standard:100,basic:10,stub:0};function G(t){t.renderHome=U,t.buildHeroHtml??=()=>"",t.startHeroAnimation??=()=>{},t.stopHeroAnimation??=()=>{},t.bindHomeSearch??=()=>{},log("home-plugin loaded")}async function U(t){t.fullRegistryReady&&await t.fullRegistryReady;let{bookCardsHtml:a,sections:c,entityCount:s,totalPages:n}=M(t.registry.pages),p=Object.values(t.registry.pages).filter(i=>i.type==="person").length,r=document.getElementById("article"),m=r.querySelector(".wiki-home > .home-body"),h=r.querySelector(".home-hero"),e=i=>t.t?.(i)??i;if(m&&h){let i=r.querySelector(".hero-count");i&&(i.textContent=`${n} ${e("all_pages").toLowerCase()} \xB7 ${s} ${e("hero_entries")} \xB7 ${p} ${e("person").toLowerCase()}`),m.innerHTML=E(a,c,n,e)}else{let i=t.buildHeroHtml?.(s,n,p)??"";r.innerHTML=`<div class="wiki-home">
      ${i}
      <div class="home-body">${E(a,c,n,e)}</div>
    </div>`,document.body.classList.add("is-home"),k(),document.getElementById("crumb").textContent=e("home"),document.title=t.siteName||document.title,t.startHeroAnimation?.()}document.getElementById("broken-info").textContent="",t.bindHomeSearch?.(t),K(t)}function M(t){let a=Object.keys(t),c=a.map(e=>({id:e,...t[e]})),s=e=>(P[e.quality]||0)+(e.quality_score||0)+(e.featured?500:0),n=c.filter(e=>!x.has(e.type||"")).filter(e=>e.featured||(e.quality||"stub")!=="stub").sort((e,i)=>s(i)-s(e)),p=new Set(j),r=n.filter(e=>p.has(e.id)),m=n.filter(e=>!p.has(e.id)),h=O.flatMap(e=>{let i=e.featuredOnly?r:m,o=e.types||(e.type?[e.type]:null);if(o&&(i=i.filter(f=>o.includes(f.type||""))),e.requireImage&&(i=i.filter(f=>f.image||f.img)),!i.length)return[];let u=e.limit?i.slice(0,e.limit):i;return[{title:e.title??e.label,subtitle:e.subtitle,cardsHtml:u.map(N).join("")}]});return{bookCardsHtml:L.map(e=>F(e,t)).join(""),sections:h,entityCount:c.filter(e=>!x.has(e.type||"")).length,totalPages:a.length}}function E(t,a,c,s=n=>n){let n=a.map(({title:p,subtitle:r,cardsHtml:m})=>{if(!m)return"";let h=r?`<span class="home-section-sub">${l(r)}</span>`:"";return`<div class="home-section-header">
        <h2 class="home-section-title">${l(p)}</h2>
        ${h}
      </div>
      <div class="featured-grid">${m}</div>`}).join("");return`<div class="home-books">${t}</div>
    ${n}
    <nav class="home-links">
      <a href="#${encodeURIComponent("Special:AllPages")}" class="home-link">${s("all_pages")} (${c}) \u2192</a>
      <a href="#${encodeURIComponent("Special:Recent")}"   class="home-link">${s("home_more_recent")}</a>
      <a href="#${encodeURIComponent("Special:Random")}"   class="home-link">${s("home_random")}</a>
    </nav>
    `}function F({label:t,subtitle:a,min:c,max:s},n){let p=Object.entries(n).filter(([,o])=>o.type==="chapter"&&o.chapter!=null&&+o.chapter>=c&&+o.chapter<=s).sort(([,o],[,u])=>+o.chapter-+u.chapter),r=p[0]?.[0]??null,m=r?`#${encodeURIComponent(r)}`:"#",h=T.filter(o=>n[o]).map(o=>`<a class="bc-chap bc-chap--pre" href="#${encodeURIComponent(o)}" title="${l(n[o].description||"")}">${o}</a>`).join(""),e=p.map(([o,u])=>{let f=+u.chapter,g=/^第\d+章/.test(o)?`\u7B2C${f}\u7AE0`:`Ch.${f}`,_=(u.description||"").replace(/^第\d+章[：:]?\s*/,"");return`<a class="bc-chap" href="#${encodeURIComponent(o)}" title="${l(_)}">${g}</a>`}).join(""),i=A.filter(o=>n[o]).map(o=>`<a class="bc-chap bc-chap--app" href="#${encodeURIComponent(o)}" title="${l(n[o].description||"")}">${o}</a>`).join("");return`<div class="book-card">
    <a class="bc-icon" href="${m}" aria-label="${l(t)}">AI</a>
    <div class="bc-body">
      <div class="bc-head">
        <a class="bc-title" href="${m}">${l(t)}</a>
        <span class="bc-sub">${l(a)}</span>
      </div>
      <div class="bc-chapters">${h}${e}${i}</div>
    </div>
  </div>`}async function K(t){try{let[a,c]=await Promise.all([fetch("data/knowledge_latest.json"),fetch("data/knowledge_timeline.jsonl")]);if(!a.ok)return;let s=await a.json(),n=[];c.ok&&(n=(await c.text()).trim().split(`
`).filter(Boolean).map(y=>JSON.parse(y)));let r=n.slice(-30).map(d=>d.K),m=Math.max(...r),h=Math.min(...r),e=m-h||1,i=120,o=28,u=2,f=r.map((d,y)=>{let q=u+y/(r.length-1||1)*(i-2*u),B=o-u-(d-h)/e*(o-2*u);return`${q.toFixed(1)},${B.toFixed(1)}`}).join(" "),g=`<svg width="${i}" height="${o}" viewBox="0 0 ${i} ${o}" xmlns="http://www.w3.org/2000/svg"><polyline fill="none" stroke="var(--accent)" stroke-width="1.5" points="${f}"/></svg>`,_=t.registry.pages,w=Object.entries(_).filter(([,d])=>d.type!=="chapter"&&(d.quality_score||0)>0).sort(([,d],[,y])=>(y.quality_score||0)-(d.quality_score||0)).slice(0,5).map(([d,y])=>`<a href="#${encodeURIComponent(d)}">${l(y.label||d)}</a>`).join(" "),I=s.total_bytes?(s.total_bytes/1024).toFixed(1):"?",S=s.link_hit_rate!=null?(s.link_hit_rate*100).toFixed(1):"?",C=s.quality_counts?.premium??"?",$=d=>t.t?.(d)??d,R=$("sp_statistics")==="sp_statistics"?"\u77E5\u8BC6\u91CF":$("sp_statistics"),b=document.createElement("div");b.id="k-panel",b.className="k-panel",b.innerHTML=`
      <h3>
        <a href="#Special:Statistics" class="k-title-link">${l(R)}</a>
        <span class="k-value">${(s.K??"?").toLocaleString()}</span>
        ${g}
      </h3>
      <div class="k-row">
        <span>${s.page_count??"?"} ${$("kpanel_pages")}</span>
        <span>${C} ${$("kpanel_premium")}</span>
        <span>${$("kpanel_link_hit")} ${S}%</span>
        <span>${I} KB</span>
      </div>
      <div class="k-row k-top">${$("kpanel_top")}: ${w}</div>
      <div class="k-row muted">${$("kpanel_snapshot")}: ${s.generated??""}</div>
    `;let v=document.querySelector(".home-body");v&&v.appendChild(b)}catch{}}function N(t){let a=H[t.type]||t.type||"",c=t.quality?` card-q-${t.quality}`:"",s=t.type?` card-t-${t.type}`:"",n=a?`<div class="card-eyebrow">${l(a)}</div>`:"",p=t.image?`<div class="card-thumb"><img src="${l(t.image)}" alt="${l(t.label)}" loading="lazy"></div>`:"",r=t.description?`<div class="card-desc">${l(t.description)}</div>`:"";return`<a class="featured-card entity-card${c}${s}" href="#${encodeURIComponent(t.id)}">
    ${p}<div class="card-header"><h3>${l(t.label)}</h3>${n}</div>${r}
  </a>`}export{G as init,U as renderHome};
