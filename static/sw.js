// HTML stays network-first. The reader maintains the bounded article cache.
const shell = 'zt-shell-v1';
const pages = 'zt-pages-v1';
self.addEventListener('install', event => {
    event.waitUntil(caches.open(shell).then(cache => cache.addAll([
        '/', '/pwa/reader.js', '/pwa/reader.css', '/pwa/site.webmanifest',
        '/pwa/192.png', '/pwa/512.png'
    ])));
});

self.addEventListener('activate', event => {
    event.waitUntil(self.clients.claim());
});

self.addEventListener('fetch', event => {
    const req = event.request;
    const url = new URL(req.url);
    if (req.method !== 'GET' || url.origin !== location.origin) return;
    const home = url.pathname === '/';
    const article = /^\/(en\/)?p\/[^/]+\/$/.test(url.pathname);
    const asset = ['script', 'style', 'font'].includes(req.destination);
    if (!asset && !home && !article && req.mode !== 'navigate') return;
    event.respondWith((async () => {
        const cache = await caches.open(article && !asset ? pages : shell);
        const key = asset ? req : url.pathname;
        try {
            const res = await fetch(req);
            if ((asset || home) && res.ok && !res.redirected && !url.search) {
                await cache.put(key, res.clone()).catch(() => {});
            }
            return res;
        } catch (err) {
            const saved = await cache.match(key);
            if (saved) return saved;
            if (req.mode !== 'navigate') throw err;
            return new Response('<meta charset="utf-8"><meta name="viewport" content="width=device-width"><p>当前离线，此页面尚未保存。</p><a href="/#reader-dialog">打开收藏与最近阅读</a>', {
                status: 503, headers: {'Content-Type': 'text/html; charset=utf-8'}
            });
        }
    })());
});
