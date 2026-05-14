function E(n,t){if(!n)return null;if(n in t.pages)return[n,t.pages[n]];if(n in t.alias_index){let e=t.alias_index[n];return[e,t.pages[e]]}if(n.includes("/")){let e=n.split("/",2)[1];if(e in t.pages)return[e,t.pages[e]];if(e in t.alias_index){let i=t.alias_index[e];return[i,t.pages[i]]}}return null}var v="semantic-block",x="\uE002",$="\uE003",m=new Map,g=[["canonical_name","\u89C4\u8303\u540D"],["type","\u7C7B\u578B"],["birth_ce","\u751F"],["death_ce","\u5352"],["native","\u7C4D\u8D2F"],["title","\u5C01\u53F7"],["office","\u5B98\u804C"],["date","\u65F6\u95F4"],["end_date","\u7EC8\u6B62"],["location","\u5730\u70B9"],["participants","\u53C2\u4E0E\u65B9"],["result","\u7ED3\u679C"],["modern_name","\u4ECA\u5730\u540D"],["region","\u6240\u5C5E"],["tags","\u6807\u7B7E"],["aliases","\u522B\u540D"],["note","\u5907\u6CE8"]],w=new Set([...g.map(([n])=>n),"label"]),k=new Set(["id","featured","auto_generated","path","total_refs","total_chapters","quality_score","lifespan","revision_count"]),B=new Set(["birth_ce","death_ce","date","end_date"]),y={person:"\u4EBA\u7269",place:"\u5730\u540D",state:"\u90A6\u56FD",official:"\u5B98\u804C",identity:"\u8EAB\u4EFD",dynasty:"\u671D\u4EE3",event:"\u4E8B\u4EF6",chapter:"\u7AE0\u8282",topic:"\u4E3B\u9898",meta:"\u5143\u9875"};function c(n){return String(n).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}function _(n,t){return t==null?"":Array.isArray(t)?t.map(String).join(" \xB7 "):typeof t=="boolean"?t?window._sbLang==="en"?"Yes":"\u662F":window._sbLang==="en"?"No":"\u5426":n==="type"?y[t]||String(t):B.has(n)&&typeof t=="number"&&t<0?`\u524D ${-t}`:String(t)}function T(n){let t={};for(let e of n.split(`
`)){if(/^\s/.test(e))continue;let i=e.indexOf(":");if(i<1)continue;let o=e.slice(0,i).trim();if(!o||o.startsWith("#"))continue;let s=e.slice(i+1).trim();if(s)if(s.startsWith("[")&&s.endsWith("]"))t[o]=s.slice(1,-1).split(",").map(r=>r.trim()).filter(Boolean);else if(s.startsWith("{")&&s.endsWith("}")){let r=s.slice(1,-1),a={};for(let l of r.split(",")){let d=l.indexOf(":");d>0&&(a[l.slice(0,d).trim()]=l.slice(d+1).trim())}t[o]=a}else if(s[0]==='"'&&s.endsWith('"')||s[0]==="'"&&s.endsWith("'"))t[o]=s.slice(1,-1);else if(s==="true")t[o]=!0;else if(s==="false")t[o]=!1;else{let r=Number(s);t[o]=isNaN(r)?s:r}}return t}function j(n){let t={},e=/(\w+)=("(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|\S+)/g,i;for(;(i=e.exec(n))!==null;){let o=i[2];o.length>=2&&(o[0]==='"'||o[0]==="'")&&o[o.length-1]===o[0]&&(o=o.slice(1,-1)),t[i[1]]=o}return t}function P(n){let t=/^>[ \t]*\*\*参见[^\n]*(?:\n>[^\n]*)*/gm;return n.replace(t,e=>{let i=e.split(`
`).map(s=>s.replace(/^>[ \t]*/,""));i[0]=i[0].replace(/^\*\*参见[^*]*\*\*\s*[：:]?\s*/,"");let o=i.filter(s=>s.trim()).join(`
`).trim();return o?`::: seealso
${o}
:::
`:""})}function C(n){let t=[],e=/^:::[ \t]+(\w+)([^\n]*)\n([\s\S]*?)^:::[ \t]*$/gm;return{newBody:n.replace(e,(o,s,r,a)=>{let l={...T(a),...j(r||"")},d=t.length;return t.push({idx:d,blockType:s.toLowerCase(),meta:l,rawContent:a}),`${x}${String.fromCharCode(57600+d)}${$}`}),blocks:t}}function N(n,t){let e=/\[\[([^\[\]|]+?)(?:\|([^\[\]]+?))?\]\]/g,i=(n||"").trim().split(`
`).filter(a=>a.trim());function o(a){let l="",d=0,f;for(e.lastIndex=0;(f=e.exec(a))!==null;){l+=c(a.slice(d,f.index));let u=f[1].trim(),b=f[2]?f[2].trim():u,p=t(u);if(!p)l+=`<a class="wikilink broken" href="#${encodeURIComponent(u)}">${c(b)}</a>`;else{let[h]=p;l+=`<a class="wikilink resolved" href="#${encodeURIComponent(h)}">${c(b)}</a>`}d=f.index+f[0].length}return l+=c(a.slice(d)),l}let s=window._sbT?.("seealso_see")??"\u{1F4D6} \u8BE6\u7EC6\u53C2\u89C1";if(i.length===1)return`<p class="seealso-block"><span class="seealso-label">${s}</span>${o(i[0])}</p>`;let r=i.map(a=>`<li>${o(a.trim())}</li>`).join("");return`<div class="seealso-block"><p class="seealso-label">${s}</p><ul>${r}</ul></div>`}function M(n,t){let e=n.rawContent.trim();if(!e)return"";let i=n.meta.pn,o=n.meta.caption||"",s=i?` id="pn-${c(i)}"`:"",r=i?`<span class="pn-label">[${c(i)}]</span>`:"",a=o?`<figcaption>${c(o)}</figcaption>`:"",l=t.md.render(e).trim();return`<figure class="wiki-table"${s}>${r}${l}${a}</figure>`}function R(n,t){let e=n.rawContent.trim().split(`
`).map(f=>f.trim()).filter(Boolean);if(!e.length)return"";let i=e[0],o=n.meta.caption||e.slice(1).join(" ").trim(),s=t.md.render(i).trim();s=s.replace(/^<p>([\s\S]*)<\/p>$/,"$1");let r=o?`<figcaption>${c(o)}</figcaption>`:"",a=n.meta.pn,l=a?` id="pn-${c(a)}"`:"",d=a?`<span class="pn-label">[${c(a)}]</span>`:"";return`<figure class="wiki-figure"${l}>${d}${s}${r}</figure>`}function D(n){let t=n.label||"",e=[];for(let[o,s]of g){if(o==="label"||!(o in n)||o==="canonical_name"&&n.canonical_name===t)continue;let r=_(o,n[o]);r&&e.push(`<tr><th>${c(s)}</th><td>${c(r)}</td></tr>`)}for(let[o,s]of Object.entries(n)){if(w.has(o)||k.has(o))continue;let r=_(o,s);r&&e.push(`<tr><th>${c(o)}</th><td>${c(r)}</td></tr>`)}return!e.length&&!t?"":`<aside class="infobox inline">${t?`<h2>${c(t)}</h2>`:""}<table>${e.join("")}</table></aside>`}var H=new Set(["canonical_name","aliases","type","birth_ce","death_ce","tags","label"]);function O(n){let t=[];for(let[e,i]of g){if(H.has(e)||!(e in n))continue;let o=_(e,n[e]);o&&t.push(`<tr><th>${c(i)}</th><td>${c(o)}</td></tr>`)}for(let[e,i]of Object.entries(n)){if(w.has(e)||k.has(e))continue;let o=_(e,i);o&&t.push(`<tr><th>${c(e)}</th><td>${c(o)}</td></tr>`)}return t}var F=`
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
`;function Y(){if(document.getElementById("semantic-block-style"))return;let n=document.createElement("style");n.id="semantic-block-style",n.textContent=F,document.head.appendChild(n)}var A={pn:"\u539F\u6587\u4F4D\u7F6E",event_type:"\u4E8B\u4EF6\u7C7B\u578B",location:"\u5730\u70B9",chapter:"\u6765\u6E90\u7AE0\u8282",paragraph_refs:"\u6BB5\u843D\u5F15\u7528"};function U(n,t){return n==="chapter"?(Array.isArray(t)?t:String(t).split(/[\s,，]+/).filter(Boolean)).map(i=>`<a href="#${encodeURIComponent(i)}">${c(i)}</a>`).join(" \xB7 "):n==="pn"?String(t).trim().replace(/\(/g,"\uFF08").replace(/\)/g,"\uFF09"):Array.isArray(t)?c(t.join(" \xB7 ")):c(String(t))}function W(n,t){let e=n.filter(o=>o.blockType==="meta");if(!e.length)return;let i=document.getElementById("infobox");if(i){i.querySelectorAll(".sb-meta-section").forEach(o=>o.remove());for(let o of e){let s=[];for(let[l,d]of Object.entries(o.meta)){let f=A[l]||l,u=U(l,d);u&&s.push(`<tr><th>${c(f)}</th><td>${u}</td></tr>`)}if(!s.length)continue;let r=document.createElement("div");r.className="sb-meta-section";let a=`<table>${s.join("")}</table>`;t?.pnCitation&&(a=t.pnCitation.expand(a)),r.innerHTML=a,i.appendChild(r)}i.removeAttribute("hidden")}}function q(){document.querySelectorAll("aside.infobox.inline:not([data-sb-init])").forEach(n=>{n.setAttribute("data-sb-init","1");let t=n.querySelector("h2");t||(t=document.createElement("h2"),n.prepend(t));let e=document.createElement("button");e.className="infobox-toggle",e.textContent="\u25B2",e.setAttribute("aria-label",window._sbT?.("collapse")??"\u6298\u53E0"),t.appendChild(e),e.addEventListener("click",()=>{let i=n.classList.toggle("collapsed");e.textContent=i?"\u25BC":"\u25B2",e.setAttribute("aria-label",i?window._sbT?.("expand")??"\u5C55\u5F00":window._sbT?.("collapse")??"\u6298\u53E0")})})}var V={name:v,version:"1.1.1",description:"\u8BED\u4E49\u5757\uFF1A::: infobox \u548C ::: meta \u89E3\u6790\u6E32\u67D3\uFF1B\u66B4\u9732 core.semanticBlock \u4F9B\u5176\u4ED6\u63D2\u4EF6\u8BFB\u53D6",async init(n,t={}){window._sbT=e=>n.t?.(e)??e,window._sbLang=n.lang,t.INFOBOX_FIELD_MAP&&(g=t.INFOBOX_FIELD_MAP,w=new Set([...g.map(([e])=>e),"label"])),t.TYPE_VALUE_MAP&&(y=t.TYPE_VALUE_MAP),t.META_FIELD_LABELS&&(A=t.META_FIELD_LABELS),Y(),n.hooks.onBeforeRender.add(async(e,i)=>{e=P(e);let o=i?.pid??"__last__",{newBody:s,blocks:r}=C(e);return m.set(o,r),m.set("__last__",r),console.log(`[sb] onBeforeRender pid=${o} blocks=${r.length} types=${r.map(a=>a.blockType).join(",")}`),s}),n.hooks.onAfterRender.add(async(e,i)=>{window._sbLang=n.lang;let o=i?.pid??"__last__",s=m.get(o)||m.get("__last__")||[];if(!s.length)return e;let r=0,a=new RegExp(`<p>[\\s\\S]*?${x}([\\s\\S])${$}[\\s\\S]*?<\\/p>`,"g"),l=e.replace(a,(d,f)=>{let u=f.charCodeAt(0)-57600;if(u<0||u>=s.length)return"";let b=s[u];if(!b)return"";let{blockType:p,meta:h}=b;if(p==="infobox")return r++,r===1?"":D(h);if(p==="meta")return"";if(p==="query")return d;if(p==="image")return R(b,n);if(p==="table")return M(b,n);if(p==="seealso"){let L=I=>E(I,n.registry);return N(b.rawContent,L)}let S=JSON.stringify({type:p,...h}).replace(/'/g,"&#39;");return`<div class="semantic-block" data-block-type="${c(p)}" data-meta='${S}' hidden></div>`});return setTimeout(()=>{q(),W(s,n)},0),l}),n.hooks.onInfobox.add(async(e,i)=>{let o=i?.id??"__last__",r=(m.get(o)||m.get("__last__")||[]).find(a=>a.blockType==="infobox");if(r){let a=O(r.meta);if(a.length){let l=-1;for(let d=0;d<e.length;d++)if(e[d].includes(">\u5352<")){l=d+1;break}l>=0?e.splice(l,0,...a):e.push(...a)}}return e}),n.semanticBlock={getBlocks:e=>m.get(e)||m.get("__last__")||[],getCacheDebug:()=>{let e={};for(let[i,o]of m)e[i]=o.map(s=>`${s.blockType}#${s.idx}`);return e},PH_OPEN:x,PH_CLOSE:$}}};export{$ as PH_CLOSE,x as PH_OPEN,V as default,C as extractBlocks,T as parseYaml};
