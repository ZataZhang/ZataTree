(() => {
    const $ = selector => document.querySelector(selector);
    const dialog = $('#reader-dialog');
    if (!dialog) return;
    const banner = $('#reader-banner');
    const menu = $('#reader-menu');
    const action = $('#reader-install button');
    const ios = /iPhone|iPad|iPod/.test(navigator.userAgent) ||
        (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
    let installed = matchMedia('(display-mode: standalone)').matches || navigator.standalone;
    let promptEvent;
    let eligible = false;
    let shown = false;
    const read = key => JSON.parse(localStorage.getItem('zt-' + key) || '[]');
    const write = (key, items) => localStorage.setItem('zt-' + key, JSON.stringify(items));
    const without = (key, path) => read(key).filter(item => item.path !== path);
    const starred = path => read('stars').some(item => item.path === path);

    function updateInstall() {
        $('#reader-install').hidden = !!installed;
        action.hidden = !promptEvent;
        $('#reader-tip').textContent = promptEvent ? '从桌面直接打开，继续阅读。' :
            ios ? '在 Safari 中轻点「分享」→「添加到主屏幕」，如有「作为网页 App 打开」选项，请开启后轻点「添加」。' :
            '查看浏览器菜单中的「安装应用」或「添加到桌面」。如果没有此选项，请尝试使用 Chrome 或 Edge。';
        if (installed) banner.hidden = true;
        if (installed || shown || !eligible || dialog.open || (!ios && !promptEvent) ||
            Number(localStorage.getItem('zt-snooze')) > Date.now()) return;
        shown = true;
        banner.hidden = false;
        banner.querySelector('button').textContent = promptEvent ? '立即安装' : '查看添加步骤';
    }

    function dismiss() {
        banner.hidden = true;
        localStorage.setItem('zt-snooze', Date.now() + 7 * 86400000);
    }
    window.addEventListener('beforeinstallprompt', e => {
        e.preventDefault();
        promptEvent = e;
        updateInstall();
    });
    window.addEventListener('appinstalled', () => {
        installed = true;
        updateInstall();
    });
    $('#reader-later').onclick = dismiss;
    document.querySelectorAll('.reader-action').forEach(button => button.onclick = async () => {
        dismiss();
        if (!promptEvent) return openReader();
        const current = promptEvent;
        promptEvent = null;
        await current.prompt();
        if ((await current.userChoice).outcome === 'accepted') installed = true;
        updateInstall();
    });

    const production = document.currentScript.dataset.production === 'true';
    const ready = production && 'serviceWorker' in navigator &&
        navigator.serviceWorker.register('/sw.js').then(() => navigator.serviceWorker.ready)
            .catch(() => false);
    // First visit starts before the worker controls the page.
    if (ready && !navigator.serviceWorker.controller) ready.then(async active => {
        if (!active) return;
        const cache = await caches.open('zt-shell-v1');
        for (const node of document.querySelectorAll('link[rel=stylesheet],script[src],link[as=font]')) {
            const url = new URL(node.href || node.src);
            if (url.origin === location.origin && !url.search) cache.add(url).catch(() => {});
        }
    });

    async function prune() {
        const keep = new Set([...read('stars'), ...read('recent')].map(item => item.path));
        const cache = await caches.open('zt-pages-v1');
        for (const req of await cache.keys()) {
            if (!keep.has(new URL(req.url).pathname)) await cache.delete(req);
        }
    }
    async function save(item) {
        if (!await ready) return;
        const cache = await caches.open('zt-pages-v1');
        const response = await fetch(item.path, { cache: 'force-cache' });
        if (!response.ok || response.redirected || !response.headers.get('content-type')?.includes('text/html')) return;
        await cache.put(item.path, response);
        write('recent', [item, ...without('recent', item.path)].slice(0, 20));
        await prune();
        if (dialog.open) render();
    }

    function refreshButtons() {
        document.querySelectorAll('.reader-star').forEach(button => {
            const selected = starred(button.dataset.path);
            button.textContent = selected ? '★ 已收藏' : '☆ 收藏';
            button.setAttribute('aria-pressed', selected);
        });
    }
    function toggle(item) {
        if (starred(item.path)) {
            write('stars', without('stars', item.path));
            if (ready) prune().catch(console.warn);
        } else {
            write('stars', [item, ...read('stars')]);
            if (!read('recent').some(entry => entry.path === item.path)) save(item).catch(console.warn);
        }
        refreshButtons();
        render();
    }
    function render() {
        for (const key of ['stars', 'recent']) {
            const list = $('#reader-' + key);
            list.replaceChildren();
            for (const item of read(key)) {
                if (!/^\/(en\/)?p\//.test(item.path)) continue;
                const li = document.createElement('li');
                const link = document.createElement('a');
                link.href = item.path;
                link.textContent = item.title;
                li.append(link);
                if (key === 'stars') {
                    const remove = document.createElement('button');
                    remove.textContent = '移除';
                    remove.onclick = () => toggle(item);
                    li.append(remove);
                }
                list.append(li);
            }
            if (!list.children.length) list.textContent = key === 'stars' ? '在文章标题下点击「☆ 收藏」即可添加。' : '暂无已保存的文章';
        }
    }
    function openReader() {
        banner.hidden = true;
        render();
        dialog.showModal();
        updateInstall();
    }
    if (menu) {
        menu.hidden = false;
        menu.querySelector('a').onclick = e => { e.preventDefault(); openReader(); };
    }
    updateInstall();
    if (location.hash === '#reader-dialog') openReader();
    function visit(article) {
        const link = article?.querySelector('.article-title a');
        if (!link || !/^\/(en\/)?p\//.test(link.pathname)) return;
        const item = { path: link.pathname, title: link.textContent.trim() };
        const button = document.createElement('button');
        button.className = 'reader-star';
        button.dataset.path = item.path;
        button.onclick = () => toggle(item);
        article.querySelector('.article-time, .article-title-wrapper')?.append(button);
        refreshButtons();
        save(item).catch(console.warn);
        const previous = sessionStorage.getItem('zt-last');
        if (previous && previous !== item.path) eligible = true;
        sessionStorage.setItem('zt-last', item.path);
        updateInstall();
        setTimeout(() => { eligible = true; updateInstall(); }, 60000);
    }
    visit($('article.main-article'));
    window.addEventListener('zt-article', e => visit(e.detail));
})();
