function u(e,n){if(!e)return null;if(e in n.pages)return[e,n.pages[e]];if(e in n.alias_index){let t=n.alias_index[e];return[t,n.pages[t]]}if(e.includes("/")){let t=e.split("/",2)[1];if(t in n.pages)return[t,n.pages[t]];if(t in n.alias_index){let o=n.alias_index[t];return[o,n.pages[o]]}}return null}var h="sealso";function f(e){return String(e).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}function b(e,n,t){let o=e.map(d=>{let a=String(d).trim();if(!a)return null;let r,l,i=a.indexOf("|");i>0?(r=a.slice(0,i).trim(),l=a.slice(i+1).trim()):(r=a,l=null);let c=n(r),p=c?c[0]:r,g=l||c?.[1]?.label||r,m=c?"wikilink resolved":"wikilink broken",x=c?"":` title="${t?.("not_found")??"\u672A\u89E3\u6790"}: ${f(r)}"`;return`<li><a class="${m}" href="#${encodeURIComponent(p)}"${x}>${f(g)}</a></li>`}).filter(Boolean);if(!o.length)return"";let s=t?.("see_also")??"\u53C2\u89C1";return`<section class="sealso-section" aria-label="${f(s)}">
    <h2>${f(s)}</h2>
    <ul>${o.join("")}</ul>
  </section>`}var $=`
.sealso-section {
  margin-top: 2em;
  padding: 1em 1.2em;
  background: var(--bg-box, #f8f6f0);
  border: 1px solid var(--border, #e0dcd0);
  border-radius: 6px;
}
.sealso-section h2 {
  font-size: 1em;
  margin: 0 0 .6em;
  color: var(--accent, #7a1f1f);
}
.sealso-section ul {
  margin: 0;
  padding: 0;
  list-style: none;
  display: flex;
  flex-wrap: wrap;
  gap: .4em .8em;
}
.sealso-section li {
  margin: 0;
  padding: 0;
}
.sealso-section li::before {
  content: "\xB7";
  margin-right: .6em;
  color: var(--fg-muted, #999);
}
.sealso-section li:first-child::before {
  content: none;
  margin-right: 0;
}
`;function v(){if(document.getElementById("sealso-style"))return;let e=document.createElement("style");e.id="sealso-style",e.textContent=$,document.head.appendChild(e)}var A={name:h,version:"1.0.0",description:"\u9875\u9762\u5E95\u90E8\u81EA\u52A8\u300C\u53C2\u89C1\u300D\u533A\u5757",async init(e){v(),e.hooks.onAfterRender.add(async(n,t)=>{let o=t?.front;if(!o)return n;let s=o.seealso||o.related||[];if(!s||Array.isArray(s)&&s.length===0)return n;let d=Array.isArray(s)?s:[s];if(d.length===0)return n;let l=b(d,i=>u(i,e.registry),i=>e.t?.(i)??i);return l?n+l:n})}};export{A as default};
