var c=new URL("./markdown-it-footnote.js",import.meta.url).href,d=`
.footnotes-sep { border: none; border-top: 1px solid #ccc; margin: 2em 0 0.5em; }
.footnotes { font-size: 0.88em; color: #555; }
.footnotes ol { padding-left: 1.5em; }
.footnotes li { margin: 0.25em 0; }
.footnote-ref { font-size: 0.8em; vertical-align: super; line-height: 0; }
.footnote-ref a,
.footnote-backref { color: #888; text-decoration: none; }
.footnote-ref a:hover,
.footnote-backref:hover { color: #333; text-decoration: underline; }
`;async function f(){return window.markdownitFootnote||await new Promise((t,e)=>{let o=document.createElement("script");o.src=c,o.onload=t,o.onerror=e,document.head.appendChild(o)}),window.markdownitFootnote}function l(t){t.renderer.rules.footnote_anchor=function(e,o,a,i,n){let r=n.rules.footnote_anchor_name(e,o,a,i,n);return e[o].meta.subId>0&&(r+=":"+e[o].meta.subId),' <a href="#fnref'+r+'" class="footnote-backref">\u2191</a>'}}var s={name:"footnote",version:"1.0.0",async init(t){try{let e=await f();t.md.use(e),l(t.md);let o=document.createElement("style");o.textContent=d,document.head.appendChild(o)}catch(e){console.warn("[footnote] Plugin load failed, footnotes will not render:",e)}}};export{s as default};
