var r=/\[a:([a-zA-Z0-9_-]+)\]/g,i={init(a){a.hooks.onBeforeRender.add(e=>e.replace(r,(d,n)=>'<span id="a-'+n+'" class="wiki-anchor" aria-hidden="true"></span>'))}};export{i as default};
