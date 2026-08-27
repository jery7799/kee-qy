/* KEE 产品详情图片 lightbox（点击放大/缩放/拖拽）*/
(function(){
  if (window.__kbLbInited) return; window.__kbLbInited = 1;
  var SELECTOR = '.detail-hero img, .sh-model .tab-panel img, .cert-grid img';

  function build(){
    var lb = document.createElement('div');
    lb.id = 'kb-lightbox';
    lb.innerHTML =
      '<button class="kb-lb-close" aria-label="关闭" type="button">×</button>' +
      '<div class="kb-lb-stage"><img class="kb-lb-img" alt=""></div>' +
      '<div class="kb-lb-tip">双指/滚轮缩放 · 拖拽移动 · 双击放大 · 点击空白关闭</div>';
    document.body.appendChild(lb);

    var img = lb.querySelector('.kb-lb-img');
    var closeBtn = lb.querySelector('.kb-lb-close');
    var stage = lb.querySelector('.kb-lb-stage');
    var scale = 1, tx = 0, ty = 0;
    var drag = null;
    var pinch = { active: false, lastDist: 0 };

    function apply(){
      img.style.transform = 'translate(' + tx + 'px,' + ty + 'px) scale(' + scale + ')';
    }
    function clamp(v, a, b){ return Math.max(a, Math.min(b, v)); }
    function reset(){ scale = 1; tx = 0; ty = 0; apply(); }
    function open(src, alt){
      img.src = src; img.alt = alt || '';
      reset();
      lb.classList.add('open');
      document.body.style.overflow = 'hidden';
    }
    function closeFn(){
      lb.classList.remove('open');
      img.src = '';
      document.body.style.overflow = '';
    }

    closeBtn.addEventListener('click', function(e){ e.stopPropagation(); closeFn(); });
    lb.addEventListener('click', function(e){
      if (e.target === lb || e.target === stage) closeFn();
    });

    // 滚轮缩放（桌面）
    img.addEventListener('wheel', function(e){
      e.preventDefault();
      var d = -e.deltaY * 0.0025;
      scale = clamp(scale * (1 + d), 0.5, 8);
      apply();
    }, { passive: false });

    // 双击放大/复位
    img.addEventListener('dblclick', function(e){
      e.preventDefault();
      if (scale > 1.01){ reset(); }
      else { scale = 2; apply(); }
    });

    // 指针拖拽（桌面 + 移动单指）
    img.addEventListener('pointerdown', function(e){
      if (scale <= 1.01) return;
      drag = { x: e.clientX, y: e.clientY, tx: tx, ty: ty };
      try { img.setPointerCapture(e.pointerId); } catch(_){}
    });
    img.addEventListener('pointermove', function(e){
      if (!drag) return;
      tx = drag.tx + (e.clientX - drag.x);
      ty = drag.ty + (e.clientY - drag.y);
      apply();
    });
    function endDrag(){ drag = null; }
    img.addEventListener('pointerup', endDrag);
    img.addEventListener('pointercancel', endDrag);
    img.addEventListener('pointerleave', endDrag);

    // 双指 pinch 缩放（移动）
    lb.addEventListener('touchstart', function(e){
      if (e.touches.length === 2){
        pinch.active = true;
        pinch.lastDist = Math.hypot(
          e.touches[0].clientX - e.touches[1].clientX,
          e.touches[0].clientY - e.touches[1].clientY);
      }
    }, { passive: true });
    lb.addEventListener('touchmove', function(e){
      if (pinch.active && e.touches.length === 2){
        e.preventDefault();
        var d = Math.hypot(
          e.touches[0].clientX - e.touches[1].clientX,
          e.touches[0].clientY - e.touches[1].clientY);
        var r = d / Math.max(pinch.lastDist, 1);
        scale = clamp(scale * r, 0.5, 8);
        pinch.lastDist = d;
        apply();
      }
    }, { passive: false });
    lb.addEventListener('touchend', function(){
      pinch.active = false;
    });

    // 触发绑定：代理 click
    document.addEventListener('click', function(e){
      var t = e.target;
      if (t && t.matches && t.matches(SELECTOR)){
        // 排除被禁用/无 src 的图
        var src = t.getAttribute('src');
        if (!src || src.indexOf('placeholder') >= 0) return;
        e.preventDefault();
        e.stopPropagation();
        open(src, t.alt);
      }
    });

    // ESC 关闭
    document.addEventListener('keydown', function(e){
      if (e.key === 'Escape' && lb.classList.contains('open')) closeFn();
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', build);
  else build();
})();