/* RGMC 자동 업데이트 로더 v1 — 아임웹 코드 위젯 안에 한 번만 넣는 코드에 들어갑니다.
   - 위젯의 .rgmc-live[data-rgmc="ko/56"] 상자를 찾아 승인된 최신 내용(live/ko/56.html)을 불러와 바꿔 끼웁니다.
   - 주소 뒤에 ?rgmc=preview 를 붙이면 승인 전 미리보기(preview/…)를 보여 주고, ?rgmc=live 로 끕니다.
   - 불러오지 못하면(3.5초 초과·오류) 위젯에 들어 있는 붙여넣기 당시 내용을 그대로 보여 줍니다.
   - 아임웹이 스크립트를 다른 자리에서 실행해도 되도록 currentScript 대신 페이지에서 상자를 직접 찾습니다. */
(function (w, d) {
  var B = '__BASE__';
  var L = w.__rgmc;
  if (!L) {
    L = w.__rgmc = {};
    var q = location.search, m = 'live';
    try {
      if (/[?&]rgmc=preview\b/.test(q)) sessionStorage.setItem('rgmc', 'preview');
      if (/[?&]rgmc=live\b/.test(q)) sessionStorage.removeItem('rgmc');
      if (sessionStorage.getItem('rgmc') === 'preview') m = 'preview';
    } catch (e) { if (/[?&]rgmc=preview\b/.test(q)) m = 'preview'; }
    L.m = m;
    L.run = function (b) {
      var s = b.querySelectorAll('script');
      for (var i = 0; i < s.length; i++) {
        var o = s[i], t = (o.getAttribute('type') || '').toLowerCase();
        if (t && !/javascript|ecmascript|module/.test(t)) continue;
        var n = d.createElement('script');
        for (var j = 0; j < o.attributes.length; j++) n.setAttribute(o.attributes[j].name, o.attributes[j].value);
        if (o.src) n.async = false; else n.text = o.text;
        o.parentNode.replaceChild(n, o);
      }
    };
    L.show = function (b) { b.className += ' rgmc-on'; };
    L.badge = function () {
      if (d.getElementById('rgmc-badge') || !d.body) return;
      var a = d.createElement('a');
      a.id = 'rgmc-badge'; a.href = '?rgmc=live';
      a.textContent = '미리보기 · 승인 전 내용 (끄기)';
      a.style.cssText = 'position:fixed;left:12px;bottom:12px;z-index:2147483647;background:#F8E058;color:#1A1A1A;font:700 13px/1.2 Pretendard,sans-serif;padding:10px 14px;border-radius:9999px;box-shadow:0 2px 8px rgba(0,0,0,.25);text-decoration:none';
      d.body.appendChild(a);
    };
    L.load = function (b) {
      b.setAttribute('data-rgmc-init', '1');
      var p = b.getAttribute('data-rgmc'), f = 0;
      var t = setTimeout(function () { if (!f) { f = 1; L.show(b); } }, 3500);
      if (!w.fetch) { f = 1; clearTimeout(t); L.show(b); return; }
      fetch(B + m + '/' + p + '.html', { cache: 'no-cache' })
        .then(function (r) { if (!r.ok) throw r.status; return r.text(); })
        .then(function (h) {
          if (f) return; f = 1; clearTimeout(t);
          b.innerHTML = h.split('__RGMC_BASE__').join(B);
          L.run(b); L.show(b);
          if (m === 'preview') L.badge();
        })['catch'](function () { if (!f) { f = 1; clearTimeout(t); L.show(b); } });
    };
    L.scan = function () {
      var a = d.querySelectorAll('.rgmc-live[data-rgmc]:not([data-rgmc-init])');
      for (var i = 0; i < a.length; i++) L.load(a[i]);
    };
    if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', L.scan);
    w.addEventListener('load', L.scan);
    setTimeout(L.scan, 600); setTimeout(L.scan, 2000);
  }
  L.scan();
})(window, document);
