var P=Object.defineProperty;var A=(e,t)=>()=>(e&&(t=e(e=0)),t);var R=(e,t)=>{for(var n in t)P(e,n,{get:t[n],enumerable:!0})};var L={};R(L,{CHANGE_TYPE_LABELS:()=>d,enrichAll:()=>_,enrichEntry:()=>x,parseChangeType:()=>E,parseMagnitude:()=>v});function E(e=""){for(let{type:t,re:n}of M)if(n.test(e))return t;return"other"}function v(e,t){return Math.abs((t||0)-(e||0))>=U?"major":"minor"}function x(e,t){let n=t[e.page]||{},s=(e.size||0)-(e.size_before||0);return{...e,pageType:n.type||"",pageLabel:n.label||e.page,changeType:E(e.summary),magnitude:v(e.size_before,e.size),sizeDelta:s,tag:(e.summary||"").split(/[：:\s]/)[0]||""}}function _(e,t){return e.map(n=>x(n,t))}var M,d,U,b=A(()=>{M=[{type:"new",re:/^(新增|add)[：:]/i},{type:"fix",re:/^(fix|FIX\d*|修复|bug)[：:\s]/i},{type:"content",re:/^(enrich|wikify|wikify-|章节链接|添加|content|feat)[：:\s]/i},{type:"refactor",re:/^(refactor|重构)[：:\s]/i},{type:"housekeeping",re:/^(HKP\d*|WKP\d*|chore|butler|task)[：:\s]/i},{type:"media",re:/^(图片|media|image|添加首页配图)[：:\s]/i},{type:"home",re:/^(首页|home)[：:\s]/i},{type:"docs",re:/^(docs?|文档)[：:\s]/i}],d={new:{zh:"\u65B0\u589E",color:"#276749"},fix:{zh:"\u4FEE\u590D",color:"#9b2c2c"},content:{zh:"\u5185\u5BB9",color:"#2b6cb0"},refactor:{zh:"\u91CD\u6784",color:"#553c9a"},housekeeping:{zh:"\u7EF4\u62A4",color:"#7b5e1a"},media:{zh:"\u56FE\u7247",color:"#7b4d1a"},home:{zh:"\u9996\u9875",color:"#1a5276"},docs:{zh:"\u6587\u6863",color:"#285e4b"},other:{zh:"\u5176\u4ED6",color:"#4a5568"}};U=500});b();var S=50,W={async init(e){e.registerSpecialPage({id:"Special:SemanticHistory",async render(t,n){await D(t,n)}}),document.addEventListener("wiki:historyRendered",()=>{Y(e)})}},$=null;async function q(e){if($)return $;let t=`?v=${Math.floor(Date.now()/6e4)}`,n=await fetch("recent.lite.jsonl"+t);if(!n.ok)throw new Error("recent.lite.jsonl \u52A0\u8F7D\u5931\u8D25");let a=(await n.text()).trim().split(`
`).filter(Boolean).map(o=>JSON.parse(o));return $=_(a.reverse(),e.registry.pages),$}async function D(e,t){let n=r=>e.t?.(r)??r;T(e,n("sp_sem_hist"),n("loading"));let s;try{s=await q(e)}catch(r){T(e,n("sp_sem_hist"),`<p class="error">${n("error")}\uFF1A${r.message}</p>`);return}let a=t||new URLSearchParams,o=a.get("type")||"",l=a.get("author")||"",p=a.get("changeType")||"",u=a.get("since")||"",m=a.get("until")||"",c=a.get("magnitude")||"",h=parseInt(a.get("page")||"1",10),i=s;o&&(i=i.filter(r=>r.pageType===o)),l&&(i=i.filter(r=>r.author===l)),p&&(i=i.filter(r=>r.changeType===p)),c&&(i=i.filter(r=>r.magnitude===c)),u&&(i=i.filter(r=>r.timestamp>=u)),m&&(i=i.filter(r=>r.timestamp<=m+"T23:59:59"));let f=i.length,y=Math.max(1,Math.ceil(f/S)),j=i.slice((h-1)*S,h*S),C=[...new Set(s.map(r=>r.pageType).filter(Boolean))].sort(),H=[...new Set(s.map(r=>r.author).filter(Boolean))].sort(),k=Object.keys(d),w=n("sp_sem_hist"),B=`
    <h1>${w} <small style="font-size:.6em;font-weight:normal">Special:SemanticHistory</small></h1>
    ${N(s,i,n)}
    ${F(o,l,p,u,m,c,C,H,k,n)}
    <p style="color:#666;margin:.5em 0">${f} \u6761\u4FEE\u8BA2${f!==s.length?`\uFF08\u5171 ${s.length} \u6761\uFF09`:""}</p>
    ${G(j,n,e.lang)}
    ${O(h,y,a,n)}`;T(e,w,B),document.querySelector(".sh-filter")?.addEventListener("submit",r=>{r.preventDefault();let I=new FormData(r.target),z=new URLSearchParams(I).toString();location.hash=encodeURIComponent("Special:SemanticHistory")+(z?"?"+z:"")})}function N(e,t,n){let s=new Set(t.map(l=>l.page)).size,a=new Set(t.map(l=>l.author)).size,o=t.filter(l=>l.magnitude==="major").length;return`<div class="sh-stats">
    <span>\u{1F4C4} ${t.length}</span>
    <span>\u{1F4D1} ${s}</span>
    <span>\u270D\uFE0F ${a}</span>
    <span>\u2B06\uFE0F ${o} ${n("sh_major").toLowerCase()}</span>
  </div>`}function F(e,t,n,s,a,o,l,p,u,m){let c=(h,i,f)=>`<option value="${g(h)}"${h===f?" selected":""}>${g(i)}</option>`;return`<form class="sh-filter">
    <select name="type">
      <option value="">${m("sh_all_types")}</option>
      ${l.map(h=>c(h,h,e)).join("")}
    </select>
    <select name="author">
      <option value="">${m("sh_all_authors")}</option>
      ${p.map(h=>c(h,h,t)).join("")}
    </select>
    <select name="changeType">
      <option value="">${m("sh_all_changes")}</option>
      ${u.map(h=>c(h,d[h].zh,n)).join("")}
    </select>
    <select name="magnitude">
      <option value="">${m("sh_any_scale")}</option>
      ${c("major",m("sh_major"),o)}
      ${c("minor",m("sh_minor"),o)}
    </select>
    <input type="date" name="since" value="${g(s)}" title="\u8D77\u59CB\u65E5\u671F">
    <input type="date" name="until" value="${g(a)}" title="\u622A\u6B62\u65E5\u671F">
    <button type="submit">${m("sh_filter")}</button>
    <a href="#${encodeURIComponent("Special:SemanticHistory")}" class="sh-reset">${m("sh_reset")}</a>
  </form>`}function G(e,t,n){if(!e.length)return`<p>${t("sh_no_results")}</p>`;let s=e.map(a=>{let o=d[a.changeType]||d.other,l=n==="en"&&o.en||o.zh,p=`<span class="sh-badge" style="background:${o.color}">${l}</span>`,u=a.magnitude==="major"?`<span class="sh-badge sh-badge-major">${t("sh_major")}</span>`:"",m=a.sizeDelta>=0?`+${a.sizeDelta}`:`${a.sizeDelta}`,c=a.sizeDelta>=0?"sh-delta-pos":"sh-delta-neg",h=a.timestamp.slice(0,16).replace("T"," "),i=`#${encodeURIComponent(a.page)}`,f=`#?history=${encodeURIComponent(a.page)}`,y=a.pageType?`<span class="sh-type">${g(a.pageType)}</span>`:"";return`<tr>
      <td><a href="${i}">${g(a.pageLabel)}</a>${y}</td>
      <td><div class="sh-badges">${p}${u}</div></td>
      <td>${g(a.author)}</td>
      <td class="${c}">${m}</td>
      <td class="sh-summary">${g(a.summary)}</td>
      <td><a href="${f}">${h}</a></td>
    </tr>`}).join("");return`<table class="wikitable sh-table">
    <thead><tr>
      <th>${t("sh_col_page")}</th><th>${t("sh_col_change")}</th><th>${t("rc_col_author")}</th><th>${t("sh_col_delta")}</th><th>${t("rc_col_summary")}</th><th>${t("rc_col_time")}</th>
    </tr></thead>
    <tbody>${s}</tbody>
  </table>`}function O(e,t,n,s){if(t<=1)return"";let a=encodeURIComponent("Special:SemanticHistory"),o=new URLSearchParams(n),l=c=>(o.set("page",c),c===e?`<span class="pager-current">${c}</span>`:`<a class="pager-link" href="#${a}?${o}">${c}</a>`),p=[];e>1&&(o.set("page",e-1),p.push(`<a class="pager-link" href="#${a}?${o}">${s("sh_prev_page")}</a>`));let u=Math.max(1,e-2),m=Math.min(t,e+2);for(let c=u;c<=m;c++)p.push(l(c));return e<t&&(o.set("page",e+1),p.push(`<a class="pager-link" href="#${a}?${o}">${s("sh_next_page")}</a>`)),`<div class="pager">${p.join(" ")}</div>`}function Y(e){let t=document.querySelector(".recent-changes");t&&t.querySelectorAll("tr[data-rev]").forEach(n=>{let s=n.dataset.summary||"",{parseChangeType:a}=Promise.resolve().then(()=>(b(),L)),o=a(s),l=d[o]||d.other,p=document.createElement("span");p.className="sh-badge",p.style.background=l.color,p.textContent=l.zh;let u=n.querySelector("td.summary, td:nth-child(3)");u&&u.prepend(p)})}function T(e,t,n){document.body.classList.remove("is-home"),document.getElementById("article").innerHTML=n;let s=document.getElementById("infobox");s&&(s.innerHTML="",s.hidden=!0),document.getElementById("crumb").textContent="Special / "+t,document.title=t+" \xB7 "+e.siteName,document.getElementById("src-info").innerHTML="",document.getElementById("broken-info").textContent="",window.scrollTo(0,0)}function g(e){return String(e??"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}export{W as default};
