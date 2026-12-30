(function () {
  // 1. 明暗主题切换：默认跟随系统，点击后记住选择
  var toggle = document.getElementById('theme-toggle');
  var root = document.documentElement;

  function isDark() {
    if (root.dataset.theme === 'dark') return true;
    if (root.dataset.theme === 'light') return false;
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  }

  function updateToggle() {
    if (!toggle) return;
    var dark = isDark();
    toggle.textContent = dark ? '☀' : '☾';
    toggle.setAttribute('aria-label', dark ? '切换到浅色主题' : '切换到深色主题');
    toggle.title = toggle.getAttribute('aria-label');
  }

  if (toggle) {
    toggle.addEventListener('click', function () {
      var next = isDark() ? 'light' : 'dark';
      root.dataset.theme = next;
      try { localStorage.setItem('theme', next); } catch (e) {}
      updateToggle();
    });
    if (window.matchMedia) {
      window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', updateToggle);
    }
  }
  updateToggle();

  // 2. 首页标签筛选
  var filter = document.getElementById('tag-filter');
  if (filter) {
    var items = Array.prototype.slice.call(document.querySelectorAll('#post-list .post-item'));
    var empty = document.getElementById('filter-empty');
    filter.addEventListener('click', function (event) {
      var btn = event.target.closest('.tag-btn');
      if (!btn) return;
      filter.querySelectorAll('.tag-btn').forEach(function (b) { b.classList.remove('active'); });
      btn.classList.add('active');
      var tag = btn.dataset.tag || '';
      var visible = 0;
      items.forEach(function (item) {
        var tags = (item.dataset.tags || '').split(',');
        var show = !tag || tags.indexOf(tag) !== -1;
        item.hidden = !show;
        if (show) visible++;
      });
      if (empty) empty.hidden = visible > 0;
    });
  }

  // 3. 文章页自动生成目录（h2 / h3 不少于 2 个时显示）
  var article = document.querySelector('.post-content');
  if (article) {
    var headings = Array.prototype.slice.call(article.querySelectorAll('h2, h3'));
    if (headings.length >= 2) {
      var toc = document.createElement('nav');
      toc.className = 'toc';
      toc.setAttribute('aria-label', '文章目录');
      var title = document.createElement('div');
      title.className = 'toc-title';
      title.textContent = '目录';
      var ol = document.createElement('ol');
      headings.forEach(function (h) {
        if (!h.id) h.id = 'section-' + ol.children.length;
        var li = document.createElement('li');
        if (h.tagName === 'H3') li.className = 'toc-level-3';
        var a = document.createElement('a');
        a.href = '#' + h.id;
        a.textContent = h.textContent;
        li.appendChild(a);
        ol.appendChild(li);
      });
      toc.appendChild(title);
      toc.appendChild(ol);
      article.parentNode.insertBefore(toc, article);
    }
  }
})();
