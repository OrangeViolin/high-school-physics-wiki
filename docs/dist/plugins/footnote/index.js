var i=new URL("./markdown-it-footnote.js",import.meta.url).href,f=`
.footnotes-sep { border: none; border-top: 1px solid #ccc; margin: 2em 0 0.5em; }
.footnotes { font-size: 0.88em; color: #555; }
.footnotes ol { padding-left: 1.5em; }
.footnotes li { margin: 0.25em 0; }
.footnote-ref { font-size: 0.8em; vertical-align: super; line-height: 0; }
.footnote-ref a,
.footnote-backref { color: #888; text-decoration: none; }
.footnote-ref a:hover,
.footnote-backref:hover { color: #333; text-decoration: underline; }
`;async function d(){return window.markdownitFootnote||await new Promise((t,e)=>{let o=document.createElement("script");o.src=i,o.onload=t,o.onerror=e,document.head.appendChild(o)}),window.markdownitFootnote}function s(t){t.renderer.rules.footnote_anchor=function(e,o,a,c,n){let r=n.rules.footnote_anchor_name(e,o,a,c,n);return e[o].meta.subId>0&&(r+=":"+e[o].meta.subId),' <a href="#fnref'+r+'" class="footnote-backref">\u2191</a>'}}var l={name:"footnote",version:"1.0.0",async init(t){try{let e=await d();t.md.use(e),s(t.md);let o=document.createElement("style");o.textContent=f,document.head.appendChild(o)}catch(e){console.warn("[footnote] \u63D2\u4EF6\u52A0\u8F7D\u5931\u8D25\uFF0C\u811A\u6CE8\u5C06\u4E0D\u6E32\u67D3:",e)}}};export{l as default};
