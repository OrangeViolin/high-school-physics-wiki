import{TYPE_LABELS as F}from"@wiki/local/config/types.js";function r(g){return String(g).replace(/[&<>"']/g,p=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[p])}var U={premium:"\u65D7\u8230",featured:"\u7CBE\u54C1",standard:"\u6807\u51C6"};function R(){let g=document.getElementById("sidebar");g&&(g.hidden=!0);let p=document.getElementById("infobox");p&&(p.hidden=!0,p.innerHTML="");let d=document.getElementById("sidebar-portrait");d&&(d.hidden=!0,d.innerHTML="");let E=document.getElementById("sidebar-map");E&&(E.hidden=!0,E.innerHTML="");let h=document.getElementById("toc-sidebar");h&&(h.hidden=!0,h.innerHTML="",h._scrollSpy&&(window.removeEventListener("scroll",h._scrollSpy),h._scrollSpy=null))}var N={async init(g,p={}){let d=y=>g.t?.(y)??y,E=[{id:"type",title:d("type"),open:!0},{id:"tag",title:d("tags"),open:!0,minCount:3,maxCount:30},{id:"quality",title:d("browse_quality"),open:!1}],h=[["premium",d("quality_premium")],["featured",d("quality_featured")],["standard",d("quality_standard")],["basic",d("quality_basic")],["stub",d("quality_stub")]],B=p.TITLE??d("all_pages"),k=p.PAGE_SIZE??50,_=p.FACETS??E,M=p.QUALITY_LEVELS??h,q=p.BOOK_ORDER??[],$={...F,...p.TYPE_LABELS??{}},L={TITLE:B,PAGE_SIZE:k,FACETS:_,QUALITY_LEVELS:M,BOOK_ORDER:q,TYPE_LABELS:$};g.registerSpecialPage({id:"Special:AllPages",render(y){G(y,L)}}),g.browseCategoryRedirect=(y,S)=>{let x=y==="type"?`type=${encodeURIComponent(S)}`:`tag=${encodeURIComponent(S)}`;location.hash=encodeURIComponent("Special:AllPages")+"?"+x}}};function G(g,{TITLE:p,PAGE_SIZE:d,FACETS:E,QUALITY_LEVELS:h,BOOK_ORDER:B,TYPE_LABELS:k}){let _=e=>g.t?.(e)??e,M=g.registry.pages,q=Object.entries(M).filter(([e])=>!e.startsWith("Special:")).map(([e,t])=>({id:e,...t})),$={},L={},y={},S={};for(let e of q){let t=e.type||"unknown";$[t]=($[t]||0)+1;for(let a of e.tags||[])L[a]=(L[a]||0)+1;for(let a of e.books||[])y[a]=(y[a]||0)+1;let s=e.quality||"stub";S[s]=(S[s]||0)+1}let x=Object.keys($).sort((e,t)=>$[t]-$[e]),A=B.filter(e=>y[e]);function T(){let e=decodeURIComponent(location.hash.slice(1)),t=e.indexOf("?"),s=new URLSearchParams(t>=0?e.slice(t+1):"");return{types:s.getAll("type"),books:s.getAll("book"),tags:s.getAll("tag"),qlevel:s.get("q")||"",search:s.get("s")||"",page:Math.max(1,parseInt(s.get("page")||"1",10))}}function w(e){let t=new URLSearchParams;e.types.forEach(a=>t.append("type",a)),e.books.forEach(a=>t.append("book",a)),e.tags.forEach(a=>t.append("tag",a)),e.qlevel&&t.set("q",e.qlevel),e.search&&t.set("s",e.search),e.page>1&&t.set("page",String(e.page));let s=t.toString();return"#"+encodeURIComponent("Special:AllPages")+(s?"?"+s:"")}function I(e){let t=q;if(e.types.length&&(t=t.filter(s=>e.types.includes(s.type||"unknown"))),e.books.length&&(t=t.filter(s=>e.books.some(a=>(s.books||[]).includes(a)))),e.tags.length&&(t=t.filter(s=>e.tags.every(a=>(s.tags||[]).includes(a)))),e.qlevel&&(t=t.filter(s=>(s.quality||"stub")===e.qlevel)),e.search){let s=e.search.toLowerCase();t=t.filter(a=>a.id.toLowerCase().includes(s)||(a.label||"").toLowerCase().includes(s)||(a.aliases||[]).some(f=>f.toLowerCase().includes(s)))}return t.slice().sort((s,a)=>(a.quality_score||0)-(s.quality_score||0)||String(s.label||s.id).localeCompare(String(a.label||a.id),"zh"))}function P(e,t){let{id:s,title:a,open:f=!0}=e,c="";if(s==="type"){if(c=x.map(l=>{let i=t.types.includes(l);return`<label class="facet-item${i?" active":""}">
          <input type="checkbox" data-facet="type" data-val="${r(l)}"${i?" checked":""}>
          <span class="facet-label">${r(k[l]||l)}</span>
          <span class="facet-count">${$[l]}</span>
        </label>`}).join(""),!c)return""}else if(s==="tag"){let l=e.minCount??3,i=e.maxCount??30;if(c=Object.entries(L).filter(([,u])=>u>=l).sort((u,v)=>v[1]-u[1]).slice(0,i).map(([u])=>u).map(u=>{let v=t.tags.includes(u);return`<label class="facet-item${v?" active":""}">
          <input type="checkbox" data-facet="tag" data-val="${r(u)}"${v?" checked":""}>
          <span class="facet-label">${r(u)}</span>
          <span class="facet-count">${L[u]}</span>
        </label>`}).join(""),!c)return""}else if(s==="quality")c=h.map(([l,i])=>`<label class="facet-item${t.qlevel===l?" active":""}">
          <input type="radio" name="qlevel" data-facet="q" data-val="${l}"${t.qlevel===l?" checked":""}>
          <span class="facet-label">${i}</span>
          <span class="facet-count">${S[l]||0}</span>
        </label>`).join("");else if(s==="book"&&(!A.length||(c=A.map(l=>{let i=t.books.includes(l);return`<label class="facet-item${i?" active":""}">
          <input type="checkbox" data-facet="book" data-val="${r(l)}"${i?" checked":""}>
          <span class="facet-label">${r(l)}</span>
          <span class="facet-count">${y[l]}</span>
        </label>`}).join(""),!c)))return"";let n=s==="tag"?" facet-tags":"";return`
      <details class="facet-group"${f?" open":""}>
        <summary class="facet-group-title">${r(a)}</summary>
        <div class="facet-items${n}">${c}</div>
      </details>`}function Y(e){return`<aside class="facet-panel">
      <div class="facet-reset-row">
        <strong>\u7B5B\u9009</strong>
        <button class="facet-reset-btn" id="facet-reset">\u6E05\u9664</button>
      </div>
      ${E.map(s=>P(s,e)).join("")}
    </aside>`}function C(e,t){let s=e.length,a=Math.max(1,Math.ceil(s/d)),f=Math.min(t.page,a),n=e.slice((f-1)*d,f*d).map(o=>{let u=U[o.quality]?`<span class="res-quality res-quality-${o.quality}">${U[o.quality]}</span>`:"",v=o.quality_score!=null?`<span class="res-score">Q=${o.quality_score}</span>`:"",H=(o.books||[]).map(b=>`<span class="res-tag">${r(b)}</span>`).join(""),m=o.description?`<div class="res-desc">${r(o.description)}</div>`:"";return`<li class="res-item">
        <a class="res-title" href="#${encodeURIComponent(o.id)}">${r(o.label||o.id)}</a>
        ${m}
        <div class="res-meta">
          <span class="res-type">${r(k[o.type]||o.type||"")}</span>
          ${u}${v}${H}
        </div>
      </li>`}).join(""),l="";if(a>1){let o=(m,b)=>`<a class="pager-btn${m===f?" active":""}" href="${w({...t,page:m})}">${b}</a>`,u=f>1?o(f-1,"\u2190"):"",v=f<a?o(f+1,"\u2192"):"",H=Array.from({length:a},(m,b)=>b+1).filter(m=>m<=2||m>=a-1||Math.abs(m-f)<=2).reduce((m,b,O,Q)=>(O>0&&b-Q[O-1]>1&&m.push("\u2026"),m.push(b),m),[]).map(m=>typeof m=="string"?'<span class="pager-ellipsis">\u2026</span>':o(m,m)).join("");l=`<div class="pager">${u}${H}${v}</div>`}let i=[...t.types.map(o=>k[o]||o),...t.books,...t.tags,...t.qlevel?[t.qlevel]:[],...t.search?[`"${t.search}"`]:[]].join(" \xB7 ");return`<div class="res-header">
        <span class="res-count">\u5171 <strong>${s}</strong> \u4E2A\u9875\u9762${i?" \xB7 "+i:""}</span>
      </div>
      <ul class="res-list">${n||`<li class="res-empty">${_("no_results")}</li>`}</ul>
      ${l}`}function D(e){let t=[`<option value="">${_("browse_all_types")}</option>`].concat(x.map(a=>`<option value="${r(a)}"${e.types[0]===a?" selected":""}>${r(k[a]||a)} (${$[a]})</option>`)).join(""),s=A.length?[`<option value="">${_("browse_all_volumes")}</option>`].concat(A.map(a=>`<option value="${r(a)}"${e.books[0]===a?" selected":""}>${r(a)} (${y[a]})</option>`)).join(""):"";return`
      <div class="ap-mobile-filters">
        <input id="ap-search" class="allpages-search" type="search"
          placeholder="\u641C\u7D22\u9875\u9762\u540D\u79F0\u6216\u522B\u540D\u2026" value="${r(e.search)}">
        <select id="ap-type-select" class="ap-type-select">${t}</select>
        ${s?`<select id="ap-book-select" class="ap-type-select">${s}</select>`:""}
      </div>`}function j(){let e=T(),t=I(e),s=document.getElementById("article"),a=window.innerWidth<700;a?s.innerHTML=`
        <nav class="category-crumb"><a href="#">\u2190 \u9996\u9875</a></nav>
        <h1>${r(p)}</h1>
        <div class="allpages-mobile">
          ${D(e)}
          <div id="ap-results">${C(t,e)}</div>
        </div>`:s.innerHTML=`
        <nav class="category-crumb"><a href="#">\u2190 \u9996\u9875</a></nav>
        <h1>${r(p)}</h1>
        <div class="allpages-layout">
          ${Y(e)}
          <div class="allpages-main">
            <div class="allpages-search-row">
              <input id="ap-search" class="allpages-search" type="search"
                placeholder="\u641C\u7D22\u9875\u9762\u540D\u79F0\u6216\u522B\u540D\u2026" value="${r(e.search)}">
            </div>
            <div id="ap-results">${C(t,e)}</div>
          </div>
        </div>`,document.body.classList.add("is-home"),R(),document.getElementById("crumb").textContent=p,document.title=`${p} \xB7 ${document.title.split("\xB7").pop().trim()}`,document.getElementById("src-info").textContent=g.lang==="en"?`${q.length} pages`:`\u5171 ${q.length} \u9875`,document.getElementById("broken-info").textContent="",window.scrollTo(0,0);let f;s.querySelector("#ap-search").addEventListener("input",c=>{clearTimeout(f),f=setTimeout(()=>{let n=T();n.search=c.target.value.trim(),n.page=1,history.replaceState(null,"",w(n)),document.getElementById("ap-results").innerHTML=C(I(n),n)},200)}),a?(s.querySelector("#ap-type-select")?.addEventListener("change",c=>{let n=T();n.types=c.target.value?[c.target.value]:[],n.page=1,history.replaceState(null,"",w(n)),document.getElementById("ap-results").innerHTML=C(I(n),n)}),s.querySelector("#ap-book-select")?.addEventListener("change",c=>{let n=T();n.books=c.target.value?[c.target.value]:[],n.page=1,history.replaceState(null,"",w(n)),document.getElementById("ap-results").innerHTML=C(I(n),n)})):(s.querySelectorAll("input[data-facet]").forEach(c=>{c.addEventListener("change",()=>{let n=T(),{facet:l,val:i}=c.dataset;l==="type"?n.types=c.checked?[...new Set([...n.types,i])]:n.types.filter(o=>o!==i):l==="book"?n.books=c.checked?[...new Set([...n.books,i])]:n.books.filter(o=>o!==i):l==="tag"?n.tags=c.checked?[...new Set([...n.tags,i])]:n.tags.filter(o=>o!==i):l==="q"&&(n.qlevel=c.checked?i:""),n.page=1,history.replaceState(null,"",w(n)),document.getElementById("ap-results").innerHTML=C(I(n),n),s.querySelectorAll(".facet-item").forEach(o=>{let u=o.querySelector("input");o.classList.toggle("active",!!(u&&u.checked))})})}),s.querySelector("#facet-reset")?.addEventListener("click",()=>{history.replaceState(null,"",w({types:[],books:[],tags:[],qlevel:"",search:"",page:1})),j()}))}j()}export{N as default};
