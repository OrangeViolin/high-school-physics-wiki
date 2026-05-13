var I=Object.defineProperty;var P=(e,n)=>()=>(e&&(n=e(e=0)),n);var A=(e,n)=>{for(var t in n)I(e,t,{get:n[t],enumerable:!0})};var v={};A(v,{CHANGE_TYPE_LABELS:()=>u,enrichAll:()=>y,enrichEntry:()=>E,parseChangeType:()=>w,parseMagnitude:()=>z});function w(e=""){for(let{type:n,re:t}of R)if(t.test(e))return n;return"other"}function z(e,n){return Math.abs((n||0)-(e||0))>=M?"major":"minor"}function E(e,n){let t=n[e.page]||{},a=(e.size||0)-(e.size_before||0);return{...e,pageType:t.type||"",pageLabel:t.label||e.page,changeType:w(e.summary),magnitude:z(e.size_before,e.size),sizeDelta:a,tag:(e.summary||"").split(/[：:\s]/)[0]||""}}function y(e,n){return e.map(t=>E(t,n))}var R,u,M,$=P(()=>{R=[{type:"new",re:/^(新增|add)[：:]/i},{type:"fix",re:/^(fix|FIX\d*|修复|bug)[：:\s]/i},{type:"content",re:/^(enrich|wikify|wikify-|章节链接|添加|content|feat)[：:\s]/i},{type:"refactor",re:/^(refactor|重构)[：:\s]/i},{type:"housekeeping",re:/^(HKP\d*|WKP\d*|chore|butler|task)[：:\s]/i},{type:"media",re:/^(图片|media|image|添加首页配图)[：:\s]/i},{type:"home",re:/^(首页|home)[：:\s]/i},{type:"docs",re:/^(docs?|文档)[：:\s]/i}],u={new:{zh:"\u65B0\u589E",color:"#276749"},fix:{zh:"\u4FEE\u590D",color:"#9b2c2c"},content:{zh:"\u5185\u5BB9",color:"#2b6cb0"},refactor:{zh:"\u91CD\u6784",color:"#553c9a"},housekeeping:{zh:"\u7EF4\u62A4",color:"#7b5e1a"},media:{zh:"\u56FE\u7247",color:"#7b4d1a"},home:{zh:"\u9996\u9875",color:"#1a5276"},docs:{zh:"\u6587\u6863",color:"#285e4b"},other:{zh:"\u5176\u4ED6",color:"#4a5568"}};M=500});$();var b=50,J={async init(e){e.registerSpecialPage({id:"Special:SemanticHistory",async render(n,t){await U(n,t)}}),document.addEventListener("wiki:historyRendered",()=>{G(e)})}},f=null;async function _(e){if(f)return f;let n=`?v=${Math.floor(Date.now()/6e4)}`,t=await fetch("recent.lite.jsonl"+n);if(!t.ok)throw new Error("recent.lite.jsonl \u52A0\u8F7D\u5931\u8D25");let o=(await t.text()).trim().split(`
`).filter(Boolean).map(s=>JSON.parse(s));return f=y(o.reverse(),e.registry.pages),f}async function U(e,n){S(e,"\u8BED\u4E49\u5386\u53F2","\u8F7D\u5165\u4E2D\u2026");let t;try{t=await _(e)}catch(c){S(e,"\u8BED\u4E49\u5386\u53F2",`<p class="error">\u6570\u636E\u52A0\u8F7D\u5931\u8D25\uFF1A${c.message}</p>`);return}let a=n||new URLSearchParams,o=a.get("type")||"",s=a.get("author")||"",p=a.get("changeType")||"",m=a.get("since")||"",h=a.get("until")||"",r=a.get("magnitude")||"",l=parseInt(a.get("page")||"1",10),i=t;o&&(i=i.filter(c=>c.pageType===o)),s&&(i=i.filter(c=>c.author===s)),p&&(i=i.filter(c=>c.changeType===p)),r&&(i=i.filter(c=>c.magnitude===r)),m&&(i=i.filter(c=>c.timestamp>=m)),h&&(i=i.filter(c=>c.timestamp<=h+"T23:59:59"));let g=i.length,x=Math.max(1,Math.ceil(g/b)),C=i.slice((l-1)*b,l*b),H=[...new Set(t.map(c=>c.pageType).filter(Boolean))].sort(),L=[...new Set(t.map(c=>c.author).filter(Boolean))].sort(),k=Object.keys(u),j=`
    <h1>\u8BED\u4E49\u5386\u53F2 <small style="font-size:.6em;font-weight:normal">Special:SemanticHistory</small></h1>
    ${q(t,i)}
    ${D(o,s,p,m,h,r,H,L,k)}
    <p style="color:#666;margin:.5em 0">${g} \u6761\u4FEE\u8BA2${g!==t.length?`\uFF08\u5171 ${t.length} \u6761\uFF09`:""}</p>
    ${N(C)}
    ${F(l,x,a)}`;S(e,"\u8BED\u4E49\u5386\u53F2",j),document.querySelector(".sh-filter")?.addEventListener("submit",c=>{c.preventDefault();let B=new FormData(c.target),T=new URLSearchParams(B).toString();location.hash=encodeURIComponent("Special:SemanticHistory")+(T?"?"+T:"")})}function q(e,n){let t=new Set(n.map(s=>s.page)).size,a=new Set(n.map(s=>s.author)).size,o=n.filter(s=>s.magnitude==="major").length;return`<div class="sh-stats">
    <span>\u{1F4C4} ${n.length} \u6B21\u4FEE\u8BA2</span>
    <span>\u{1F4D1} ${t} \u4E2A\u9875\u9762</span>
    <span>\u270D\uFE0F ${a} \u4F4D\u4F5C\u8005</span>
    <span>\u2B06\uFE0F ${o} \u6B21\u91CD\u5927\u53D8\u66F4</span>
  </div>`}function D(e,n,t,a,o,s,p,m,h){let r=(l,i,g)=>`<option value="${d(l)}"${l===g?" selected":""}>${d(i)}</option>`;return`<form class="sh-filter">
    <select name="type">
      <option value="">\u6240\u6709\u7C7B\u578B</option>
      ${p.map(l=>r(l,l,e)).join("")}
    </select>
    <select name="author">
      <option value="">\u6240\u6709\u4F5C\u8005</option>
      ${m.map(l=>r(l,l,n)).join("")}
    </select>
    <select name="changeType">
      <option value="">\u6240\u6709\u53D8\u66F4\u7C7B\u578B</option>
      ${h.map(l=>r(l,u[l].zh,t)).join("")}
    </select>
    <select name="magnitude">
      <option value="">\u4EFB\u610F\u89C4\u6A21</option>
      ${r("major","\u91CD\u5927",s)}
      ${r("minor","\u8F7B\u5FAE",s)}
    </select>
    <input type="date" name="since" value="${d(a)}" title="\u8D77\u59CB\u65E5\u671F">
    <input type="date" name="until" value="${d(o)}" title="\u622A\u6B62\u65E5\u671F">
    <button type="submit">\u8FC7\u6EE4</button>
    <a href="#${encodeURIComponent("Special:SemanticHistory")}" class="sh-reset">\u91CD\u7F6E</a>
  </form>`}function N(e){return e.length?`<table class="wikitable sh-table">
    <thead><tr>
      <th>\u9875\u9762</th><th>\u53D8\u66F4\u7C7B\u578B</th><th>\u4F5C\u8005</th><th>\u5927\u5C0F\u53D8\u5316</th><th>\u6458\u8981</th><th>\u65F6\u95F4</th>
    </tr></thead>
    <tbody>${e.map(t=>{let a=u[t.changeType]||u.other,o=`<span class="sh-badge" style="background:${a.color}">${a.zh}</span>`,s=t.magnitude==="major"?'<span class="sh-badge sh-badge-major">\u91CD\u5927</span>':"",p=t.sizeDelta>=0?`+${t.sizeDelta}`:`${t.sizeDelta}`,m=t.sizeDelta>=0?"sh-delta-pos":"sh-delta-neg",h=t.timestamp.slice(0,16).replace("T"," "),r=`#${encodeURIComponent(t.page)}`,l=`#?history=${encodeURIComponent(t.page)}`,i=t.pageType?`<span class="sh-type">${d(t.pageType)}</span>`:"";return`<tr>
      <td><a href="${r}">${d(t.pageLabel)}</a>${i}</td>
      <td><div class="sh-badges">${o}${s}</div></td>
      <td>${d(t.author)}</td>
      <td class="${m}">${p}</td>
      <td class="sh-summary">${d(t.summary)}</td>
      <td><a href="${l}">${h}</a></td>
    </tr>`}).join("")}</tbody>
  </table>`:"<p>\u65E0\u5339\u914D\u4FEE\u8BA2\u3002</p>"}function F(e,n,t){if(n<=1)return"";let a=encodeURIComponent("Special:SemanticHistory"),o=new URLSearchParams(t),s=r=>(o.set("page",r),r===e?`<span class="pager-current">${r}</span>`:`<a class="pager-link" href="#${a}?${o}">${r}</a>`),p=[];e>1&&(o.set("page",e-1),p.push(`<a class="pager-link" href="#${a}?${o}">\u2190 \u4E0A\u9875</a>`));let m=Math.max(1,e-2),h=Math.min(n,e+2);for(let r=m;r<=h;r++)p.push(s(r));return e<n&&(o.set("page",e+1),p.push(`<a class="pager-link" href="#${a}?${o}">\u4E0B\u9875 \u2192</a>`)),`<div class="pager">${p.join(" ")}</div>`}function G(e){let n=document.querySelector(".recent-changes");n&&n.querySelectorAll("tr[data-rev]").forEach(t=>{let a=t.dataset.summary||"",{parseChangeType:o}=Promise.resolve().then(()=>($(),v)),s=o(a),p=u[s]||u.other,m=document.createElement("span");m.className="sh-badge",m.style.background=p.color,m.textContent=p.zh;let h=t.querySelector("td.summary, td:nth-child(3)");h&&h.prepend(m)})}function S(e,n,t){document.body.classList.remove("is-home"),document.getElementById("article").innerHTML=t;let a=document.getElementById("infobox");a&&(a.innerHTML="",a.hidden=!0),document.getElementById("crumb").textContent="Special / "+n,document.title=n+" \xB7 "+e.siteName,document.getElementById("src-info").innerHTML="",document.getElementById("broken-info").textContent="",window.scrollTo(0,0)}function d(e){return String(e??"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}export{J as default};
