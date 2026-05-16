var n="page-marker",t=/\[p:(\d+)\]/g;function i(e){return e.replace(t,(r,a)=>`<span id="page-${a}" class="page-marker" data-page="${a}" aria-label="p.${a}" title="p.${a}">${a}</span>`)}var o={name:n,version:"1.0.0",async init(e){let r=document.createElement("style");r.textContent=`
      .page-marker {
        display: none;
        color: var(--fg-subtle, #aaa);
        font-size: 0.6em;
        font-family: var(--mono, monospace);
        user-select: none;
        scroll-margin-top: 60px;
      }

      @media (min-width: 1200px) {
        article[data-type="chapter"] .page-marker {
          display: inline-block;
          vertical-align: middle;
          font-size: 0.58em;
          line-height: 1.6;
          padding: 0 0.4em;
          margin-right: 0.3em;
          background: color-mix(in srgb, var(--accent, #4a6fa5) 20%, transparent);
          color: var(--accent, #4a6fa5);
          border-radius: 3px;
          transition: background 0.15s;
        }
        article[data-type="chapter"] .page-marker:hover {
          background: color-mix(in srgb, var(--accent, #4a6fa5) 35%, transparent);
        }
      }

      @media print {
        .page-marker {
          display: inline;
          color: #999;
          font-size: 0.6em;
          vertical-align: super;
        }
      }
    `,document.head.appendChild(r),e.hooks.onAfterRender.add(a=>i(a))}};export{o as default};
