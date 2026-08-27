/* =========================================================
   KEE 子页面动效增强脚本（page-anim.js）
   仅作用于非首页子页面（由注入脚本按需引入）。
   功能：滚动揭示 / 点击水波纹 / 数字滚动 / 无障碍降级
   ========================================================= */
(function () {
  'use strict';
  var reduce = window.matchMedia &&
    window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- 1. 滚动揭示 ---------- */
  var REVEAL_SEL = [
    '.page-main h2', '.section-title', '.content h2', '.content h3',
    '.product-card', '.advantage-item', '.doc-table tbody tr',
    '.news-item', '.intro', '.about-block', '.about-intro',
    '.contact-info', '.contact-form', '.plist .product-card',
    '.feature-item', '.industry-card', '.case-card', '.spec-table'
  ];

  // 某元素是否处于隐藏（display:none）祖先链中——避免给未激活 Tab 内的元素打标记
  function isHidden(el) {
    var n = el;
    while (n && n.nodeType === 1) {
      if (window.getComputedStyle(n).display === 'none') return true;
      n = n.parentNode;
    }
    return false;
  }

  function initReveal() {
    var els = [];
    REVEAL_SEL.forEach(function (sel) {
      var nodes = document.querySelectorAll(sel);
      for (var i = 0; i < nodes.length; i++) {
        var el = nodes[i];
        if (el.classList.contains('pg-rv')) continue;
        if (isHidden(el)) continue; // 隐藏 Tab 内元素不打标记，避免切换后不可见
        el.classList.add('pg-rv');
        els.push(el);
      }
    });

    // 同父级元素错落延迟
    var byParent = {};
    els.forEach(function (el) {
      var key = el.parentNode;
      if (!byParent[key]) byParent[key] = [];
      byParent[key].push(el);
    });
    Object.keys(byParent).forEach(function (k) {
      var list = byParent[k];
      list.forEach(function (el, i) {
        el.style.transitionDelay = Math.min(i * 70, 420) + 'ms';
      });
    });

    if (reduce) {
      els.forEach(function (el) { el.classList.add('in'); });
      return;
    }

    // 滚动/缩放兜底：进入视口（含 80px 预触发）即揭示，覆盖 IO 边界与底部元素
    function revealNow() {
      var vh = window.innerHeight || document.documentElement.clientHeight;
      var list = document.querySelectorAll('.pg-rv:not(.in)');
      for (var i = 0; i < list.length; i++) {
        var r = list[i].getBoundingClientRect();
        // 顶端进入视口上方 80px 内即揭示（含已滚过的元素，避免快滚跳过导致残留隐藏）
        if (r.top < vh + 80) list[i].classList.add('in');
      }
    }

    if (!('IntersectionObserver' in window)) {
      window.addEventListener('scroll', revealNow, { passive: true });
      window.addEventListener('resize', revealNow);
      revealNow();
      return;
    }

    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add('in');
          io.unobserve(en.target);
        }
      });
    }, { threshold: 0, rootMargin: '0px 0px -5% 0px' });

    els.forEach(function (el) { io.observe(el); });

    // 双保险：滚动 + 缩放 + 首屏立即检查
    window.addEventListener('scroll', revealNow, { passive: true });
    window.addEventListener('resize', revealNow);
    revealNow();

    // 安全网：点击后补揭示任何「新变为可见但还没 .in」的标记元素
    // （覆盖 Tab 切换 / JS 动态显隐 等场景）
    document.addEventListener('click', function () {
      setTimeout(revealNow, 80);
    }, true);
  }

  /* ---------- 2. 点击水波纹（事件委托，捕获阶段以便覆盖 <a> 跳转） ---------- */
  var RIPPLE_SEL = '.btn, .doc-btn, .intro-btn, .submit-btn, .back-top, .side-item, .nav a, .logo';
  function initRipple() {
    if (reduce) return;
    document.addEventListener('click', function (e) {
      var host = e.target.closest ? e.target.closest(RIPPLE_SEL) : null;
      if (!host) return;
      var r = host.getBoundingClientRect();
      if (!r.width) return;
      var size = Math.max(r.width, r.height);
      var rip = document.createElement('span');
      rip.className = 'pg-ripple';
      rip.style.width = rip.style.height = size + 'px';
      rip.style.left = (e.clientX - r.left) + 'px';
      rip.style.top = (e.clientY - r.top) + 'px';
      var cs = window.getComputedStyle(host);
      if (cs.position === 'static') host.style.position = 'relative';
      if (cs.overflow !== 'hidden') host.style.overflow = 'hidden';
      host.appendChild(rip);
      setTimeout(function () { if (rip.parentNode) rip.parentNode.removeChild(rip); }, 650);
    }, true);
  }

  /* ---------- 3. 数字滚动（若有 [data-target] / [data-count]） ---------- */
  function initCountUp() {
    var nodes = document.querySelectorAll('.num[data-target], [data-count]');
    if (!nodes.length) return;
    function run(el) {
      var target = parseFloat(el.getAttribute('data-target') || el.getAttribute('data-count')) || 0;
      var dec = (String(target).split('.')[1] || '').length;
      var dur = 1500, start = null;
      function tick(t) {
        if (!start) start = t;
        var p = Math.min((t - start) / dur, 1);
        var val = target * (1 - Math.pow(1 - p, 3));
        el.textContent = val.toFixed(dec);
        if (p < 1) requestAnimationFrame(tick);
        else el.textContent = target.toFixed(dec);
      }
      requestAnimationFrame(tick);
    }
    if (reduce || !('IntersectionObserver' in window)) {
      nodes.forEach(run); return;
    }
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (en.isIntersecting) { run(en.target); io.unobserve(en.target); }
      });
    }, { threshold: 0.4 });
    nodes.forEach(function (n) { io.observe(n); });
  }

  /* ---------- 启动 ---------- */
  function boot() {
    initReveal();
    initRipple();
    initCountUp();
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
