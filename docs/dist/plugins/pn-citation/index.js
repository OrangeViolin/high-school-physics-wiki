var d="pn-citation",h=/<p>\[((?:P0[1-9]|\d{3})-\d{3,4})\]([ \t\r\n\f]*)/g,x=/([（(])((?:P0[1-9]|\d{3}))-(\d{3,4})([）)])/g,$=/([（(])<a\s[^>]*class="wikilink[^"]*"[^>]*>((?:P0[1-9]|\d{3}))-(\d{3,4})<\/a>([）)])/g;function f(n){return n.replace(h,'<p id="pn-$1"><span class="pn-label">[$1]</span>$2')}var u={"\uFF08":"\uFF09","(":")"};function g(n,c,l){n=n.replace($,(e,a,r,i,s)=>u[a]!==s?e:m(r,i,c,l,a)??e);let o=[];return n.replace(/<a[\s\S]*?<\/a>/g,e=>(o.push(e),`\0a${o.length-1}\0`)).replace(x,(e,a,r,i,s)=>u[a]!==s?e:m(r,i,c,l,a)??e).replace(/\x00a(\d+)\x00/g,(e,a)=>o[+a])}function m(n,c,l,o,p="\uFF08"){let t=l[n];if(!t)return null;let e=u[p]??"\uFF09",a=`${n}-${c}`,r=`#${encodeURIComponent(t)}?pn=${a}`,s=`${/^P/.test(n)?t:o?.lang==="zh"?`\u7B2C${parseInt(n,10)}\u5377`:o?.lang==="ja"?`\u7B2C${parseInt(n,10)}\u5DFB`:`Vol.${parseInt(n,10)}`} \xB6${parseInt(c,10)}`;return`${p}<a class="pn-citation" href="${r}" data-pn="pn-${a}" title="${s}">${a}</a>${e}`}var v={name:d,version:"1.0.0",async init(n,{CHAPTER_MAP_URL:c="data/chapter_map.json"}={}){let l=t=>n.t?.(t)??t,o=null,p=document.createElement("style");p.textContent=`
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
    `,document.head.appendChild(p),n.hooks.onBoot.add(async()=>{try{o=await(await fetch(c)).json(),console.log(`[${d}] \u52A0\u8F7D ${Object.keys(o).length} \u4E2A\u7AE0\u8282\u6620\u5C04`)}catch(t){console.warn(`[${d}] \u65E0\u6CD5\u52A0\u8F7D ${c}:`,t)}}),n.hooks.onAfterRender.add(t=>(t=f(t),o&&(t=g(t,o,n)),t)),document.addEventListener("click",t=>{let e=t.target.closest(".pn-label");if(e){let a=e.textContent.replace(/[[\]]/g,"");navigator.clipboard.writeText(a).catch(()=>{});let r=e.textContent;e.textContent=l("copy_ok"),setTimeout(()=>{e.textContent=r},600);return}}),document.addEventListener("click",t=>{let e=t.target.closest("a.pn-citation");if(!e||!e.dataset.pn)return;let a=location.hash.split("?")[0],r=(e.getAttribute("href")||"").split("?")[0];if(a===r){t.preventDefault();let i=document.getElementById(e.dataset.pn);if(i){let s=document.querySelector(".topnav")?.offsetHeight??56,b=i.getBoundingClientRect().top+window.scrollY-s-8;window.scrollTo({top:b,behavior:"smooth"})}}}),n.pnCitation={expand:t=>(t=f(t),o?g(t,o,n):t)}}};export{v as default};
