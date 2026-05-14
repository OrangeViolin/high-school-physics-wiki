var P=Object.defineProperty;var R=(e,t)=>()=>(e&&(t=e(e=0)),t);var A=(e,t)=>{for(var n in t)P(e,n,{get:t[n],enumerable:!0})};var C={};A(C,{CHANGE_TYPE_LABELS:()=>d,enrichAll:()=>_,enrichEntry:()=>x,parseChangeType:()=>E,parseMagnitude:()=>v});function E(e=""){for(let{type:t,re:n}of M)if(n.test(e))return t;return"other"}function v(e,t){return Math.abs((t||0)-(e||0))>=D?"major":"minor"}function x(e,t){let n=t[e.page]||{},s=(e.size||0)-(e.size_before||0);return{...e,pageType:n.type||"",pageLabel:n.label||e.page,changeType:E(e.summary),magnitude:v(e.size_before,e.size),sizeDelta:s,tag:(e.summary||"").split(/[：:\s]/)[0]||""}}function _(e,t){return e.map(n=>x(n,t))}var M,d,D,b=R(()=>{M=[{type:"new",re:/^(新增|add)[：:]/i},{type:"fix",re:/^(fix|FIX\d*|修复|bug)[：:\s]/i},{type:"content",re:/^(enrich|wikify|wikify-|章节链接|添加|content|feat)[：:\s]/i},{type:"refactor",re:/^(refactor|重构)[：:\s]/i},{type:"housekeeping",re:/^(HKP\d*|WKP\d*|chore|butler|task)[：:\s]/i},{type:"media",re:/^(图片|media|image|添加首页配图)[：:\s]/i},{type:"home",re:/^(首页|home)[：:\s]/i},{type:"docs",re:/^(docs?|文档)[：:\s]/i}],d={new:{zh:"\u65B0\u589E",en:"New",color:"#276749"},fix:{zh:"\u4FEE\u590D",en:"Fix",color:"#9b2c2c"},content:{zh:"\u5185\u5BB9",en:"Content",color:"#2b6cb0"},refactor:{zh:"\u91CD\u6784",en:"Refactor",color:"#553c9a"},housekeeping:{zh:"\u7EF4\u62A4",en:"Housekeeping",color:"#7b5e1a"},media:{zh:"\u56FE\u7247",en:"Media",color:"#7b4d1a"},home:{zh:"\u9996\u9875",en:"Home",color:"#1a5276"},docs:{zh:"\u6587\u6863",en:"Docs",color:"#285e4b"},other:{zh:"\u5176\u4ED6",en:"Other",color:"#4a5568"}};D=500});b();var S=50,W={async init(e){e.registerSpecialPage({id:"Special:SemanticHistory",async render(t,n){await q(t,n)}}),document.addEventListener("wiki:historyRendered",()=>{Y(e)})}},$=null;async function U(e){if($)return $;let t=`?v=${Math.floor(Date.now()/6e4)}`,n=await fetch("recent.lite.jsonl"+t);if(!n.ok)throw new Error("recent.lite.jsonl \u52A0\u8F7D\u5931\u8D25");let a=(await n.text()).trim().split(`
`).filter(Boolean).map(o=>JSON.parse(o));return $=_(a.reverse(),e.registry.pages),$}async function q(e,t){let n=r=>e.t?.(r)??r;z(e,n("sp_sem_hist"),n("loading"));let s;try{s=await U(e)}catch(r){z(e,n("sp_sem_hist"),`<p class="error">${n("error")}\uFF1A${r.message}</p>`);return}let a=t||new URLSearchParams,o=a.get("type")||"",c=a.get("author")||"",m=a.get("changeType")||"",u=a.get("since")||"",h=a.get("until")||"",i=a.get("magnitude")||"",l=parseInt(a.get("page")||"1",10),p=s;o&&(p=p.filter(r=>r.pageType===o)),c&&(p=p.filter(r=>r.author===c)),m&&(p=p.filter(r=>r.changeType===m)),i&&(p=p.filter(r=>r.magnitude===i)),u&&(p=p.filter(r=>r.timestamp>=u)),h&&(p=p.filter(r=>r.timestamp<=h+"T23:59:59"));let f=p.length,y=Math.max(1,Math.ceil(f/S)),H=p.slice((l-1)*S,l*S),L=[...new Set(s.map(r=>r.pageType).filter(Boolean))].sort(),j=[...new Set(s.map(r=>r.author).filter(Boolean))].sort(),k=Object.keys(d),w=n("sp_sem_hist"),B=`
    <h1>${w} <small style="font-size:.6em;font-weight:normal">Special:SemanticHistory</small></h1>
    ${N(s,p,n)}
    ${F(o,c,m,u,h,i,L,j,k,n)}
    <p style="color:#666;margin:.5em 0">${f} ${n("sh_revisions")}${f!==s.length?e.lang==="zh"?`\uFF08\u5171 ${s.length} \u6761\uFF09`:`(${s.length} total)`:""}</p>
    ${O(H,n,e.lang)}
    ${G(l,y,a,n)}`;z(e,w,B),document.querySelector(".sh-filter")?.addEventListener("submit",r=>{r.preventDefault();let I=new FormData(r.target),T=new URLSearchParams(I).toString();location.hash=encodeURIComponent("Special:SemanticHistory")+(T?"?"+T:"")})}function N(e,t,n){let s=new Set(t.map(c=>c.page)).size,a=new Set(t.map(c=>c.author)).size,o=t.filter(c=>c.magnitude==="major").length;return`<div class="sh-stats">
    <span>\u{1F4C4} ${t.length}</span>
    <span>\u{1F4D1} ${s}</span>
    <span>\u270D\uFE0F ${a}</span>
    <span>\u2B06\uFE0F ${o} ${n("sh_major").toLowerCase()}</span>
  </div>`}function F(e,t,n,s,a,o,c,m,u,h){let i=(l,p,f)=>`<option value="${g(l)}"${l===f?" selected":""}>${g(p)}</option>`;return`<form class="sh-filter">
    <select name="type">
      <option value="">${h("sh_all_types")}</option>
      ${c.map(l=>i(l,l,e)).join("")}
    </select>
    <select name="author">
      <option value="">${h("sh_all_authors")}</option>
      ${m.map(l=>i(l,l,t)).join("")}
    </select>
    <select name="changeType">
      <option value="">${h("sh_all_changes")}</option>
      ${u.map(l=>i(l,core.lang==="zh"?d[l].zh:d[l].en||d[l].zh,n)).join("")}
    </select>
    <select name="magnitude">
      <option value="">${h("sh_any_scale")}</option>
      ${i("major",h("sh_major"),o)}
      ${i("minor",h("sh_minor"),o)}
    </select>
    <input type="date" name="since" value="${g(s)}" title="${h("sh_date_since")}">
    <input type="date" name="until" value="${g(a)}" title="${h("sh_date_until")}">
    <button type="submit">${h("sh_filter")}</button>
    <a href="#${encodeURIComponent("Special:SemanticHistory")}" class="sh-reset">${h("sh_reset")}</a>
  </form>`}function O(e,t,n){if(!e.length)return`<p>${t("sh_no_results")}</p>`;let s=e.map(a=>{let o=d[a.changeType]||d.other,c=n==="zh"?o.zh:o.en||o.zh,m=`<span class="sh-badge" style="background:${o.color}">${c}</span>`,u=a.magnitude==="major"?`<span class="sh-badge sh-badge-major">${t("sh_major")}</span>`:"",h=a.sizeDelta>=0?`+${a.sizeDelta}`:`${a.sizeDelta}`,i=a.sizeDelta>=0?"sh-delta-pos":"sh-delta-neg",l=a.timestamp.slice(0,16).replace("T"," "),p=`#${encodeURIComponent(a.page)}`,f=`#?history=${encodeURIComponent(a.page)}`,y=a.pageType?`<span class="sh-type">${g(a.pageType)}</span>`:"";return`<tr>
      <td><a href="${p}">${g(a.pageLabel)}</a>${y}</td>
      <td><div class="sh-badges">${m}${u}</div></td>
      <td>${g(a.author)}</td>
      <td class="${i}">${h}</td>
      <td class="sh-summary">${g(a.summary)}</td>
      <td><a href="${f}">${l}</a></td>
    </tr>`}).join("");return`<table class="wikitable sh-table">
    <thead><tr>
      <th>${t("sh_col_page")}</th><th>${t("sh_col_change")}</th><th>${t("rc_col_author")}</th><th>${t("sh_col_delta")}</th><th>${t("rc_col_summary")}</th><th>${t("rc_col_time")}</th>
    </tr></thead>
    <tbody>${s}</tbody>
  </table>`}function G(e,t,n,s){if(t<=1)return"";let a=encodeURIComponent("Special:SemanticHistory"),o=new URLSearchParams(n),c=i=>(o.set("page",i),i===e?`<span class="pager-current">${i}</span>`:`<a class="pager-link" href="#${a}?${o}">${i}</a>`),m=[];e>1&&(o.set("page",e-1),m.push(`<a class="pager-link" href="#${a}?${o}">${s("sh_prev_page")}</a>`));let u=Math.max(1,e-2),h=Math.min(t,e+2);for(let i=u;i<=h;i++)m.push(c(i));return e<t&&(o.set("page",e+1),m.push(`<a class="pager-link" href="#${a}?${o}">${s("sh_next_page")}</a>`)),`<div class="pager">${m.join(" ")}</div>`}function Y(e){let t=document.querySelector(".recent-changes");t&&t.querySelectorAll("tr[data-rev]").forEach(n=>{let s=n.dataset.summary||"",{parseChangeType:a}=Promise.resolve().then(()=>(b(),C)),o=a(s),c=d[o]||d.other,m=document.createElement("span");m.className="sh-badge",m.style.background=c.color,m.textContent=e.lang==="zh"?c.zh:c.en||c.zh;let u=n.querySelector("td.summary, td:nth-child(3)");u&&u.prepend(m)})}function z(e,t,n){document.body.classList.remove("is-home"),document.getElementById("article").innerHTML=n;let s=document.getElementById("infobox");s&&(s.innerHTML="",s.hidden=!0),document.getElementById("crumb").textContent="Special / "+t,document.title=t+" \xB7 "+e.siteName,document.getElementById("src-info").innerHTML="",document.getElementById("broken-info").textContent="",window.scrollTo(0,0)}function g(e){return String(e??"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}export{W as default};
