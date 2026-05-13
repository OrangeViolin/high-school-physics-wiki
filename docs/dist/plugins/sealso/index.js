function c(e,n){if(!e)return null;if(e in n.pages)return[e,n.pages[e]];if(e in n.alias_index){let t=n.alias_index[e];return[t,n.pages[t]]}if(e.includes("/")){let t=e.split("/",2)[1];if(t in n.pages)return[t,n.pages[t]];if(t in n.alias_index){let i=n.alias_index[t];return[i,n.pages[i]]}}return null}var m="sealso";function d(e){return String(e).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}function x(e,n){let t=e.map(i=>{let o=String(i).trim();if(!o)return null;let s,l,a=o.indexOf("|");a>0?(s=o.slice(0,a).trim(),l=o.slice(a+1).trim()):(s=o,l=null);let r=n(s),f=r?r[0]:s,u=l||r?.[1]?.label||s,p=r?"wikilink resolved":"wikilink broken",g=r?"":` title="\u672A\u89E3\u6790: ${d(s)}"`;return`<li><a class="${p}" href="#${encodeURIComponent(f)}"${g}>${d(u)}</a></li>`}).filter(Boolean);return t.length?`<section class="sealso-section" aria-label="\u53C2\u89C1">
    <h2>\u53C2\u89C1</h2>
    <ul>${t.join("")}</ul>
  </section>`:""}var b=`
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
`;function h(){if(document.getElementById("sealso-style"))return;let e=document.createElement("style");e.id="sealso-style",e.textContent=b,document.head.appendChild(e)}var $={name:m,version:"1.0.0",description:"\u9875\u9762\u5E95\u90E8\u81EA\u52A8\u300C\u53C2\u89C1\u300D\u533A\u5757",async init(e){h(),e.hooks.onAfterRender.add(async(n,t)=>{let i=t?.front;if(!i)return n;let o=i.seealso||i.related||[];if(!o||Array.isArray(o)&&o.length===0)return n;let s=Array.isArray(o)?o:[o];if(s.length===0)return n;let a=x(s,r=>c(r,e.registry));return a?n+a:n})}};export{$ as default};
