import{TYPE_LABELS as R}from"@wiki/local/config/types.js";function r(g){return String(g).replace(/[&<>"']/g,p=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[p])}var M={premium:"\u65D7\u8230",featured:"\u7CBE\u54C1",standard:"\u6807\u51C6"};function O(){let g=document.getElementById("sidebar");g&&(g.hidden=!0);let p=document.getElementById("infobox");p&&(p.hidden=!0,p.innerHTML="");let y=document.getElementById("sidebar-portrait");y&&(y.hidden=!0,y.innerHTML="");let b=document.getElementById("sidebar-map");b&&(b.hidden=!0,b.innerHTML="");let h=document.getElementById("toc-sidebar");h&&(h.hidden=!0,h.innerHTML="",h._scrollSpy&&(window.removeEventListener("scroll",h._scrollSpy),h._scrollSpy=null))}var Q=[{id:"type",title:"\u7C7B\u578B",open:!0},{id:"tag",title:"\u6807\u7B7E",open:!0,minCount:3,maxCount:30},{id:"quality",title:"\u5185\u5BB9\u8D28\u91CF",open:!1}],G=[["premium","\u65D7\u8230"],["featured","\u7CBE\u54C1"],["standard","\u6807\u51C6"],["basic","\u57FA\u7840"],["stub","\u5B58\u6839"]],W={async init(g,p={}){let y=p.TITLE??g.t?.("all_pages")??"\u5168\u90E8\u9875\u9762",b=p.PAGE_SIZE??50,h=p.FACETS??Q,x=p.QUALITY_LEVELS??G,L=p.BOOK_ORDER??[],A={...R,...p.TYPE_LABELS??{}},C={TITLE:y,PAGE_SIZE:b,FACETS:h,QUALITY_LEVELS:x,BOOK_ORDER:L,TYPE_LABELS:A};g.registerSpecialPage({id:"Special:AllPages",render(m){V(m,C)}}),g.browseCategoryRedirect=(m,k)=>{let E=m==="type"?`type=${encodeURIComponent(k)}`:`tag=${encodeURIComponent(k)}`;location.hash=encodeURIComponent("Special:AllPages")+"?"+E}}};function V(g,{TITLE:p,PAGE_SIZE:y,FACETS:b,QUALITY_LEVELS:h,BOOK_ORDER:x,TYPE_LABELS:L}){let A=g.registry.pages,C=Object.entries(A).filter(([e])=>!e.startsWith("Special:")).map(([e,t])=>({id:e,...t})),m={},k={},E={},B={};for(let e of C){let t=e.type||"unknown";m[t]=(m[t]||0)+1;for(let a of e.tags||[])k[a]=(k[a]||0)+1;for(let a of e.books||[])E[a]=(E[a]||0)+1;let s=e.quality||"stub";B[s]=(B[s]||0)+1}let H=Object.keys(m).sort((e,t)=>m[t]-m[e]),I=x.filter(e=>E[e]);function w(){let e=decodeURIComponent(location.hash.slice(1)),t=e.indexOf("?"),s=new URLSearchParams(t>=0?e.slice(t+1):"");return{types:s.getAll("type"),books:s.getAll("book"),tags:s.getAll("tag"),qlevel:s.get("q")||"",search:s.get("s")||"",page:Math.max(1,parseInt(s.get("page")||"1",10))}}function S(e){let t=new URLSearchParams;e.types.forEach(a=>t.append("type",a)),e.books.forEach(a=>t.append("book",a)),e.tags.forEach(a=>t.append("tag",a)),e.qlevel&&t.set("q",e.qlevel),e.search&&t.set("s",e.search),e.page>1&&t.set("page",String(e.page));let s=t.toString();return"#"+encodeURIComponent("Special:AllPages")+(s?"?"+s:"")}function T(e){let t=C;if(e.types.length&&(t=t.filter(s=>e.types.includes(s.type||"unknown"))),e.books.length&&(t=t.filter(s=>e.books.some(a=>(s.books||[]).includes(a)))),e.tags.length&&(t=t.filter(s=>e.tags.every(a=>(s.tags||[]).includes(a)))),e.qlevel&&(t=t.filter(s=>(s.quality||"stub")===e.qlevel)),e.search){let s=e.search.toLowerCase();t=t.filter(a=>a.id.toLowerCase().includes(s)||(a.label||"").toLowerCase().includes(s)||(a.aliases||[]).some(f=>f.toLowerCase().includes(s)))}return t.slice().sort((s,a)=>(a.quality_score||0)-(s.quality_score||0)||String(s.label||s.id).localeCompare(String(a.label||a.id),"zh"))}function F(e,t){let{id:s,title:a,open:f=!0}=e,c="";if(s==="type"){if(c=H.map(l=>{let i=t.types.includes(l);return`<label class="facet-item${i?" active":""}">
          <input type="checkbox" data-facet="type" data-val="${r(l)}"${i?" checked":""}>
          <span class="facet-label">${r(L[l]||l)}</span>
          <span class="facet-count">${m[l]}</span>
        </label>`}).join(""),!c)return""}else if(s==="tag"){let l=e.minCount??3,i=e.maxCount??30;if(c=Object.entries(k).filter(([,d])=>d>=l).sort((d,$)=>$[1]-d[1]).slice(0,i).map(([d])=>d).map(d=>{let $=t.tags.includes(d);return`<label class="facet-item${$?" active":""}">
          <input type="checkbox" data-facet="tag" data-val="${r(d)}"${$?" checked":""}>
          <span class="facet-label">${r(d)}</span>
          <span class="facet-count">${k[d]}</span>
        </label>`}).join(""),!c)return""}else if(s==="quality")c=h.map(([l,i])=>`<label class="facet-item${t.qlevel===l?" active":""}">
          <input type="radio" name="qlevel" data-facet="q" data-val="${l}"${t.qlevel===l?" checked":""}>
          <span class="facet-label">${i}</span>
          <span class="facet-count">${B[l]||0}</span>
        </label>`).join("");else if(s==="book"&&(!I.length||(c=I.map(l=>{let i=t.books.includes(l);return`<label class="facet-item${i?" active":""}">
          <input type="checkbox" data-facet="book" data-val="${r(l)}"${i?" checked":""}>
          <span class="facet-label">${r(l)}</span>
          <span class="facet-count">${E[l]}</span>
        </label>`}).join(""),!c)))return"";let n=s==="tag"?" facet-tags":"";return`
      <details class="facet-group"${f?" open":""}>
        <summary class="facet-group-title">${r(a)}</summary>
        <div class="facet-items${n}">${c}</div>
      </details>`}function P(e){return`<aside class="facet-panel">
      <div class="facet-reset-row">
        <strong>\u7B5B\u9009</strong>
        <button class="facet-reset-btn" id="facet-reset">\u6E05\u9664</button>
      </div>
      ${b.map(s=>F(s,e)).join("")}
    </aside>`}function q(e,t){let s=e.length,a=Math.max(1,Math.ceil(s/y)),f=Math.min(t.page,a),n=e.slice((f-1)*y,f*y).map(o=>{let d=M[o.quality]?`<span class="res-quality res-quality-${o.quality}">${M[o.quality]}</span>`:"",$=o.quality_score!=null?`<span class="res-score">Q=${o.quality_score}</span>`:"",_=(o.books||[]).map(v=>`<span class="res-tag">${r(v)}</span>`).join(""),u=o.description?`<div class="res-desc">${r(o.description)}</div>`:"";return`<li class="res-item">
        <a class="res-title" href="#${encodeURIComponent(o.id)}">${r(o.label||o.id)}</a>
        ${u}
        <div class="res-meta">
          <span class="res-type">${r(L[o.type]||o.type||"")}</span>
          ${d}${$}${_}
        </div>
      </li>`}).join(""),l="";if(a>1){let o=(u,v)=>`<a class="pager-btn${u===f?" active":""}" href="${S({...t,page:u})}">${v}</a>`,d=f>1?o(f-1,"\u2190"):"",$=f<a?o(f+1,"\u2192"):"",_=Array.from({length:a},(u,v)=>v+1).filter(u=>u<=2||u>=a-1||Math.abs(u-f)<=2).reduce((u,v,j,D)=>(j>0&&v-D[j-1]>1&&u.push("\u2026"),u.push(v),u),[]).map(u=>typeof u=="string"?'<span class="pager-ellipsis">\u2026</span>':o(u,u)).join("");l=`<div class="pager">${d}${_}${$}</div>`}let i=[...t.types.map(o=>L[o]||o),...t.books,...t.tags,...t.qlevel?[t.qlevel]:[],...t.search?[`"${t.search}"`]:[]].join(" \xB7 ");return`<div class="res-header">
        <span class="res-count">\u5171 <strong>${s}</strong> \u4E2A\u9875\u9762${i?" \xB7 "+i:""}</span>
      </div>
      <ul class="res-list">${n||'<li class="res-empty">\u65E0\u5339\u914D\u7ED3\u679C</li>'}</ul>
      ${l}`}function Y(e){let t=['<option value="">\u5168\u90E8\u7C7B\u578B</option>'].concat(H.map(a=>`<option value="${r(a)}"${e.types[0]===a?" selected":""}>${r(L[a]||a)} (${m[a]})</option>`)).join(""),s=I.length?['<option value="">\u5168\u90E8\u4E66\u518C</option>'].concat(I.map(a=>`<option value="${r(a)}"${e.books[0]===a?" selected":""}>${r(a)} (${E[a]})</option>`)).join(""):"";return`
      <div class="ap-mobile-filters">
        <input id="ap-search" class="allpages-search" type="search"
          placeholder="\u641C\u7D22\u9875\u9762\u540D\u79F0\u6216\u522B\u540D\u2026" value="${r(e.search)}">
        <select id="ap-type-select" class="ap-type-select">${t}</select>
        ${s?`<select id="ap-book-select" class="ap-type-select">${s}</select>`:""}
      </div>`}function U(){let e=w(),t=T(e),s=document.getElementById("article"),a=window.innerWidth<700;a?s.innerHTML=`
        <nav class="category-crumb"><a href="#">\u2190 \u9996\u9875</a></nav>
        <h1>${r(p)}</h1>
        <div class="allpages-mobile">
          ${Y(e)}
          <div id="ap-results">${q(t,e)}</div>
        </div>`:s.innerHTML=`
        <nav class="category-crumb"><a href="#">\u2190 \u9996\u9875</a></nav>
        <h1>${r(p)}</h1>
        <div class="allpages-layout">
          ${P(e)}
          <div class="allpages-main">
            <div class="allpages-search-row">
              <input id="ap-search" class="allpages-search" type="search"
                placeholder="\u641C\u7D22\u9875\u9762\u540D\u79F0\u6216\u522B\u540D\u2026" value="${r(e.search)}">
            </div>
            <div id="ap-results">${q(t,e)}</div>
          </div>
        </div>`,document.body.classList.add("is-home"),O(),document.getElementById("crumb").textContent=p,document.title=`${p} \xB7 ${document.title.split("\xB7").pop().trim()}`,document.getElementById("src-info").textContent=`\u5171 ${C.length} \u9875`,document.getElementById("broken-info").textContent="",window.scrollTo(0,0);let f;s.querySelector("#ap-search").addEventListener("input",c=>{clearTimeout(f),f=setTimeout(()=>{let n=w();n.search=c.target.value.trim(),n.page=1,history.replaceState(null,"",S(n)),document.getElementById("ap-results").innerHTML=q(T(n),n)},200)}),a?(s.querySelector("#ap-type-select")?.addEventListener("change",c=>{let n=w();n.types=c.target.value?[c.target.value]:[],n.page=1,history.replaceState(null,"",S(n)),document.getElementById("ap-results").innerHTML=q(T(n),n)}),s.querySelector("#ap-book-select")?.addEventListener("change",c=>{let n=w();n.books=c.target.value?[c.target.value]:[],n.page=1,history.replaceState(null,"",S(n)),document.getElementById("ap-results").innerHTML=q(T(n),n)})):(s.querySelectorAll("input[data-facet]").forEach(c=>{c.addEventListener("change",()=>{let n=w(),{facet:l,val:i}=c.dataset;l==="type"?n.types=c.checked?[...new Set([...n.types,i])]:n.types.filter(o=>o!==i):l==="book"?n.books=c.checked?[...new Set([...n.books,i])]:n.books.filter(o=>o!==i):l==="tag"?n.tags=c.checked?[...new Set([...n.tags,i])]:n.tags.filter(o=>o!==i):l==="q"&&(n.qlevel=c.checked?i:""),n.page=1,history.replaceState(null,"",S(n)),document.getElementById("ap-results").innerHTML=q(T(n),n),s.querySelectorAll(".facet-item").forEach(o=>{let d=o.querySelector("input");o.classList.toggle("active",!!(d&&d.checked))})})}),s.querySelector("#facet-reset")?.addEventListener("click",()=>{history.replaceState(null,"",S({types:[],books:[],tags:[],qlevel:"",search:"",page:1})),U()}))}U()}export{W as default};
