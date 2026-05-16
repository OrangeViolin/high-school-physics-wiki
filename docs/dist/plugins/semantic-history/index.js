var j=[{type:"new",re:/^(新增|add)[：:]/i},{type:"fix",re:/^(fix|FIX\d*|修复|bug)[：:\s]/i},{type:"content",re:/^(enrich|wikify|wikify-|章节链接|添加|content|feat)[：:\s]/i},{type:"refactor",re:/^(refactor|重构)[：:\s]/i},{type:"housekeeping",re:/^(HKP\d*|WKP\d*|chore|butler|task)[：:\s]/i},{type:"media",re:/^(图片|media|image|添加首页配图)[：:\s]/i},{type:"home",re:/^(首页|home)[：:\s]/i},{type:"docs",re:/^(docs?|文档)[：:\s]/i}],d={new:{zh:"\u65B0\u589E",en:"New",color:"#276749"},fix:{zh:"\u4FEE\u590D",en:"Fix",color:"#9b2c2c"},content:{zh:"\u5185\u5BB9",en:"Content",color:"#2b6cb0"},refactor:{zh:"\u91CD\u6784",en:"Refactor",color:"#553c9a"},housekeeping:{zh:"\u7EF4\u62A4",en:"Housekeeping",color:"#7b5e1a"},media:{zh:"\u56FE\u7247",en:"Media",color:"#7b4d1a"},home:{zh:"\u9996\u9875",en:"Home",color:"#1a5276"},docs:{zh:"\u6587\u6863",en:"Docs",color:"#285e4b"},other:{zh:"\u5176\u4ED6",en:"Other",color:"#4a5568"}};function _(e=""){for(let{type:t,re:n}of j)if(n.test(e))return t;return"other"}var k=500;function B(e,t){return Math.abs((t||0)-(e||0))>=k?"major":"minor"}function I(e,t){let n=t[e.page]||{},o=(e.size||0)-(e.size_before||0);return{...e,pageType:n.type||"",pageLabel:n.label||e.page,changeType:_(e.summary),magnitude:B(e.size_before,e.size),sizeDelta:o,tag:(e.summary||"").split(/[：:\s]/)[0]||""}}function T(e,t){return e.map(n=>I(n,t))}var b=50,O={async init(e){e.registerSpecialPage({id:"Special:SemanticHistory",async render(t,n){await R(t,n)}}),document.addEventListener("wiki:historyRendered",()=>{q(e)})}},$=null;async function P(e){if($)return $;let t=`?v=${Math.floor(Date.now()/6e4)}`,n=await fetch("recent.lite.jsonl"+t);if(!n.ok)throw new Error("recent.lite.jsonl \u52A0\u8F7D\u5931\u8D25");let a=(await n.text()).trim().split(`
`).filter(Boolean).map(s=>JSON.parse(s));return $=T(a.reverse(),e.registry.pages),$}async function R(e,t){let n=r=>e.t?.(r)??r;S(e,n("sp_sem_hist"),n("loading"));let o;try{o=await P(e)}catch(r){S(e,n("sp_sem_hist"),`<p class="error">${n("error")}\uFF1A${r.message}</p>`);return}let a=t||new URLSearchParams,s=a.get("type")||"",c=a.get("author")||"",m=a.get("changeType")||"",u=a.get("since")||"",p=a.get("until")||"",i=a.get("magnitude")||"",l=parseInt(a.get("page")||"1",10),h=o;s&&(h=h.filter(r=>r.pageType===s)),c&&(h=h.filter(r=>r.author===c)),m&&(h=h.filter(r=>r.changeType===m)),i&&(h=h.filter(r=>r.magnitude===i)),u&&(h=h.filter(r=>r.timestamp>=u)),p&&(h=h.filter(r=>r.timestamp<=p+"T23:59:59"));let f=h.length,y=Math.max(1,Math.ceil(f/b)),E=h.slice((l-1)*b,l*b),v=[...new Set(o.map(r=>r.pageType).filter(Boolean))].sort(),x=[...new Set(o.map(r=>r.author).filter(Boolean))].sort(),C=Object.keys(d),z=n("sp_sem_hist"),H=`
    <h1>${z} <small style="font-size:.6em;font-weight:normal">Special:SemanticHistory</small></h1>
    ${A(o,h,n)}
    ${M(s,c,m,u,p,i,v,x,C,n)}
    <p style="color:#666;margin:.5em 0">${f} ${n("sh_revisions")}${f!==o.length?e.lang==="zh"?`\uFF08\u5171 ${o.length} \u6761\uFF09`:`(${o.length} total)`:""}</p>
    ${D(E,n,e.lang)}
    ${U(l,y,a,n)}`;S(e,z,H),document.querySelector(".sh-filter")?.addEventListener("submit",r=>{r.preventDefault();let L=new FormData(r.target),w=new URLSearchParams(L).toString();location.hash=encodeURIComponent("Special:SemanticHistory")+(w?"?"+w:"")})}function A(e,t,n){let o=new Set(t.map(c=>c.page)).size,a=new Set(t.map(c=>c.author)).size,s=t.filter(c=>c.magnitude==="major").length;return`<div class="sh-stats">
    <span>\u{1F4C4} ${t.length}</span>
    <span>\u{1F4D1} ${o}</span>
    <span>\u270D\uFE0F ${a}</span>
    <span>\u2B06\uFE0F ${s} ${n("sh_major").toLowerCase()}</span>
  </div>`}function M(e,t,n,o,a,s,c,m,u,p){let i=(l,h,f)=>`<option value="${g(l)}"${l===f?" selected":""}>${g(h)}</option>`;return`<form class="sh-filter">
    <select name="type">
      <option value="">${p("sh_all_types")}</option>
      ${c.map(l=>i(l,l,e)).join("")}
    </select>
    <select name="author">
      <option value="">${p("sh_all_authors")}</option>
      ${m.map(l=>i(l,l,t)).join("")}
    </select>
    <select name="changeType">
      <option value="">${p("sh_all_changes")}</option>
      ${u.map(l=>i(l,core.lang==="zh"?d[l].zh:d[l].en||d[l].zh,n)).join("")}
    </select>
    <select name="magnitude">
      <option value="">${p("sh_any_scale")}</option>
      ${i("major",p("sh_major"),s)}
      ${i("minor",p("sh_minor"),s)}
    </select>
    <input type="date" name="since" value="${g(o)}" title="${p("sh_date_since")}">
    <input type="date" name="until" value="${g(a)}" title="${p("sh_date_until")}">
    <button type="submit">${p("sh_filter")}</button>
    <a href="#${encodeURIComponent("Special:SemanticHistory")}" class="sh-reset">${p("sh_reset")}</a>
  </form>`}function D(e,t,n){if(!e.length)return`<p>${t("sh_no_results")}</p>`;let o=e.map(a=>{let s=d[a.changeType]||d.other,c=n==="zh"?s.zh:s.en||s.zh,m=`<span class="sh-badge" style="background:${s.color}">${c}</span>`,u=a.magnitude==="major"?`<span class="sh-badge sh-badge-major">${t("sh_major")}</span>`:"",p=a.sizeDelta>=0?`+${a.sizeDelta}`:`${a.sizeDelta}`,i=a.sizeDelta>=0?"sh-delta-pos":"sh-delta-neg",l=a.timestamp.slice(0,16).replace("T"," "),h=`#${encodeURIComponent(a.page)}`,f=`#?history=${encodeURIComponent(a.page)}`,y=a.pageType?`<span class="sh-type">${g(a.pageType)}</span>`:"";return`<tr>
      <td><a href="${h}">${g(a.pageLabel)}</a>${y}</td>
      <td><div class="sh-badges">${m}${u}</div></td>
      <td>${g(a.author)}</td>
      <td class="${i}">${p}</td>
      <td class="sh-summary">${g(a.summary)}</td>
      <td><a href="${f}">${l}</a></td>
    </tr>`}).join("");return`<table class="wikitable sh-table">
    <thead><tr>
      <th>${t("sh_col_page")}</th><th>${t("sh_col_change")}</th><th>${t("rc_col_author")}</th><th>${t("sh_col_delta")}</th><th>${t("rc_col_summary")}</th><th>${t("rc_col_time")}</th>
    </tr></thead>
    <tbody>${o}</tbody>
  </table>`}function U(e,t,n,o){if(t<=1)return"";let a=encodeURIComponent("Special:SemanticHistory"),s=new URLSearchParams(n),c=i=>(s.set("page",i),i===e?`<span class="pager-current">${i}</span>`:`<a class="pager-link" href="#${a}?${s}">${i}</a>`),m=[];e>1&&(s.set("page",e-1),m.push(`<a class="pager-link" href="#${a}?${s}">${o("sh_prev_page")}</a>`));let u=Math.max(1,e-2),p=Math.min(t,e+2);for(let i=u;i<=p;i++)m.push(c(i));return e<t&&(s.set("page",e+1),m.push(`<a class="pager-link" href="#${a}?${s}">${o("sh_next_page")}</a>`)),`<div class="pager">${m.join(" ")}</div>`}function q(e){let t=document.querySelector(".recent-changes");t&&t.querySelectorAll("tr[data-rev]").forEach(n=>{let o=n.dataset.summary||"",a=_(o),s=d[a]||d.other,c=document.createElement("span");c.className="sh-badge",c.style.background=s.color,c.textContent=e.lang==="zh"?s.zh:s.en||s.zh;let m=n.querySelector("td.summary, td:nth-child(3)");m&&m.prepend(c)})}function S(e,t,n){document.body.classList.remove("is-home"),document.getElementById("article").innerHTML=n;let o=document.getElementById("infobox");o&&(o.innerHTML="",o.hidden=!0),document.getElementById("crumb").textContent="Special / "+t,document.title=t+" \xB7 "+e.siteName,document.getElementById("src-info").innerHTML="",document.getElementById("broken-info").textContent="",window.scrollTo(0,0)}function g(e){return String(e??"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}export{O as default};
