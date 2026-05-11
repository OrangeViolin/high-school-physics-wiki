/**
 * want-button — 「想要此页面」开发工具插件
 *
 * 仅在 localhost 下生效。
 * 在 core 上挂载 core.injectWantButton(pid)，
 * renderer.js 的 renderNotFound 调用它为 404 页面注入按钮。
 */

export default {
  init(core) {
    if (!isLocalhost()) return;
    core.injectWantButton = injectWantButton;
  },
};

function isLocalhost() {
  return location.hostname === 'localhost' || location.hostname === '127.0.0.1';
}

function injectWantButton(pid) {
  const btn = document.createElement('button');
  btn.className = 'want-btn';
  btn.textContent = '⭐ 想要此页面';
  btn.title = '标记此页面待改进';
  btn.addEventListener('click', async () => {
    btn.disabled = true;
    btn.textContent = '提交中…';
    try {
      const res = await fetch('/api/want?page=' + encodeURIComponent(pid));
      const data = await res.json();
      if (data.added) {
        btn.textContent = '✅ 已加入队列';
        btn.classList.add('want-btn--done');
      } else {
        btn.textContent = '已在队列中';
        btn.classList.add('want-btn--exists');
      }
    } catch {
      btn.textContent = '❌ 提交失败';
      btn.disabled = false;
    }
  });
  const article = document.getElementById('article');
  if (article) article.appendChild(btn);
}
