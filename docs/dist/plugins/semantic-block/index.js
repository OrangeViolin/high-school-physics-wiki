function E(n,t){if(!n)return null;if(n in t.pages)return[n,t.pages[n]];if(n in t.alias_index){let e=t.alias_index[n];return[e,t.pages[e]]}if(n.includes("/")){let e=n.split("/",2)[1];if(e in t.pages)return[e,t.pages[e]];if(e in t.alias_index){let s=t.alias_index[e];return[s,t.pages[s]]}}return null}var I="semantic-block",x="\uE002",$="\uE003",b=new Map,h=[["canonical_name","\u89C4\u8303\u540D","Name"],["type","\u7C7B\u578B","Type"],["birth_ce","\u751F","Born"],["death_ce","\u5352","Died"],["native","\u7C4D\u8D2F","Origin"],["title","\u5C01\u53F7","Title"],["office","\u5B98\u804C","Office"],["date","\u65F6\u95F4","Date"],["end_date","\u7EC8\u6B62","End"],["location","\u5730\u70B9","Location"],["participants","\u53C2\u4E0E\u65B9","Participants"],["result","\u7ED3\u679C","Result"],["modern_name","\u4ECA\u5730\u540D","Modern name"],["region","\u6240\u5C5E","Region"],["tags","\u6807\u7B7E","Tags"],["aliases","\u522B\u540D","Aliases"],["note","\u5907\u6CE8","Note"]],w=new Set([...h.map(([n])=>n),"label"]),y=new Set(["id","featured","auto_generated","path","total_refs","total_chapters","quality_score","lifespan","revision_count"]),B=new Set(["birth_ce","death_ce","date","end_date"]),k={person:{zh:"\u4EBA\u7269",en:"Person"},place:{zh:"\u5730\u540D",en:"Place"},state:{zh:"\u90A6\u56FD",en:"State"},official:{zh:"\u5B98\u804C",en:"Office"},identity:{zh:"\u8EAB\u4EFD",en:"Identity"},dynasty:{zh:"\u671D\u4EE3",en:"Dynasty"},event:{zh:"\u4E8B\u4EF6",en:"Event"},chapter:{zh:"\u7AE0\u8282",en:"Chapter"},topic:{zh:"\u4E3B\u9898",en:"Topic"},meta:{zh:"\u5143\u9875",en:"Meta"}};function c(n){return String(n).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}function _(n,t){if(t==null)return"";if(Array.isArray(t))return t.map(String).join(" \xB7 ");if(typeof t=="boolean")return t?window._sbT?.("bool_yes")??"Yes":window._sbT?.("bool_no")??"No";if(n==="type"){let e=k[t];return e?window._sbLang==="zh"?e.zh:e.en:String(t)}return B.has(n)&&typeof t=="number"&&t<0?window._sbLang==="zh"?`\u524D ${-t}`:`${-t} BCE`:String(t)}function v(n){let t={};for(let e of n.split(`
`)){if(/^\s/.test(e))continue;let s=e.indexOf(":");if(s<1)continue;let o=e.slice(0,s).trim();if(!o||o.startsWith("#"))continue;let i=e.slice(s+1).trim();if(i)if(i.startsWith("[")&&i.endsWith("]"))t[o]=i.slice(1,-1).split(",").map(a=>a.trim()).filter(Boolean);else if(i.startsWith("{")&&i.endsWith("}")){let a=i.slice(1,-1),r={};for(let l of a.split(",")){let d=l.indexOf(":");d>0&&(r[l.slice(0,d).trim()]=l.slice(d+1).trim())}t[o]=r}else if(i[0]==='"'&&i.endsWith('"')||i[0]==="'"&&i.endsWith("'"))t[o]=i.slice(1,-1);else if(i==="true")t[o]=!0;else if(i==="false")t[o]=!1;else{let a=Number(i);t[o]=isNaN(a)?i:a}}return t}function z(n){let t={},e=/(\w+)=("(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|\S+)/g,s;for(;(s=e.exec(n))!==null;){let o=s[2];o.length>=2&&(o[0]==='"'||o[0]==="'")&&o[o.length-1]===o[0]&&(o=o.slice(1,-1)),t[s[1]]=o}return t}function C(n){let t=/^>[ \t]*\*\*参见[^\n]*(?:\n>[^\n]*)*/gm;return n.replace(t,e=>{let s=e.split(`
`).map(i=>i.replace(/^>[ \t]*/,""));s[0]=s[0].replace(/^\*\*参见[^*]*\*\*\s*[：:]?\s*/,"");let o=s.filter(i=>i.trim()).join(`
`).trim();return o?`::: seealso
${o}
:::
`:""})}function P(n){let t=[],e=/^:::[ \t]+(\w+)([^\n]*)\n([\s\S]*?)^:::[ \t]*$/gm;return{newBody:n.replace(e,(o,i,a,r)=>{let l={...v(r),...z(a||"")},d=t.length;return t.push({idx:d,blockType:i.toLowerCase(),meta:l,rawContent:r}),`${x}${String.fromCharCode(57600+d)}${$}`}),blocks:t}}function N(n,t){let e=/\[\[([^\[\]|]+?)(?:\|([^\[\]]+?))?\]\]/g,s=(n||"").trim().split(`
`).filter(r=>r.trim());function o(r){let l="",d=0,f;for(e.lastIndex=0;(f=e.exec(r))!==null;){l+=c(r.slice(d,f.index));let m=f[1].trim(),p=f[2]?f[2].trim():m,u=t(m);if(!u)l+=`<a class="wikilink broken" href="#${encodeURIComponent(m)}">${c(p)}</a>`;else{let[g]=u;l+=`<a class="wikilink resolved" href="#${encodeURIComponent(g)}">${c(p)}</a>`}d=f.index+f[0].length}return l+=c(r.slice(d)),l}let i=window._sbT?.("seealso_see")??"\u{1F4D6} See also";if(s.length===1)return`<p class="seealso-block"><span class="seealso-label">${i}</span>${o(s[0])}</p>`;let a=s.map(r=>`<li>${o(r.trim())}</li>`).join("");return`<div class="seealso-block"><p class="seealso-label">${i}</p><ul>${a}</ul></div>`}function j(n,t){let e=n.rawContent.trim();if(!e)return"";let s=n.meta.pn,o=n.meta.caption||"",i=s?` id="pn-${c(s)}"`:"",a=s?`<span class="pn-label">[${c(s)}]</span>`:"",r=o?`<figcaption>${c(o)}</figcaption>`:"",l=t.md.render(e).trim();return`<figure class="wiki-table"${i}>${a}${l}${r}</figure>`}function R(n,t){let e=n.rawContent.trim().split(`
`).map(f=>f.trim()).filter(Boolean);if(!e.length)return"";let s=e[0],o=n.meta.caption||e.slice(1).join(" ").trim(),i=t.md.render(s).trim();i=i.replace(/^<p>([\s\S]*)<\/p>$/,"$1");let a=o?`<figcaption>${c(o)}</figcaption>`:"",r=n.meta.pn,l=r?` id="pn-${c(r)}"`:"",d=r?`<span class="pn-label">[${c(r)}]</span>`:"";return`<figure class="wiki-figure"${l}>${d}${i}${a}</figure>`}function D(n){let t=n.label||"",e=[];for(let[o,i,a]of h){if(o==="label"||!(o in n)||o==="canonical_name"&&n.canonical_name===t)continue;let r=window._sbLang==="zh"?i:a||i,l=_(o,n[o]);l&&e.push(`<tr><th>${c(r)}</th><td>${c(l)}</td></tr>`)}for(let[o,i]of Object.entries(n)){if(w.has(o)||y.has(o))continue;let a=_(o,i);a&&e.push(`<tr><th>${c(o)}</th><td>${c(a)}</td></tr>`)}return!e.length&&!t?"":`<aside class="infobox inline">${t?`<h2>${c(t)}</h2>`:""}<table>${e.join("")}</table></aside>`}var M=new Set(["canonical_name","aliases","type","birth_ce","death_ce","tags","label"]);function O(n){let t=[];for(let[e,s,o]of h){if(M.has(e)||!(e in n))continue;let i=window._sbLang==="zh"?s:o||s,a=_(e,n[e]);a&&t.push(`<tr><th>${c(i)}</th><td>${c(a)}</td></tr>`)}for(let[e,s]of Object.entries(n)){if(w.has(e)||y.has(e))continue;let o=_(e,s);o&&t.push(`<tr><th>${c(e)}</th><td>${c(o)}</td></tr>`)}return t}var H=`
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
`;function F(){if(document.getElementById("semantic-block-style"))return;let n=document.createElement("style");n.id="semantic-block-style",n.textContent=H,document.head.appendChild(n)}var S={pn:{zh:"\u539F\u6587\u4F4D\u7F6E",en:"Source Location"},event_type:{zh:"\u4E8B\u4EF6\u7C7B\u578B",en:"Event Type"},location:{zh:"\u5730\u70B9",en:"Location"},chapter:{zh:"\u6765\u6E90\u7AE0\u8282",en:"Source Chapter"},paragraph_refs:{zh:"\u6BB5\u843D\u5F15\u7528",en:"Paragraph Refs"}};function Y(n,t){return n==="chapter"?(Array.isArray(t)?t:String(t).split(/[\s,，]+/).filter(Boolean)).map(s=>`<a href="#${encodeURIComponent(s)}">${c(s)}</a>`).join(" \xB7 "):n==="pn"?String(t).trim().replace(/\(/g,"\uFF08").replace(/\)/g,"\uFF09"):Array.isArray(t)?c(t.join(" \xB7 ")):c(String(t))}function U(n,t){let e=n.filter(o=>o.blockType==="meta");if(!e.length)return;let s=document.getElementById("infobox");if(s){s.querySelectorAll(".sb-meta-section").forEach(o=>o.remove());for(let o of e){let i=[];for(let[l,d]of Object.entries(o.meta)){let f=S[l],m=f&&(f[t?.lang]||f.en||f.zh)||l,p=Y(l,d);p&&i.push(`<tr><th>${c(m)}</th><td>${p}</td></tr>`)}if(!i.length)continue;let a=document.createElement("div");a.className="sb-meta-section";let r=`<table>${i.join("")}</table>`;t?.pnCitation&&(r=t.pnCitation.expand(r)),a.innerHTML=r,s.appendChild(a)}s.removeAttribute("hidden")}}function W(){document.querySelectorAll("aside.infobox.inline:not([data-sb-init])").forEach(n=>{n.setAttribute("data-sb-init","1");let t=n.querySelector("h2");t||(t=document.createElement("h2"),n.prepend(t));let e=document.createElement("button");e.className="infobox-toggle",e.textContent="\u25B2",e.setAttribute("aria-label",window._sbT?.("collapse")??"Collapse"),t.appendChild(e),e.addEventListener("click",()=>{let s=n.classList.toggle("collapsed");e.textContent=s?"\u25BC":"\u25B2",e.setAttribute("aria-label",s?window._sbT?.("expand")??"Expand":window._sbT?.("collapse")??"Collapse")})})}var V={name:I,version:"1.1.1",description:"\u8BED\u4E49\u5757\uFF1A::: infobox \u548C ::: meta \u89E3\u6790\u6E32\u67D3\uFF1B\u66B4\u9732 core.semanticBlock \u4F9B\u5176\u4ED6\u63D2\u4EF6\u8BFB\u53D6",async init(n,t={}){window._sbT=e=>n.t?.(e)??e,window._sbLang=n.lang,t.INFOBOX_FIELD_MAP&&(h=t.INFOBOX_FIELD_MAP,w=new Set([...h.map(([e])=>e),"label"])),t.TYPE_VALUE_MAP&&(k=t.TYPE_VALUE_MAP),t.META_FIELD_LABELS&&(S=t.META_FIELD_LABELS),F(),n.hooks.onBeforeRender.add(async(e,s)=>{e=C(e);let o=s?.pid??"__last__",{newBody:i,blocks:a}=P(e);return b.set(o,a),b.set("__last__",a),console.log(`[sb] onBeforeRender pid=${o} blocks=${a.length} types=${a.map(r=>r.blockType).join(",")}`),i}),n.hooks.onAfterRender.add(async(e,s)=>{window._sbLang=n.lang;let o=s?.pid??"__last__",i=b.get(o)||b.get("__last__")||[];if(!i.length)return e;let a=0,r=new RegExp(`<p>[\\s\\S]*?${x}([\\s\\S])${$}[\\s\\S]*?<\\/p>`,"g"),l=e.replace(r,(d,f)=>{let m=f.charCodeAt(0)-57600;if(m<0||m>=i.length)return"";let p=i[m];if(!p)return"";let{blockType:u,meta:g}=p;if(u==="infobox")return a++,a===1?"":D(g);if(u==="meta")return"";if(u==="query")return d;if(u==="image")return R(p,n);if(u==="table")return j(p,n);if(u==="seealso"){let L=T=>E(T,n.registry);return N(p.rawContent,L)}let A=JSON.stringify({type:u,...g}).replace(/'/g,"&#39;");return`<div class="semantic-block" data-block-type="${c(u)}" data-meta='${A}' hidden></div>`});return setTimeout(()=>{W(),U(i,n)},0),l}),n.hooks.onInfobox.add(async(e,s)=>{let o=s?.id??"__last__",a=(b.get(o)||b.get("__last__")||[]).find(r=>r.blockType==="infobox");if(a){let r=O(a.meta);if(r.length){let l=-1;for(let d=0;d<e.length;d++)if(e[d].includes(">\u5352<")){l=d+1;break}l>=0?e.splice(l,0,...r):e.push(...r)}}return e}),n.semanticBlock={getBlocks:e=>b.get(e)||b.get("__last__")||[],getCacheDebug:()=>{let e={};for(let[s,o]of b)e[s]=o.map(i=>`${i.blockType}#${i.idx}`);return e},PH_OPEN:x,PH_CLOSE:$}}};export{$ as PH_CLOSE,x as PH_OPEN,V as default,P as extractBlocks,v as parseYaml};
