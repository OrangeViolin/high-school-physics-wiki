var l="pn-citation",h=/<p>\[((?:P0[1-9]|\d{3})-\d{3,4})\]([ \t\r\n\f]*)/g,b=/（((?:P0[1-9]|\d{3}))-(\d{3,4})）/g,x=/（<a\s[^>]*class="wikilink[^"]*"[^>]*>((?:P0[1-9]|\d{3}))-(\d{3,4})<\/a>）/g;function d(e){return e.replace(h,'<p id="pn-$1"><span class="pn-label">[$1]</span>$2')}function g(e,c,s){e=e.replace(x,(n,o,r)=>u(o,r,c,s)??n);let a=[];return e.replace(/<a[\s\S]*?<\/a>/g,n=>(a.push(n),`\0a${a.length-1}\0`)).replace(b,(n,o,r)=>u(o,r,c,s)??n).replace(/\x00a(\d+)\x00/g,(n,o)=>a[+o])}function u(e,c,s,a){let i=s[e];if(!i)return null;let t=`${e}-${c}`,n=`#${encodeURIComponent(i)}?pn=${t}`,r=`${/^P/.test(e)?i:a?.lang==="zh"?`\u7B2C${parseInt(e,10)}\u5377`:a?.lang==="ja"?`\u7B2C${parseInt(e,10)}\u5DFB`:`Vol.${parseInt(e,10)}`} \xB6${parseInt(c,10)}`;return`\uFF08<a class="pn-citation" href="${n}" data-pn="pn-${t}" title="${r}">${t}</a>\uFF09`}var $={name:l,version:"1.0.0",async init(e,{CHAPTER_MAP_URL:c="data/chapter_map.json"}={}){let s=t=>e.t?.(t)??t,a=null,i=document.createElement("style");i.textContent=`
      p[id^="pn-"] { scroll-margin-top: 56px; }

      .pn-label {
        color: var(--fg-muted);
        font-size: .75em;
        font-family: var(--mono, monospace);
        user-select: none;
        margin-right: .3em;
        white-space: nowrap;
      }

      a.pn-citation {
        color: var(--fg-muted);
        font-size: .82em;
        text-decoration: none;
        font-family: var(--mono, monospace);
        border-bottom: 1px dotted var(--fg-muted);
        scroll-margin-top: 60px;
      }
      a.pn-citation:hover { color: var(--accent); border-bottom-color: var(--accent); }

      @keyframes pn-flash {
        0%   { background: color-mix(in srgb, var(--accent) 30%, transparent); }
        100% { background: transparent; }
      }
      .pn-highlight { animation: pn-flash 2s ease-out forwards; border-radius: 3px; }

      @media (min-width: 1200px) {
        article[data-type="chapter"] { padding-left: 6.5em; }
        article[data-type="chapter"] .pn-label {
          float: left;
          margin-left: -6.8em;
          width: 6.2em;
          text-align: right;
          clear: both;
          font-size: 0.72em;
        }
        article[data-type="chapter"] blockquote .pn-label {
          margin-left: calc(-6.8em - (1em / 0.72) - 3px);
        }
      }

      .wiki-figure .pn-label,
      .wiki-table  .pn-label { display: block; margin-bottom: .3em; }
    `,document.head.appendChild(i),e.hooks.onBoot.add(async()=>{try{a=await(await fetch(c)).json(),console.log(`[${l}] \u52A0\u8F7D ${Object.keys(a).length} \u4E2A\u7AE0\u8282\u6620\u5C04`)}catch(t){console.warn(`[${l}] \u65E0\u6CD5\u52A0\u8F7D ${c}:`,t)}}),e.hooks.onAfterRender.add(t=>(t=d(t),a&&(t=g(t,a,e)),t)),document.addEventListener("click",t=>{let n=t.target.closest(".pn-label");if(n){let o=n.textContent.replace(/[[\]]/g,"");navigator.clipboard.writeText(o).catch(()=>{});let r=n.textContent;n.textContent=s("copy_ok"),setTimeout(()=>{n.textContent=r},600);return}}),document.addEventListener("click",t=>{let n=t.target.closest("a.pn-citation");if(!n||!n.dataset.pn)return;let o=location.hash.split("?")[0],r=(n.getAttribute("href")||"").split("?")[0];if(o===r){t.preventDefault();let p=document.getElementById(n.dataset.pn);if(p){let f=document.querySelector(".topnav")?.offsetHeight??56,m=p.getBoundingClientRect().top+window.scrollY-f-8;window.scrollTo({top:m,behavior:"smooth"})}}}),e.pnCitation={expand:t=>(t=d(t),a?g(t,a,e):t)}}};export{$ as default};
