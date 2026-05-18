import{TYPE_LABELS as F}from"@wiki/local/config/types.js";function r(m){return String(m).replace(/[&<>"']/g,p=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[p])}var H={premium:"quality_premium",featured:"quality_featured",standard:"quality_standard",basic:"quality_basic",stub:"quality_stub"};function R(){let m=document.getElementById("sidebar");m&&(m.hidden=!0);let p=document.getElementById("infobox");p&&(p.hidden=!0,p.innerHTML="");let u=document.getElementById("sidebar-portrait");u&&(u.hidden=!0,u.innerHTML="");let k=document.getElementById("sidebar-map");k&&(k.hidden=!0,k.innerHTML="");let $=document.getElementById("toc-sidebar");$&&($.hidden=!0,$.innerHTML="",$._scrollSpy&&(window.removeEventListener("scroll",$._scrollSpy),$._scrollSpy=null))}var K={async init(m,p={}){let u=y=>m.t?.(y)??y,k=[{id:"type",title:u("type"),open:!0},{id:"tag",title:u("tags"),open:!0,minCount:3,maxCount:30},{id:"quality",title:u("browse_quality"),open:!1}],$=[["premium",u("quality_premium")],["featured",u("quality_featured")],["standard",u("quality_standard")],["basic",u("quality_basic")],["stub",u("quality_stub")]],B=p.TITLE??u("all_pages"),_=p.PAGE_SIZE??50,h=p.FACETS??k,j=p.QUALITY_LEVELS??$,E=p.BOOK_ORDER??[],b={...F,...p.TYPE_LABELS??{}},L={TITLE:B,PAGE_SIZE:_,FACETS:h,QUALITY_LEVELS:j,BOOK_ORDER:E,TYPE_LABELS:b};m.registerSpecialPage({id:"Special:AllPages",render(y){z(y,L)}}),m.browseCategoryRedirect=(y,S)=>{let I=y==="type"?`type=${encodeURIComponent(S)}`:`tag=${encodeURIComponent(S)}`;location.hash=encodeURIComponent("Special:AllPages")+"?"+I}}};function z(m,{TITLE:p,PAGE_SIZE:u,FACETS:k,QUALITY_LEVELS:$,BOOK_ORDER:B,TYPE_LABELS:_}){let h=e=>m.t?.(e)??e,j=m.registry.pages,E=Object.entries(j).filter(([e])=>!e.startsWith("Special:")).map(([e,t])=>({id:e,...t})),b={},L={},y={},S={};for(let e of E){let t=e.type||"unknown";b[t]=(b[t]||0)+1;for(let a of e.tags||[])L[a]=(L[a]||0)+1;for(let a of e.books||[])y[a]=(y[a]||0)+1;let s=e.quality||"stub";S[s]=(S[s]||0)+1}let I=Object.keys(b).sort((e,t)=>b[t]-b[e]),A=B.filter(e=>y[e]);function x(){let e=decodeURIComponent(location.hash.slice(1)),t=e.indexOf("?"),s=new URLSearchParams(t>=0?e.slice(t+1):"");return{types:s.getAll("type"),books:s.getAll("book"),tags:s.getAll("tag"),qlevel:s.get("q")||"",search:s.get("s")||"",page:Math.max(1,parseInt(s.get("page")||"1",10))}}function w(e){let t=new URLSearchParams;e.types.forEach(a=>t.append("type",a)),e.books.forEach(a=>t.append("book",a)),e.tags.forEach(a=>t.append("tag",a)),e.qlevel&&t.set("q",e.qlevel),e.search&&t.set("s",e.search),e.page>1&&t.set("page",String(e.page));let s=t.toString();return"#"+encodeURIComponent("Special:AllPages")+(s?"?"+s:"")}function T(e){let t=E;if(e.types.length&&(t=t.filter(s=>e.types.includes(s.type||"unknown"))),e.books.length&&(t=t.filter(s=>e.books.some(a=>(s.books||[]).includes(a)))),e.tags.length&&(t=t.filter(s=>e.tags.every(a=>(s.tags||[]).includes(a)))),e.qlevel&&(t=t.filter(s=>(s.quality||"stub")===e.qlevel)),e.search){let s=e.search.toLowerCase();t=t.filter(a=>a.id.toLowerCase().includes(s)||(a.label||"").toLowerCase().includes(s)||(a.aliases||[]).some(g=>g.toLowerCase().includes(s)))}return t.slice().sort((s,a)=>(a.quality_score||0)-(s.quality_score||0)||String(s.label||s.id).localeCompare(String(a.label||a.id),"zh"))}function P(e,t){let{id:s,title:a,open:g=!0}=e,c="";if(s==="type"){if(c=I.map(l=>{let i=t.types.includes(l);return`<label class="facet-item${i?" active":""}">
          <input type="checkbox" data-facet="type" data-val="${r(l)}"${i?" checked":""}>
          <span class="facet-label">${r(_[l]||l)}</span>
          <span class="facet-count">${b[l]}</span>
        </label>`}).join(""),!c)return""}else if(s==="tag"){let l=e.minCount??3,i=e.maxCount??30;if(c=Object.entries(L).filter(([,d])=>d>=l).sort((d,v)=>v[1]-d[1]).slice(0,i).map(([d])=>d).map(d=>{let v=t.tags.includes(d);return`<label class="facet-item${v?" active":""}">
          <input type="checkbox" data-facet="tag" data-val="${r(d)}"${v?" checked":""}>
          <span class="facet-label">${r(d)}</span>
          <span class="facet-count">${L[d]}</span>
        </label>`}).join(""),!c)return""}else if(s==="quality")c=$.map(([l,i])=>`<label class="facet-item${t.qlevel===l?" active":""}">
          <input type="radio" name="qlevel" data-facet="q" data-val="${l}"${t.qlevel===l?" checked":""}>
          <span class="facet-label">${i}</span>
          <span class="facet-count">${S[l]||0}</span>
        </label>`).join("");else if(s==="book"&&(!A.length||(c=A.map(l=>{let i=t.books.includes(l);return`<label class="facet-item${i?" active":""}">
          <input type="checkbox" data-facet="book" data-val="${r(l)}"${i?" checked":""}>
          <span class="facet-label">${r(l)}</span>
          <span class="facet-count">${y[l]}</span>
        </label>`}).join(""),!c)))return"";let n=s==="tag"?" facet-tags":"";return`
      <details class="facet-group"${g?" open":""}>
        <summary class="facet-group-title">${r(a)}</summary>
        <div class="facet-items${n}">${c}</div>
      </details>`}function Y(e){let t=k.map(s=>P(s,e)).join("");return`<aside class="facet-panel">
      <div class="facet-reset-row">
        <strong>${h("browse_filter_title")}</strong>
        <button class="facet-reset-btn" id="facet-reset">${h("browse_clear")}</button>
      </div>
      ${t}
    </aside>`}function C(e,t){let s=e.length,a=Math.max(1,Math.ceil(s/u)),g=Math.min(t.page,a),n=e.slice((g-1)*u,g*u).map(o=>{let d=H[o.quality]?`<span class="res-quality res-quality-${o.quality}">${h(H[o.quality])}</span>`:"",v=o.quality_score!=null?`<span class="res-score">Q=${o.quality_score}</span>`:"",M=(o.books||[]).map(q=>`<span class="res-tag">${r(q)}</span>`).join(""),f=o.description?`<div class="res-desc">${r(o.description)}</div>`:"";return`<li class="res-item">
        <a class="res-title" href="#${encodeURIComponent(o.id)}">${r(o.label||o.id)}</a>
        ${f}
        <div class="res-meta">
          <span class="res-type">${r(_[o.type]||o.type||"")}</span>
          ${d}${v}${M}
        </div>
      </li>`}).join(""),l="";if(a>1){let o=(f,q)=>`<a class="pager-btn${f===g?" active":""}" href="${w({...t,page:f})}">${q}</a>`,d=g>1?o(g-1,"\u2190"):"",v=g<a?o(g+1,"\u2192"):"",M=Array.from({length:a},(f,q)=>q+1).filter(f=>f<=2||f>=a-1||Math.abs(f-g)<=2).reduce((f,q,U,Q)=>(U>0&&q-Q[U-1]>1&&f.push("\u2026"),f.push(q),f),[]).map(f=>typeof f=="string"?'<span class="pager-ellipsis">\u2026</span>':o(f,f)).join("");l=`<div class="pager">${d}${M}${v}</div>`}let i=[...t.types.map(o=>_[o]||o),...t.books,...t.tags,...t.qlevel?[t.qlevel]:[],...t.search?[`"${t.search}"`]:[]].join(" \xB7 ");return`<div class="res-header">
        <span class="res-count"><strong>${s}</strong> ${m.lang==="zh"?"\u4E2A\u9875\u9762":m.lang==="ja"?"\u30DA\u30FC\u30B8":`page${s!==1?"s":""}`}${i?" \xB7 "+i:""}</span>
      </div>
      <ul class="res-list">${n||`<li class="res-empty">${h("no_results")}</li>`}</ul>
      ${l}`}function D(e){let t=[`<option value="">${h("browse_all_types")}</option>`].concat(I.map(a=>`<option value="${r(a)}"${e.types[0]===a?" selected":""}>${r(_[a]||a)} (${b[a]})</option>`)).join(""),s=A.length?[`<option value="">${h("browse_all_volumes")}</option>`].concat(A.map(a=>`<option value="${r(a)}"${e.books[0]===a?" selected":""}>${r(a)} (${y[a]})</option>`)).join(""):"";return`
      <div class="ap-mobile-filters">
        <input id="ap-search" class="allpages-search" type="search"
          placeholder="${h("search_placeholder")}" value="${r(e.search)}">
        <select id="ap-type-select" class="ap-type-select">${t}</select>
        ${s?`<select id="ap-book-select" class="ap-type-select">${s}</select>`:""}
      </div>`}function O(){let e=x(),t=T(e),s=document.getElementById("article"),a=window.innerWidth<700;a?s.innerHTML=`
        <nav class="category-crumb"><a href="#">${h("rc_back_home")}</a></nav>
        <h1>${r(p)}</h1>
        <div class="allpages-mobile">
          ${D(e)}
          <div id="ap-results">${C(t,e)}</div>
        </div>`:s.innerHTML=`
        <nav class="category-crumb"><a href="#">${h("rc_back_home")}</a></nav>
        <h1>${r(p)}</h1>
        <div class="allpages-layout">
          ${Y(e)}
          <div class="allpages-main">
            <div class="allpages-search-row">
              <input id="ap-search" class="allpages-search" type="search"
                placeholder="${h("search_placeholder")}" value="${r(e.search)}">
            </div>
            <div id="ap-results">${C(t,e)}</div>
          </div>
        </div>`,document.body.classList.add("is-home"),R(),document.getElementById("crumb").textContent=p,document.title=`${p} \xB7 ${document.title.split("\xB7").pop().trim()}`,document.getElementById("src-info").textContent=m.lang==="zh"?`\u5171 ${E.length} \u9875`:m.lang==="ja"?`${E.length} \u30DA\u30FC\u30B8`:`${E.length} pages`,document.getElementById("broken-info").textContent="",window.scrollTo(0,0);let g;s.querySelector("#ap-search").addEventListener("input",c=>{clearTimeout(g),g=setTimeout(()=>{let n=x();n.search=c.target.value.trim(),n.page=1,history.replaceState(null,"",w(n)),document.getElementById("ap-results").innerHTML=C(T(n),n)},200)}),a?(s.querySelector("#ap-type-select")?.addEventListener("change",c=>{let n=x();n.types=c.target.value?[c.target.value]:[],n.page=1,history.replaceState(null,"",w(n)),document.getElementById("ap-results").innerHTML=C(T(n),n)}),s.querySelector("#ap-book-select")?.addEventListener("change",c=>{let n=x();n.books=c.target.value?[c.target.value]:[],n.page=1,history.replaceState(null,"",w(n)),document.getElementById("ap-results").innerHTML=C(T(n),n)})):(s.querySelectorAll("input[data-facet]").forEach(c=>{c.addEventListener("change",()=>{let n=x(),{facet:l,val:i}=c.dataset;l==="type"?n.types=c.checked?[...new Set([...n.types,i])]:n.types.filter(o=>o!==i):l==="book"?n.books=c.checked?[...new Set([...n.books,i])]:n.books.filter(o=>o!==i):l==="tag"?n.tags=c.checked?[...new Set([...n.tags,i])]:n.tags.filter(o=>o!==i):l==="q"&&(n.qlevel=c.checked?i:""),n.page=1,history.replaceState(null,"",w(n)),document.getElementById("ap-results").innerHTML=C(T(n),n),s.querySelectorAll(".facet-item").forEach(o=>{let d=o.querySelector("input");o.classList.toggle("active",!!(d&&d.checked))})})}),s.querySelector("#facet-reset")?.addEventListener("click",()=>{history.replaceState(null,"",w({types:[],books:[],tags:[],qlevel:"",search:"",page:1})),O()}))}O()}export{K as default};
