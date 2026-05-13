function k(n,e){if(!n)return null;if(n in e.pages)return[n,e.pages[n]];if(n in e.alias_index){let t=e.alias_index[n];return[t,e.pages[t]]}if(n.includes("/")){let t=n.split("/",2)[1];if(t in e.pages)return[t,e.pages[t]];if(t in e.alias_index){let i=e.alias_index[t];return[i,e.pages[i]]}}return null}var v="semantic-block",_="\uE002",x="\uE003",m=new Map,g=[["canonical_name","\u89C4\u8303\u540D"],["type","\u7C7B\u578B"],["birth_ce","\u751F"],["death_ce","\u5352"],["native","\u7C4D\u8D2F"],["title","\u5C01\u53F7"],["office","\u5B98\u804C"],["date","\u65F6\u95F4"],["end_date","\u7EC8\u6B62"],["location","\u5730\u70B9"],["participants","\u53C2\u4E0E\u65B9"],["result","\u7ED3\u679C"],["modern_name","\u4ECA\u5730\u540D"],["region","\u6240\u5C5E"],["tags","\u6807\u7B7E"],["aliases","\u522B\u540D"],["note","\u5907\u6CE8"]],$=new Set([...g.map(([n])=>n),"label"]),y=new Set(["id","featured","auto_generated","path","total_refs","total_chapters","quality_score","lifespan","revision_count"]),B=new Set(["birth_ce","death_ce","date","end_date"]),A={person:"\u4EBA\u7269",place:"\u5730\u540D",state:"\u90A6\u56FD",official:"\u5B98\u804C",identity:"\u8EAB\u4EFD",dynasty:"\u671D\u4EE3",event:"\u4E8B\u4EF6",chapter:"\u7AE0\u8282",topic:"\u4E3B\u9898",meta:"\u5143\u9875"};function c(n){return String(n).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}function h(n,e){return e==null?"":Array.isArray(e)?e.map(String).join(" \xB7 "):typeof e=="boolean"?e?"\u662F":"\u5426":n==="type"?A[e]||String(e):B.has(n)&&typeof e=="number"&&e<0?`\u524D ${-e}`:String(e)}function j(n){let e={};for(let t of n.split(`
`)){if(/^\s/.test(t))continue;let i=t.indexOf(":");if(i<1)continue;let o=t.slice(0,i).trim();if(!o||o.startsWith("#"))continue;let s=t.slice(i+1).trim();if(s)if(s.startsWith("[")&&s.endsWith("]"))e[o]=s.slice(1,-1).split(",").map(r=>r.trim()).filter(Boolean);else if(s.startsWith("{")&&s.endsWith("}")){let r=s.slice(1,-1),a={};for(let f of r.split(",")){let l=f.indexOf(":");l>0&&(a[f.slice(0,l).trim()]=f.slice(l+1).trim())}e[o]=a}else if(s[0]==='"'&&s.endsWith('"')||s[0]==="'"&&s.endsWith("'"))e[o]=s.slice(1,-1);else if(s==="true")e[o]=!0;else if(s==="false")e[o]=!1;else{let r=Number(s);e[o]=isNaN(r)?s:r}}return e}function T(n){let e={},t=/(\w+)=("(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|\S+)/g,i;for(;(i=t.exec(n))!==null;){let o=i[2];o.length>=2&&(o[0]==='"'||o[0]==="'")&&o[o.length-1]===o[0]&&(o=o.slice(1,-1)),e[i[1]]=o}return e}function P(n){let e=/^>[ \t]*\*\*参见[^\n]*(?:\n>[^\n]*)*/gm;return n.replace(e,t=>{let i=t.split(`
`).map(s=>s.replace(/^>[ \t]*/,""));i[0]=i[0].replace(/^\*\*参见[^*]*\*\*\s*[：:]?\s*/,"");let o=i.filter(s=>s.trim()).join(`
`).trim();return o?`::: seealso
${o}
:::
`:""})}function C(n){let e=[],t=/^:::[ \t]+(\w+)([^\n]*)\n([\s\S]*?)^:::[ \t]*$/gm;return{newBody:n.replace(t,(o,s,r,a)=>{let f={...j(a),...T(r||"")},l=e.length;return e.push({idx:l,blockType:s.toLowerCase(),meta:f,rawContent:a}),`${_}${String.fromCharCode(57600+l)}${x}`}),blocks:e}}function M(n,e){let t=/\[\[([^\[\]|]+?)(?:\|([^\[\]]+?))?\]\]/g,i=(n||"").trim().split(`
`).filter(r=>r.trim());function o(r){let a="",f=0,l;for(t.lastIndex=0;(l=t.exec(r))!==null;){a+=c(r.slice(f,l.index));let p=l[1].trim(),u=l[2]?l[2].trim():p,b=e(p);if(!b)a+=`<a class="wikilink broken" href="#${encodeURIComponent(p)}">${c(u)}</a>`;else{let[d]=b;a+=`<a class="wikilink resolved" href="#${encodeURIComponent(d)}">${c(u)}</a>`}f=l.index+l[0].length}return a+=c(r.slice(f)),a}return i.length===1?`<p class="seealso-block"><span class="seealso-label">\u{1F4D6} \u8BE6\u7EC6\u53C2\u89C1</span>${o(i[0])}</p>`:`<div class="seealso-block"><p class="seealso-label">\u{1F4D6} \u8BE6\u7EC6\u53C2\u89C1</p><ul>${i.map(r=>`<li>${o(r.trim())}</li>`).join("")}</ul></div>`}function N(n,e){let t=n.rawContent.trim();if(!t)return"";let i=n.meta.pn,o=n.meta.caption||"",s=i?` id="pn-${c(i)}"`:"",r=i?`<span class="pn-label">[${c(i)}]</span>`:"",a=o?`<figcaption>${c(o)}</figcaption>`:"",f=e.md.render(t).trim();return`<figure class="wiki-table"${s}>${r}${f}${a}</figure>`}function R(n,e){let t=n.rawContent.trim().split(`
`).map(p=>p.trim()).filter(Boolean);if(!t.length)return"";let i=t[0],o=n.meta.caption||t.slice(1).join(" ").trim(),s=e.md.render(i).trim();s=s.replace(/^<p>([\s\S]*)<\/p>$/,"$1");let r=o?`<figcaption>${c(o)}</figcaption>`:"",a=n.meta.pn,f=a?` id="pn-${c(a)}"`:"",l=a?`<span class="pn-label">[${c(a)}]</span>`:"";return`<figure class="wiki-figure"${f}>${l}${s}${r}</figure>`}function D(n){let e=n.label||"",t=[];for(let[o,s]of g){if(o==="label"||!(o in n)||o==="canonical_name"&&n.canonical_name===e)continue;let r=h(o,n[o]);r&&t.push(`<tr><th>${c(s)}</th><td>${c(r)}</td></tr>`)}for(let[o,s]of Object.entries(n)){if($.has(o)||y.has(o))continue;let r=h(o,s);r&&t.push(`<tr><th>${c(o)}</th><td>${c(r)}</td></tr>`)}return!t.length&&!e?"":`<aside class="infobox inline">${e?`<h2>${c(e)}</h2>`:""}<table>${t.join("")}</table></aside>`}var H=new Set(["canonical_name","aliases","type","birth_ce","death_ce","tags","label"]);function O(n){let e=[];for(let[t,i]of g){if(H.has(t)||!(t in n))continue;let o=h(t,n[t]);o&&e.push(`<tr><th>${c(i)}</th><td>${c(o)}</td></tr>`)}for(let[t,i]of Object.entries(n)){if($.has(t)||y.has(t))continue;let o=h(t,i);o&&e.push(`<tr><th>${c(t)}</th><td>${c(o)}</td></tr>`)}return e}var F=`
aside.infobox.inline {
  float: right;
  clear: right;
  margin: 0 0 1.2em 1.5em;
  width: 240px;
  font-size: .88em;
  background: var(--bg-box, #f0ece0);
  border: 1px solid var(--border, #d8d2bf);
  border-radius: 4px;
  padding: 1em;
  align-self: start;
}
aside.infobox.inline h2 {
  font-size: 1em;
  margin: 0 0 .5em;
  padding-bottom: .25em;
  border-bottom: 1px solid var(--border, #d8d2bf);
  color: var(--accent, #7a1f1f);
  display: flex;
  justify-content: space-between;
  align-items: baseline;
}
aside.infobox.inline table { width: 100%; border: none; margin: 0; }
aside.infobox.inline th, aside.infobox.inline td {
  border: none;
  padding: .2em .3em;
  vertical-align: top;
  background: transparent;
  font-size: .95em;
}
aside.infobox.inline th { color: var(--fg-muted, #666); font-weight: 500; width: 4em; }
aside.infobox.inline.collapsed table { display: none; }
.infobox-toggle {
  background: none; border: none; cursor: pointer;
  font-size: .75em; color: var(--fg-muted, #666);
  padding: 0; line-height: 1;
}
.infobox-toggle:hover { color: var(--accent, #7a1f1f); }
.sb-meta-section {
  margin-top: .6em;
  padding-top: .5em;
  border-top: 1px solid var(--border, #d8d2bf);
}
.sb-meta-section table { width: 100%; border: none; margin: 0; }
.sb-meta-section th, .sb-meta-section td {
  border: none;
  padding: .15em .25em;
  vertical-align: top;
  background: transparent;
  font-size: .93em;
}
.sb-meta-section th { color: var(--fg-muted, #888); font-weight: 400; width: 5em; white-space: nowrap; }
.sb-meta-section td { word-break: break-all; }
`;function Y(){if(document.getElementById("semantic-block-style"))return;let n=document.createElement("style");n.id="semantic-block-style",n.textContent=F,document.head.appendChild(n)}var S={pn:"\u539F\u6587\u4F4D\u7F6E",event_type:"\u4E8B\u4EF6\u7C7B\u578B",location:"\u5730\u70B9",chapter:"\u6765\u6E90\u7AE0\u8282",paragraph_refs:"\u6BB5\u843D\u5F15\u7528"};function U(n,e){return n==="chapter"?(Array.isArray(e)?e:String(e).split(/[\s,，]+/).filter(Boolean)).map(i=>`<a href="#${encodeURIComponent(i)}">${c(i)}</a>`).join(" \xB7 "):n==="pn"?String(e).trim().replace(/\(/g,"\uFF08").replace(/\)/g,"\uFF09"):Array.isArray(e)?c(e.join(" \xB7 ")):c(String(e))}function W(n,e){let t=n.filter(o=>o.blockType==="meta");if(!t.length)return;let i=document.getElementById("infobox");if(i){i.querySelectorAll(".sb-meta-section").forEach(o=>o.remove());for(let o of t){let s=[];for(let[f,l]of Object.entries(o.meta)){let p=S[f]||f,u=U(f,l);u&&s.push(`<tr><th>${c(p)}</th><td>${u}</td></tr>`)}if(!s.length)continue;let r=document.createElement("div");r.className="sb-meta-section";let a=`<table>${s.join("")}</table>`;e?.pnCitation&&(a=e.pnCitation.expand(a)),r.innerHTML=a,i.appendChild(r)}i.removeAttribute("hidden")}}function q(){document.querySelectorAll("aside.infobox.inline:not([data-sb-init])").forEach(n=>{n.setAttribute("data-sb-init","1");let e=n.querySelector("h2");e||(e=document.createElement("h2"),n.prepend(e));let t=document.createElement("button");t.className="infobox-toggle",t.textContent="\u25B2",t.setAttribute("aria-label","\u6298\u53E0"),e.appendChild(t),t.addEventListener("click",()=>{let i=n.classList.toggle("collapsed");t.textContent=i?"\u25BC":"\u25B2",t.setAttribute("aria-label",i?"\u5C55\u5F00":"\u6298\u53E0")})})}var V={name:v,version:"1.1.1",description:"\u8BED\u4E49\u5757\uFF1A::: infobox \u548C ::: meta \u89E3\u6790\u6E32\u67D3\uFF1B\u66B4\u9732 core.semanticBlock \u4F9B\u5176\u4ED6\u63D2\u4EF6\u8BFB\u53D6",async init(n,e={}){e.INFOBOX_FIELD_MAP&&(g=e.INFOBOX_FIELD_MAP,$=new Set([...g.map(([t])=>t),"label"])),e.TYPE_VALUE_MAP&&(A=e.TYPE_VALUE_MAP),e.META_FIELD_LABELS&&(S=e.META_FIELD_LABELS),Y(),n.hooks.onBeforeRender.add(async(t,i)=>{t=P(t);let o=i?.pid??"__last__",{newBody:s,blocks:r}=C(t);return m.set(o,r),m.set("__last__",r),console.log(`[sb] onBeforeRender pid=${o} blocks=${r.length} types=${r.map(a=>a.blockType).join(",")}`),s}),n.hooks.onAfterRender.add(async(t,i)=>{let o=i?.pid??"__last__",s=m.get(o)||m.get("__last__")||[];if(!s.length)return t;let r=0,a=new RegExp(`<p>[\\s\\S]*?${_}([\\s\\S])${x}[\\s\\S]*?<\\/p>`,"g"),f=t.replace(a,(l,p)=>{let u=p.charCodeAt(0)-57600;if(u<0||u>=s.length)return"";let b=s[u];if(!b)return"";let{blockType:d,meta:E}=b;if(d==="infobox")return r++,r===1?"":D(E);if(d==="meta")return"";if(d==="query")return l;if(d==="image")return R(b,n);if(d==="table")return N(b,n);if(d==="seealso"){let I=L=>k(L,n.registry);return M(b.rawContent,I)}let w=JSON.stringify({type:d,...E}).replace(/'/g,"&#39;");return`<div class="semantic-block" data-block-type="${c(d)}" data-meta='${w}' hidden></div>`});return setTimeout(()=>{q(),W(s,n)},0),f}),n.hooks.onInfobox.add(async(t,i)=>{let o=i?.id??"__last__",r=(m.get(o)||m.get("__last__")||[]).find(a=>a.blockType==="infobox");if(r){let a=O(r.meta);if(a.length){let f=-1;for(let l=0;l<t.length;l++)if(t[l].includes(">\u5352<")){f=l+1;break}f>=0?t.splice(f,0,...a):t.push(...a)}}return t}),n.semanticBlock={getBlocks:t=>m.get(t)||m.get("__last__")||[],getCacheDebug:()=>{let t={};for(let[i,o]of m)t[i]=o.map(s=>`${s.blockType}#${s.idx}`);return t},PH_OPEN:_,PH_CLOSE:x}}};export{x as PH_CLOSE,_ as PH_OPEN,V as default,C as extractBlocks,j as parseYaml};
