# -*- coding: utf-8 -*-
"""启英 KEE 官网生成器 —— 参考运昌 B2B 范式，全站原创
首页 / 产品中心(11系列+产品页) / 关于我们 / 企业优势 / 应用案例 / 新闻 / 联系
"""
import os
import json
import datetime

BUILD_TS = datetime.datetime.now().strftime("%Y%m%d%H%M%S")

BASE = r"C:/WORKBUDDY/电商/kee_qy_new"

# ===================== 公共数据 =====================
SITE = {
    "tel1": "13712894698",
    "email": "panjie@kee-qy.com",
    "addr": "广东省东莞市寮步镇沿河南路11号松湖智谷科技产业园2栋（F2栋）402室",
    "company": "东莞市启英机械设备有限公司",
    "brand": "KEE 启英",
    # 百度地图 JS API AK（免费）：去 https://lbsyun.baidu.com 控制台 → 创建应用 → 应用类型选「浏览器端」
    # 把拿到的 AK 填到下面；若在百度控制台启用了「安全密钥」，把密钥也填到 baidu_sk，否则留空
    # 本地预览：应用「Referer 白名单」先设成 * ；上线后再改为 kee-qy.com
    "baidu_ak": "VBJjAuUOohMs8wd2ErGVZ83Lr9lVHeHX",
    "baidu_sk": "",
    # 询价表单后端开关：False=本地预览走前端模拟（不请求PHP）；True=上线后真实提交到 form-handler.php
    # 部署到 kee-qy.com 前把此项改为 True，并上传 form-handler.php、填好 SMTP 授权码
    "form_live": False,
}

NAV = [
    ("index.html", "首页", []),
    ("about/index.html", "关于我们", []),
    ("products/sf-sigan-quanfengbi/index.html", "产品中心", [
        ("products/sf-sigan-quanfengbi/index.html", "全封闭丝杆模组"),
        ("products/pf-pidai-quanfengbi/index.html", "全封闭皮带模组"),
        ("products/sh-sigan-banfengbi/index.html", "半封闭丝杆模组"),
        ("products/ph-pidai-banfengbi/index.html", "半封闭皮带模组"),
        ("products/kee-w-ouggui/index.html", "欧规同步带模组"),
        ("products/neiqian-mozu/index.html", "内嵌模组"),
        ("products/kk-mozu/index.html", "KK模组"),
        ("products/diangang/index.html", "电缸"),
        ("products/chilun-chitiao/index.html", "齿轮齿条模组"),
        ("products/zhixian-dianji/index.html", "直线电机"),
        ("products/feibiaozidonghua/index.html", "非标自动化设备"),
    ]),
    ("advantage/index.html", "资料下载", []),
    ("news/company.html", "新闻资讯", []),
    ("contact/index.html", "联系我们", []),
]

def _toggle_js():
    """汉堡菜单 + 首页 hero 轮播 + 滚动 header 状态切换"""
    return (
        '<script>'
        # 汉堡菜单
        'function toggleNav(){'
        'var n=document.querySelector(".nav");'
        'var b=document.querySelector(".nav-toggle");'
        'if(n)n.classList.toggle("open");'
        'if(b)b.classList.toggle("active");'
        'document.body.classList.toggle("nav-open");'
        '}'
        # 通用轮播（支持 .banner 和 .gallery 两个容器）
        'function initCarousel(scope){'
        'var root=scope||document;'
        'var slides=root.querySelectorAll(".slide");'
        'var pageNum=root.querySelector(".page-num b");'
        'var lines=root.querySelectorAll(".lines .line");'
        'if(slides.length<2)return;'
        'var total=slides.length;'
        'var DUR=5000;'
        'var idx=0;'
        'var progTimer=null;'
        'var slideTimer=null;'
        'function startProgress(i){'
        'if(progTimer)clearInterval(progTimer);'
        'for(var j=0;j<lines.length;j++){'
        'lines[j].style.transition="none";'
        'lines[j].style.setProperty("--p", j<i ? "100%" : "0%");'
        '}'
        'var start=Date.now();'
        'progTimer=setInterval(function(){'
        'var t=Math.min((Date.now()-start)/DUR,1);'
        'lines[i].style.setProperty("--p",(t*100)+"%");'
        'if(t>=1)clearInterval(progTimer);'
        '},50);'
        '}'
        'function show(i){'
        'for(var j=0;j<total;j++){slides[j].classList.toggle("active",j===i);}'
        'if(pageNum)pageNum.textContent=i+1;'
        'idx=i;'
        'startProgress(i);'
        '}'
        'function next(){show((idx+1)%total);}'
        'function prev(){show((idx-1+total)%total);}'
        'function restartAuto(){if(slideTimer)clearInterval(slideTimer);slideTimer=setInterval(next,DUR);}'
        'var prevBtn=root.querySelector(".prev");'
        'var nextBtn=root.querySelector(".next");'
        'if(prevBtn)prevBtn.addEventListener("click",function(){prev();restartAuto();});'
        'if(nextBtn)nextBtn.addEventListener("click",function(){next();restartAuto();});'
        'startProgress(0);'
        'slideTimer=setInterval(next,DUR);'
        '}'
        # 滚动后 header 切白底
        'function initScrollHeader(){'
        'var h=document.querySelector(".header");'
        'if(!h)return;'
        'var fn=function(){'
        'if(window.scrollY>60){h.classList.add("scrolled");}else{h.classList.remove("scrolled");}'
        '};'
        'window.addEventListener("scroll",fn);fn();'
        '}'
        # 返回顶部按钮
        'function initBackTop(){'
        'var bt=document.querySelector(".back-top");'
        'if(!bt)return;'
        'function fn(){'
        'if(window.scrollY>300){bt.classList.add("show");}else{bt.classList.remove("show");}'
        '}'
        'window.addEventListener("scroll",fn);fn();'
        'bt.addEventListener("click",function(){'
        'window.scrollTo({top:0,behavior:"smooth"});'
        '});'
        '}'
        # 页内子导航：平滑滚动 + 滚动联动高亮
        'function initSubNav(){'
        'var nav=document.querySelector(".sub-nav");'
        'if(!nav)return;'
        'var links=nav.querySelectorAll("a");'
        'if(!links.length)return;'
        'var items=[];'
        'links.forEach(function(a){'
        'var href=a.getAttribute("href")||"";'
        'var m=href.match(/#(.+)$/);'
        'if(m){items.push({id:m[1],a:a});}'
        'a.addEventListener("click",function(e){'
        'var h=a.getAttribute("href")||"";'
        'var mm=h.match(/#(.+)$/);'
        'if(!mm)return;'
        'var el=document.getElementById(mm[1]);'
        'if(!el)return;'
        'e.preventDefault();'
        'var headerH=document.querySelector(".header")?document.querySelector(".header").offsetHeight:64;'
        'var navH=nav.offsetHeight;'
        'var y=el.getBoundingClientRect().top+window.scrollY-headerH-navH-16;'
        'window.scrollTo({top:y,behavior:"smooth"});'
        '});'
        '});'
        'function setActive(){'
        'var headerH=document.querySelector(".header")?document.querySelector(".header").offsetHeight:64;'
        'var navH=nav.offsetHeight;'
        'var offset=headerH+navH+20;'
        'var cur=null;'
        'for(var i=items.length-1;i>=0;i--){'
        'var el=document.getElementById(items[i].id);'
        'if(el && el.getBoundingClientRect().top<=offset){cur=items[i].a;break;}'
        '}'
        'links.forEach(function(a){a.classList.remove("active");});'
        'if(!cur && items.length && window.scrollY < 200){cur=items[0].a;}'
        'if(cur)cur.classList.add("active");'
        '}'
        'window.addEventListener("scroll",setActive,{passive:true});'
        'setActive();'
        '}'
        # 服务行业切换
        'function initIndustries(){'
        'var btns=document.querySelectorAll(".industry-btn");'
        'var texts=document.querySelectorAll(".industry-text");'
        'var hero=document.querySelector(".industries-hero");'
        'if(!btns.length||!hero)return;'
        'for(var i=0;i<btns.length;i++){'
        '(function(btn,idx){'
        'btn.addEventListener("click",function(){'
        'for(var j=0;j<btns.length;j++){btns[j].classList.remove("is-active");if(texts[j])texts[j].classList.remove("is-active");}'
        'btn.classList.add("is-active");'
        'if(texts[idx])texts[idx].classList.add("is-active");'
        'hero.style.backgroundImage="url(\'"+btn.getAttribute("data-image")+"\')";'
        '});'
        '})(btns[i],i);'
        '}'
        '}'
        # 数字滚动动画：从 0 快速变化到目标值（ease-out 缓动）
        'function initCountUp(){'
        'var nums=document.querySelectorAll(\".stats-num .num[data-target]\");'
        'if(!nums.length)return;'
        'var played=new WeakSet();'
        'function easeOut(t){return 1-Math.pow(1-t,3);}'
        'function play(el){'
        'var target=parseInt(el.getAttribute(\"data-target\"),10);'
        'var dur=1000;'
        'var start=Date.now();'
        'function step(){'
        'var t=Math.min((Date.now()-start)/dur,1);'
        'var v=Math.floor(easeOut(t)*target);'
        'el.textContent=v>=1000?v.toLocaleString():v;'
        'if(t<1)requestAnimationFrame(step);'
        'else el.textContent=target.toLocaleString();'
        '}'
        'requestAnimationFrame(step);'
        '}'
        'var io=new IntersectionObserver(function(es){'
        'es.forEach(function(en){'
        'if(en.isIntersecting&&!played.has(en.target)){'
        'played.add(en.target);'
        'play(en.target);'
        '}'
        '});'
        '},{threshold:.3});'
        'nums.forEach(function(n){io.observe(n);});'
        '}'
        # DOM ready
        'document.addEventListener("DOMContentLoaded",function(){'
        'var b=document.querySelector(".nav-toggle");'
        'if(b)b.addEventListener("click",toggleNav);'
        'initCarousel(document.querySelector(".banner"));'
        'initCarousel(document.querySelector(".gallery"));'
        'initScrollHeader();'
        'initCountUp();'
        'initBackTop();'
        'initIndustries();'
        'initSubNav();'
        '});'
        '</script>'
    )

def _jsonld_org(prefix=""):
    """全站 Organization 结构化数据（百度 + AI 搜索识别公司实体）"""
    return f'''<script type="application/ld+json">{{
"@context": "https://schema.org",
"@type": "Organization",
"name": "东莞市启英机械设备有限公司",
"alternateName": "KEE启英",
"url": "https://www.kee-qy.com/",
"logo": "{prefix}images/logo-kee.svg",
"foundingDate": "2012",
"description": "东莞市启英机械设备有限公司专业生产直线模组、滑台模组、十字模组、龙门架模组、多轴滑台、点胶机及非标自动化设备，自有精密加工设备，支持非标定制。",
"contactPoint": {{
"@type": "ContactPoint",
"telephone": "+86-137-1289-4698",
"contactType": "sales",
"areaServed": "CN",
"availableLanguage": "zh-CN"
}},
"email": "panjie@kee-qy.com",
"address": {{
"@type": "PostalAddress",
"streetAddress": "寮步镇沿河南路11号松湖智谷科技产业园2栋（F2栋）402室",
"addressLocality": "东莞市",
"addressRegion": "广东省",
"postalCode": "523000",
"addressCountry": "CN"
}},
"knowsAbout": ["直线模组", "丝杆模组", "皮带模组", "KK模组", "电缸", "直线电机", "非标自动化设备"]
}}</script>'''

def _jsonld_breadcrumb(items):
    """面包屑结构化数据 items=[(name,url),...]"""
    elems = []
    for i, (name, url) in enumerate(items, 1):
        item = f'{{"@type":"ListItem","position":{i},"name":"{name}"'
        if url:
            item += f',"item":"{url}"'
        elems.append(item + '}')
    return f'''<script type="application/ld+json">{{
"@context": "https://schema.org",
"@type": "BreadcrumbList",
"itemListElement": [{','.join(elems)}]
}}</script>'''

def _jsonld_product(name, models, prefix=""):
    """产品系列结构化数据"""
    offers = []
    for m in models:
        offers.append(f'{{"@type":"Offer","itemOffered":{{"@type":"Product","name":"{m}模组"}}}}')
    return f'''<script type="application/ld+json">{{
"@context": "https://schema.org",
"@type": "Product",
"name": "{name}",
"brand": {{"@type":"Brand","name":"KEE启英"}},
"manufacturer": {{"@type":"Organization","name":"东莞市启英机械设备有限公司"}},
"description": "KEE启英{name}，精密传动定位解决方案，支持非标定制。",
"category": "工业自动化/直线模组",
"offers": {{
"@type": "AggregateOffer",
"offerCount": {len(models)},
"availability": "https://schema.org/InStock",
"offers": [{','.join(offers[:5])}]
}}
}}</script>'''

def header(cur="", prefix="", seo=None, body_class="", logo_src=""):
    """生成头部（含导航，cur 标记当前页，prefix 为相对路径前缀，seo 为页面 SEO 数据）
    seo = {title, desc, keywords, jsonld: [list], canonical, og_image}
    """
    logo_src = logo_src or f"{prefix}images/logo-kee-home.png"
    if not logo_src.startswith("http") and not logo_src.startswith(prefix):
        logo_src = prefix + logo_src
    if seo is None:
        seo = {}
    page_title = seo.get("title", PAGE_TITLE)
    page_desc = seo.get("desc", PAGE_DESC)
    page_kw = seo.get("keywords", "")
    canonical = seo.get("canonical", "")
    og_image = seo.get("og_image", f"{prefix}images/placeholder-banner.svg")
    jsonld = seo.get("jsonld", [])
    nav_li = []
    for href, name, sub in NAV:
        if sub:
            # 产品中心：当前在任一系列/详情页时高亮
            cls = ' class="active"' if cur.startswith("products/") else ""
            sub_html = "<ul class=\"submenu\">" + "".join(
                f'<li><a href="{prefix}{sh}">{sn}</a></li>' for sh, sn in sub
            ) + "</ul>"
            nav_li.append(f'<li{cls}><a href="{prefix}{href}">{name}</a>{sub_html}</li>')
        else:
            # 新闻资讯：公司新闻/行业动态/案例详情 任一子页都高亮主导航
            is_active = href == cur or (href.startswith("news/") and cur.startswith("news/"))
            cls = ' class="active"' if is_active else ""
            nav_li.append(f'<li{cls}><a href="{prefix}{href}">{name}</a></li>')
    jsonld_html = "\n".join(jsonld) + "\n" + _jsonld_org(prefix)
    og_html = ""
    if seo:
        og_html = f'''<meta property="og:type" content="website">
<meta property="og:title" content="{page_title}">
<meta property="og:description" content="{page_desc[:120]}">
<meta property="og:image" content="{og_image}">
<meta property="og:locale" content="zh_CN">'''
    canonical_html = f'<link rel="canonical" href="{canonical}">' if canonical else ""
    kw_html = f'<meta name="keywords" content="{page_kw}">' if page_kw else ""
    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{page_title}</title>
<meta name="description" content="{page_desc}">
{kw_html}
{canonical_html}
{og_html}
<link rel="stylesheet" href="{prefix}css/style.css?v={BUILD_TS}">
{jsonld_html}
{_toggle_js()}
</head>
<body{(' class="' + body_class + '"') if body_class else ''}>
<header class="header">
  <div class="container">
    <a href="{prefix}index.html" class="logo">
      <img src="{logo_src}" alt="KEE 启英机械" class="logo-img">
      <span class="logo-text">启英机械</span>
    </a>
    <nav aria-label="主导航"><ul class="nav"><li class="search-mobile"><form class="search-box" role="search" action="{prefix}search.html" method="get">
      <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
      <input type="search" name="q" placeholder="输入产品关键词" aria-label="站内搜索">
    </form></li>{''.join(nav_li)}</ul></nav>
    <form class="search-box" role="search" action="search.html" method="get">
      <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
      <input type="search" name="q" placeholder="输入产品关键词" aria-label="站内搜索">
    </form>
    <button class="nav-toggle" aria-label="菜单"><span></span><span></span><span></span></button>
  </div>
</header>
'''

def footer(prefix=""):
    return f'''<footer class="footer">
  <div class="container">
    <div class="grid">
      <div>
        <h4>{KEE_NAME}</h4>
        <p>东莞市启英机械设备有限公司成立于2012年，主营直线模组、十字模组、龙门架模组、多轴滑台、点胶机及非标自动化设备，拥有自有CNC加工中心、数控铣床/车床、磨床、钻床、线切割、研磨机等全套精密加工设备。</p>
      </div>
      <div>
        <h4>产品中心</h4>
        <a href="{prefix}products/sf-sigan-quanfengbi/index.html">全封闭丝杆模组</a>
        <a href="{prefix}products/pf-pidai-quanfengbi/index.html">全封闭皮带模组</a>
        <a href="{prefix}products/sh-sigan-banfengbi/index.html">半封闭丝杆模组</a>
        <a href="{prefix}products/ph-pidai-banfengbi/index.html">半封闭皮带模组</a>
        <a href="{prefix}products/kee-w-ouggui/index.html">欧规同步带模组</a>
        <a href="{prefix}products/neiqian-mozu/index.html">内嵌模组</a>
        <a href="{prefix}products/kk-mozu/index.html">KK模组</a>
        <a href="{prefix}products/diangang/index.html">电缸</a>
        <a href="{prefix}products/chilun-chitiao/index.html">齿轮齿条模组</a>
        <a href="{prefix}products/zhixian-dianji/index.html">直线电机</a>
        <a href="{prefix}products/feibiaozidonghua/index.html">非标自动化设备</a>
      </div>
      <div>
        <h4>联系方式</h4>
        <a href="tel:{SITE['tel1']}">电话：{SITE['tel1']}（潘小姐）</a>
        <a href="mailto:{SITE['email']}">邮箱：{SITE['email']}</a>
        <a>地址：{SITE['addr']}</a>
      </div>
      <div class="qr-col">
        <h4>关注我们</h4>
        <div class="qr-box">
          <img src="{prefix}images/qrcode.jpg" alt="微信二维码">
          <p>扫描二维码 · 加微信咨询</p>
        </div>
      </div>
    </div>
    <div class="copyright">© 2012-2026 {SITE['company']} 版权所有 · 备案号：粤ICP备XXXXXXXX号</div>
  </div>
</footer>
</body>
</html>'''

def wrap(body, cur="", prefix="", seo=None, body_class="", logo_src=""):
    back_top = f'''<button class="back-top" aria-label="返回顶部" title="返回顶部"><span class="bt-inner"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M6 11l6-6 6 6"/></svg></span></button>'''
    return header(cur, prefix, seo, body_class, logo_src) + body + back_top + footer(prefix)

# ===================== 首页 =====================
def index():
    series_cards = ""
    sdata = [
        ("products/sf-sigan-quanfengbi/index.html", "series-sf.jpg", "全封闭丝杆模组", "丝杆驱动 · 全封闭钢带防护"),
        ("products/pf-pidai-quanfengbi/index.html", "pf100.png", "全封闭皮带模组", "皮带驱动 · 全封闭防护"),
        ("products/sh-sigan-banfengbi/index.html", "series-sh.jpg", "半封闭丝杆模组", "丝杆驱动 · 半封闭结构"),
        ("products/ph-pidai-banfengbi/index.html", "series-ph.jpg", "半封闭皮带模组", "皮带驱动 · 高性价比"),
        ("products/kee-w-ouggui/index.html", "series-kee-w.png", "欧规同步带模组", "欧规线轨 · 同步带传动"),
        ("products/neiqian-mozu/index.html", "series-neiqian.jpg", "内嵌模组", "轨道内嵌 · 紧凑型设计"),
        ("products/kk-mozu/index.html", "prod-kk.svg", "KK模组", "滚珠丝杆 · 高精度定位"),
        ("products/diangang/index.html", "prod-diangang.svg", "电缸", "电动执行 · 替代气缸"),
        ("products/chilun-chitiao/index.html", "prod-chilun.svg", "齿轮齿条模组", "长行程 · 重载传动"),
        ("products/zhixian-dianji/index.html", "prod-dianji.svg", "直线电机", "直驱 · 超高速度精度"),
        ("products/feibiaozidonghua/index.html", "prod-feibiao.svg", "非标自动化设备", "按需定制 · 整线方案"),
    ]
    for href, img, name, desc in sdata:
        series_cards += f'''<a href="{href}" class="product-card"><div class="pic"><img src="images/{img}" alt="{name}"></div><div class="name">{name}</div><div class="desc">{desc}</div></a>'''

    adv_grid = ""
    adv_data = []
    adv_icons = {}

    # 案例：INDUSTRIES SERVED（6 个行业，图片/文字切换，按钮中文）
    case_areas = [
        ("3C产业", "images/industry-3c.jpg", "3C产品制造商（手机、电脑、平板、蓝牙耳机）及相关设备企业。为组装、检测、包装产线提供可配置解决方案。",
         '<rect x="7" y="7" width="10" height="10" rx="1.5"/><path d="M12 7V2M12 22v-5M7 12H2M22 12h-5M9.5 9.5h5v5h-5z"/>'),
        ("新能源", "images/industry-new-energy.jpg", "动力电池、消费电池、储能电池等新能源设备制造商。为新能源机械提供精密传动部件。",
         '<path d="M13 2L4 14h6l-1 8 9-12h-6l1-8z"/>'),
        ("汽车", "images/industry-automotive.jpg", "汽车、汽车零部件及相关设备制造商。可配置的选项与材料确保您的装配需求得到满足。",
         '<path d="M5 16l1.5-4.5A2 2 0 0 1 8.4 10h7.2a2 2 0 0 1 1.9 1.5L19 16"/><rect x="3" y="16" width="18" height="4" rx="1"/><circle cx="7.5" cy="20" r="1.5"/><circle cx="16.5" cy="20" r="1.5"/>'),
        ("半导体", "images/industry-semiconductor.jpg", "半导体设备、芯片封装测试、LED制造企业。为晶圆搬运与键合设备提供精密部件。",
         '<rect x="8" y="8" width="8" height="8" rx="1"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/>'),
        ("医疗", "images/industry-medical.jpg", "医疗器械、诊断设备、药品包装制造商。为洁净室环境提供精密模组。",
         '<path d="M12 20s-7-4.5-9.5-9C.8 8 2.5 5 5.5 5c2 0 3.5 1.2 4.5 3 1-1.8 2.5-3 4.5-3 3 0 4.7 3 3 6-2.5 4.5-9.5 9-9.5 9z"/><path d="M3 12h4l2-3 3 5 2-2h3"/>'),
        ("物流", "images/industry-logistics.jpg", "自动化仓储、分拣系统、包装线及托盘搬运设备制造商。高速稳定传动是关键。",
         '<path d="M3 7l9-4 9 4v10l-9 4-9-4V7z"/><path d="M3 7l9 4 9-4M12 11v10"/>'),
    ]
    case_btns = ""
    case_texts = ""
    for i, (name, img, desc, icon) in enumerate(case_areas):
        active = " is-active" if i == 0 else ""
        case_btns += f'''<button class="industry-btn{active}" type="button" data-name="{name}" data-image="{img}" data-desc="{desc}"><i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{icon}</svg></i><span>{name}</span></button>'''
        case_texts += f'''<div class="industry-text{active}" data-text="{name}"><h3><span class="idx">0{i+1}</span>{name}</h3><p>{desc}</p></div>'''

    news_html = ""
    # 首页新闻资讯：直接复用真实新闻数据（公司新闻 / 行业动态 / 应用案例）
    # 合并后按日期倒序，取前 2 条有图作为左侧大卡，其余作为右侧标题列表
    _real_news = []
    for c in COMPANY_NEWS_DATA:
        _real_news.append(("news/news-%s.html" % c["slug"], c["title"], c["date"], c.get("image"), c.get("summary", "")))
    for n in INDUSTRY_NEWS_DATA:
        _real_news.append(("news/industry-%s.html" % n["slug"], n["title"], n["date"], n.get("image"), n.get("summary", "")))
    for it in CASE_DATA:
        _real_news.append(("news/case-%s.html" % it["slug"], it["title"], it["year"] + "-01-01", it.get("image"), it.get("summary", "")))
    _real_news.sort(key=lambda x: x[2], reverse=True)  # 最新在上
    _featured = [x for x in _real_news if x[3]][:2]     # 前 2 条有图作大卡
    _rest = [x for x in _real_news if x not in _featured][:5]  # 其余最新前 5 条作列表（数据驱动，加新新闻重跑即自动更新）
    # 左侧大卡（图片 + 摘要 + 日期，链到真实详情页）
    featured_html = ""
    for href, t, d, img, p in _featured:
        featured_html += f'''<a href="{href}" class="news-feature"><div class="pic"><img src="images/{img}" alt="{t}"></div><div class="body"><h4>{t}</h4><p>{p}</p><div class="meta"><span class="date">{d}</span><span class="more">查看详情 →</span></div></div></a>'''
    # 右侧标题列表（标题 + 日期，链到真实详情页）
    list_html = ""
    for href, t, d, img, p in _rest:
        list_html += f'''<a href="{href}" class="news-link"><h4>{t}</h4><div class="date">{d}</div></a>'''
    news_html = f'''<div class="news-grid"><div class="news-featured">{featured_html}</div><div class="news-list">{list_html}</div></div>'''

    # Hero 主题（与 slide 顺序对应）
    hero_titles = [
        ("精密传动 · 智造未来", "全封闭丝杆模组", "全封闭皮带模组", "半封闭丝杆模组", "欧规同步带模组", "KK模组", "电缸"),
        ("非标定制 · 全流程自有加工", "CNC加工中心", "数控铣床/车床", "精密磨床", "线切割", "研磨设备", "自有产能"),
        ("13年专注 · 直线模组制造", "3C电子装配", "激光切割", "包装搬运", "新能源", "注塑机械", "焊接产线"),
    ]
    hero_items = "".join(f'<span>{kw}</span>' for kw in hero_titles[0][1:])
    body = f'''<div class="banner">
  <div class="slide active" style="background-image:url('images/hero-slide-1.svg')"></div>
  <div class="slide" style="background-image:url('images/hero-slide-2.svg')"></div>
  <div class="slide" style="background-image:url('images/hero-slide-3.svg')"></div>
  <div class="container">
    <div class="hero-text">
      <h2>精密传动 · 智造未来</h2>
      <div class="keywords"><span>全封闭丝杆模组</span><span>全封闭皮带模组</span><span>半封闭丝杆模组</span><span>欧规同步带模组</span><span>KK模组</span><span>电缸</span></div>
      <a href="products/sf-sigan-quanfengbi/index.html" class="btn">了解详情</a>
    </div>
  </div>
  <div class="hero-nav"><div class="container"><button class="prev" aria-label="上一张">‹</button><span class="page-num"><b>1</b><i>/ 3</i></span><div class="lines"><div class="line"></div><div class="line"></div><div class="line"></div></div><button class="next" aria-label="下一张">›</button></div></div>
</div>

<div class="section products">
  <div class="container">
    <div class="section-title"><h3>产品中心</h3><div class="en">PRODUCT CENTER</div><div class="line"></div></div>
    <div class="list">{series_cards}</div>
  </div>
</div>

<div class="section intro">
  <div class="container">
    <div class="section-title"><h3>关于启英</h3><div class="en">ABOUT US</div><div class="line"></div></div>
    <div class="grid">
      <div class="text">
        <p>{SITE['company']}成立于2012年，是集研发、制造、销售于一体的直线模组与自动化设备制造企业。</p>
        <p>公司自有CNC加工中心、数控铣床/车床、磨床、钻床、线切割、研磨机等全套精密加工设备，从零部件加工到整机装配全流程自主完成，品质与交期双可控。</p>
        <p>产品广泛应用于自动化产线、包装搬运、喷涂打印、激光切割、焊接等精密传动定位领域，服务全国众多自动化设备厂商。</p>
        <a href="about/index.html" class="btn intro-btn">了解我们 <span class="arrow">→</span></a>
      </div>
      <div class="video-box">
        <iframe src="https://player.bilibili.com/player.html?bvid=BV13VG367EFA&page=1" scrolling="no" border="0" frameborder="no" framespacing="0" allowfullscreen="true" style="width:100%;aspect-ratio:16/9;border:0;border-radius:8px;box-shadow:0 4px 20px rgba(0,0,0,.12)"></iframe>
      </div>
    </div>
  </div>
</div>

<div class="section stats-section">
  <div class="container">
    <div class="stats-grid">
      <div class="stats-item">
        <div class="stats-num"><span class="num" data-target="2000">0</span><i>㎡</i></div>
        <div class="stats-label">生产基地</div>
      </div>
      <div class="stats-item">
        <div class="stats-num"><span class="num" data-target="14">0</span><i>年</i></div>
        <div class="stats-label">工作经验</div>
      </div>
      <div class="stats-item">
        <div class="stats-num"><span class="num" data-target="14">0</span><i>道</i></div>
        <div class="stats-label">加工生产流程</div>
      </div>
    </div>
  </div>
</div>

<div class="section core">
  <div class="container">
    <div class="section-title"><h3>核心优势</h3><div class="en">CORE ADVANTAGES</div><div class="line"></div></div>
    <div class="core-grid">
      <div class="core-item">
        <div class="core-text">
          <div class="core-num">01</div>
          <h4>拥有自主研发团队及工厂</h4>
          <p>我们致力于为客户提供整体的解决方案及优质的产品和更完善的服务，坚持创新，不断完善和丰富产品系列，并能为特殊使用场合定制产品，最大程度的满足客户的需求，为客户创造最大的效益。</p>
        </div>
        <div class="core-img"><img src="images/factory-2.jpg" alt="自主研发工厂"></div>
      </div>
      <div class="core-item reverse">
        <div class="core-text">
          <div class="core-num">02</div>
          <h4>7S 品质管理</h4>
          <p>公司一直在强化品质管理，现已实行 7S 管理，工作环境和员工意识得到了极大提升，并且积极推行 ISO9001 品质管理体系，具有整套完善的品质管理流程，严格把控每一道工序。</p>
        </div>
        <div class="core-img"><img src="images/factory-3.jpg" alt="品质管理"></div>
      </div>
      <div class="core-item">
        <div class="core-text">
          <div class="core-num">03</div>
          <h4>应用行业广泛</h4>
          <p>产品均已在产品加工、玻璃磨削、电子装配、产品检测、码垛搬运、木工机械、包装机械、纺织家居等行业广泛应用，深得客户信赖。</p>
        </div>
        <div class="core-img"><img src="images/factory-4.jpg" alt="应用行业"></div>
      </div>
      <div class="core-item reverse">
        <div class="core-text">
          <div class="core-num">04</div>
          <h4>产品系列丰富</h4>
          <p>公司目前开发的产品主要有直线模组滑台、单轴机器人、组合式直线机器人、精密同步/步进电缸、工业四六轴机器人、桌面型点胶机、全自动三维点胶机、焊锡锁螺丝机、冲床机械手、车床机械手、桁架机械手等系列产品。</p>
        </div>
        <div class="core-img"><img src="images/factory-5.jpg" alt="产品系列"></div>
      </div>
    </div>
  </div>
</div>

<div class="case" id="industries">
  <div class="industries-hero" style="background-image:url('images/industry-3c.jpg')">
    <div class="industries-overlay"></div>
    <div class="container industries-inner">
      <h2 class="industries-title">应用领域</h2>
      <p class="industries-sub">满足不同行业、不同场景的定制需求</p>
      <div class="industry-texts">{case_texts}</div>
      <div class="industry-switch">{case_btns}</div>
    </div>
  </div>
</div>

<div class="section news">
  <div class="container">
    <div class="section-title"><h3>新闻资讯</h3><div class="en">NEWS</div><div class="line"></div></div>
    {news_html}
  </div>
</div>'''
    seo = {
        "title": "KEE启英厂家_丝杆模组_皮带模组_十字模组_龙门架模组_非标自动化-东莞市启英机械设备有限公司",
        "desc": "东莞市启英机械设备有限公司专业生产直线模组、滑台模组、十字模组、龙门架模组、多轴滑台、点胶机及非标自动化设备，自有精密加工设备，支持非标定制，欢迎咨询。",
        "keywords": "直线模组,丝杆模组,皮带模组,KK模组,电缸,直线电机,十字模组,龙门架模组,非标自动化,启英机械",
        "canonical": "https://www.kee-qy.com/",
        "og_image": "images/placeholder-banner.svg",
        "jsonld": [_jsonld_breadcrumb([("首页", "https://www.kee-qy.com/")])],
    }
    return wrap(body, "index.html", seo=seo, body_class="home", logo_src="images/logo-kee-home.png")

# ===================== 产品中心总览 =====================
def series_nav(cur, prefix):
    """产品中心系列分类导航：胶囊药丸样式，点击切换到对应分类页面"""
    items = ""
    for key, (name, *_ ) in SERIES.items():
        cls = ' class="active"' if key == cur else ""
        items += f'<a{cls} href="{prefix}{key}/index.html">{name}</a>'
    return f'<div class="series-nav">{items}</div>'

def sub_nav(items, cur_id="", prefix=""):
    """页内子板块横向导航条（与 series-nav 样式相同，链接为 #anchor）"""
    links = ""
    for k, label in items:
        cls = ' class="active"' if k == cur_id else ""
        href = f'{prefix}index.html#{k}' if prefix else f'#{k}'
        links += f'<a{cls} href="{href}">{label}</a>'
    return f'<div class="sub-nav">{links}</div>'

def news_nav(cur):
    """新闻资讯分类导航：胶囊药丸样式，点击切换到对应分类页面（产品中心同款）"""
    items = [("company", "公司新闻"), ("industry", "行业动态")]
    links = ""
    for key, label in items:
        cls = ' class="active"' if key == cur else ""
        links += f'<a{cls} href="{key}.html">{label}</a>'
    return f'<div class="series-nav news-tab">{links}</div>'

def products_index():
    """已废弃：产品中心总览页已删除，主导航默认进入全封闭丝杆模组分类页"""
    return ""

# ===================== 系列页生成 =====================
SERIES = {
    "sf-sigan-quanfengbi": ("全封闭丝杆模组", "prod-sf.svg", ["SF-60", "SF-80", "SF-100", "SF-120", "SF-140", "SF-170", "SF-220"],
        "丝杆驱动、全封闭钢带防护，适用于CNC加工、激光切割、注塑机械等粉尘环境。型号按宽度60-220mm，行程可按需定制。"),
    "pf-pidai-quanfengbi": ("全封闭皮带模组", "prod-pf.svg", ["PF-60", "PF-80", "PF-100", "PF-120", "PF-140", "PF-170", "PF-220"],
        "皮带驱动、全封闭防护，高速度长行程，适用于搬运、上下料等高速应用。"),
    "sh-sigan-banfengbi": ("半封闭丝杆模组", "prod-sh.svg", ["SH-60", "SH-80", "SH-100", "SH-120", "SH-140", "SH-170", "SH-220"],
        "丝杆驱动、半封闭结构，通用性强、性价比高，是自动化设备应用最广泛的模组类型。"),
    "ph-pidai-banfengbi": ("半封闭皮带模组", "prod-ph.svg", ["PH-60", "PH-80", "PH-100", "PH-120", "PH-140", "PH-170", "PH-220"],
        "皮带驱动、半封闭结构，高速度高效率，适用于轻负载高速搬运场景。"),
    "kee-w-ouggui": ("欧规同步带模组", "prod-kee-w.svg", ["KEE-W40", "KEE-W45", "KEE-W50", "KEE-W60", "KEE-L80", "KEE-H80", "KEE-Z80"],
        "欧规线轨+同步带传动，高精度轻负载，适用于电子装配、检测等精密应用。"),
    "neiqian-mozu": ("内嵌模组", "prod-neiqian.svg", ["KEE40G", "KEE50G", "KEE80G", "KEE120G"],
        "轨道内嵌式结构，紧凑型设计，节省安装空间，适用于狭小空间精密定位。"),
    "kk-mozu": ("KK模组", "prod-kk.svg", ["KK30", "KK40", "KK50", "KK60", "KK80", "KK86", "KK100", "KK130"],
        "滚珠丝杆驱动，高精度定位，规格齐全，广泛应用于各种精密自动化设备。"),
    "diangang": ("电缸", "prod-diangang.svg", ["KEE-DG40", "KEE-DG50", "KEE-DG60", "KEE-DG80"],
        "电动执行器替代气缸，位置、速度、推力可控，节能环保，适用于精密压力与定位控制。"),
    "chilun-chitiao": ("齿轮齿条模组", "prod-chilun.svg", ["KEE-R140", "KEE-R170", "KEE-R220"],
        "齿轮齿条传动，长行程重载应用，适用于大型龙门设备、桁架机械手。"),
    "zhixian-dianji": ("直线电机", "prod-dianji.svg", ["KEE-LM120", "KEE-LM140", "KEE-LM170"],
        "直驱电机，无背隙、超高速度与精度，适用于高速高精度点位运动。"),
    "feibiaozidonghua": ("非标自动化设备", "prod-feibiao.svg", ["双头双工位点胶平台", "双列输送机"],
        "按需定制，提供双头双工位点胶平台、双列输送机等整线自动化设备解决方案。"),
}

# 各系列型号对应的真实渲染图（images/ 下），未列出的型号用占位图 placeholder-product.svg
SERIES_MODEL_IMAGES = {
    "sf-sigan-quanfengbi": {
        "SF-60": "sf-60.png",
        "SF-100": "sf-100.png",
        "SF-120": "sf-120.png",
        "SF-140": "sf-140.png",
        "SF-170": "sf-170.png",
        "SF-220": "sf-220.png",
    },
    "pf-pidai-quanfengbi": {
        "PF-100": "pf-100.png",
        "PF-140": "pf-140.png",
        "PF-170": "pf-170.png",
    },
    "sh-sigan-banfengbi": {
        "SH-60": "sh-60.png",
        "SH-80": "sh-80.png",
        "SH-100": "sh-100.png",
        "SH-120": "sh-120.png",
        "SH-140": "sh-140.png",
        "SH-170": "sh-170.png",
        "SH-220": "sh-220.png",
    },
    "ph-pidai-banfengbi": {
        "PH-80": "ph-80.png",
        "PH-100": "ph-100.png",
        "PH-120": "ph-120.png",
        "PH-140": "ph-140.png",
        "PH-170": "ph-170.png",
        "PH-220": "ph-220.png",
    },
    "kee-w-ouggui": {
        "KEE-W40": "kee-w40.png",
        "KEE-W45": "kee-w45.png",
        "KEE-W50": "kee-w50.png",
        "KEE-W60": "kee-w60.png",
        "KEE-L80": "kee-l80.png",
        "KEE-H80": "kee-h80.png",
        "KEE-Z80": "kee-z80.png",
    },
    "feibiaozidonghua": {
        "双头双工位点胶平台": "feibiao-dianjiao.png",
        "双列输送机": "feibiao-shusong.png",
    },
}

# 已手工分页的系列：每个型号独立详情页（detail-{model}.html），重跑 build 不再覆盖手动内容
DETAIL_SPLIT = {
    "sf-sigan-quanfengbi",
    "pf-pidai-quanfengbi",
    "sh-sigan-banfengbi",
    "ph-pidai-banfengbi",
    "kee-w-ouggui",
}

# 分页系列详情页的 Tab 配置：每项 = (data-tab 值, 显示文字, 该 Tab 图片数)
# 4 系列为 3 Tab（尺寸参数表含 2 张图）；KEE-W 为 2 Tab（电机直连 / 电机转折，各 1 张）
DETAIL_TABS = {
    "sf-sigan-quanfengbi": [("spec","参数选型-型号说明",1),("perf","产品规格-性能参数",1),("size","尺寸参数表",2)],
    "pf-pidai-quanfengbi": [("spec","参数选型-型号说明",1),("perf","产品规格-性能参数",1),("size","尺寸参数表",2)],
    "sh-sigan-banfengbi": [("spec","参数选型-型号说明",1),("perf","产品规格-性能参数",1),("size","尺寸参数表",2)],
    "ph-pidai-banfengbi": [("spec","参数选型-型号说明",1),("perf","产品规格-性能参数",1),("size","尺寸参数表",2)],
    "kee-w-ouggui": [("direct","电机直连",1),("fold","电机转折",1)],
}

def _detail_real_imgs(key, model):
    """返回该型号详情图 URL 列表；每张图对应 images/detail/{前缀}-{小写型号数字}-detail-0N.jpg；源图不存在则用占位图"""
    prefix = key.split('-')[0]
    num = _model_page(model).lower()
    tabs = DETAIL_TABS.get(key)
    total = sum(t[2] for t in tabs) if tabs else 4
    first = os.path.join(BASE, "images", "detail", f"{prefix}-{num}-detail-01.jpg")
    if os.path.exists(first):
        return [f"../../images/detail/{prefix}-{num}-detail-0{i}.jpg" for i in range(1, total+1)]
    return ["../../images/placeholder-product.svg"] * total

def _model_page(model):
    """型号 -> 详情页文件名数字后缀（SF-80 -> 80）；用于生成 detail-{数字}.html"""
    return model.split('-')[-1]

_DETAIL_TAB_CSS = '''<style>
.sh-models { display:flex; flex-direction:column; gap:24px; margin-bottom:24px; }
.sh-model { border:1px solid var(--border); border-radius:8px; padding:18px; background:var(--bg-page); }
.sh-model h4 { font-size:18px; color:var(--brand-dark); margin:0 0 14px; padding-bottom:10px; border-bottom:1px solid var(--border); }
.sh-model .tab-nav { display:flex; gap:8px; border-bottom:2px solid var(--brand); margin-bottom:16px; flex-wrap:wrap; }
.sh-model .tab-btn { padding:10px 20px; border:1px solid var(--border); border-bottom:none; border-radius:4px 4px 0 0; background:var(--bg-page); color:var(--text-main); cursor:pointer; font-size:14px; font-weight:500; line-height:1.4; text-align:center; }
.sh-model .tab-btn.active { background:var(--brand); color:#fff; }
.sh-model .tab-panel { display:none; flex-direction:column; gap:16px; }
.sh-model .tab-panel.active { display:flex; }
.sh-model .tab-panel img { width:100%; border:1px solid var(--border); border-radius:8px; display:block; }
@media (max-width: 768px) {
  /* 移动端：图占满在上、文本在下；inline style 优先级覆盖需要 !important */
  .detail-hero { grid-template-columns: 1fr !important; gap: 16px !important; }
  .detail-hero > div:first-child { order: -1; }
  .detail-hero img { width: 100%; height: auto; display: block; }
  .sh-model { padding:14px; }
  .sh-model h4 { font-size:16px; }
  .sh-model .tab-nav { display:grid; gap:6px; grid-template-columns: auto 1fr auto; }
  .sh-model .tab-btn { padding:8px 4px; font-size:12px; white-space:nowrap; min-width:0; }
}
</style>'''

_DETAIL_TAB_JS = '''(function(){
  document.querySelectorAll('.sh-models .sh-model').forEach(function(section){
    var btns = section.querySelectorAll('.tab-btn');
    var panels = section.querySelectorAll('.tab-panel');
    btns.forEach(function(btn){
      btn.addEventListener('click', function(){
        var t = btn.getAttribute('data-tab');
        btns.forEach(function(b){ b.classList.toggle('active', b === btn); });
        panels.forEach(function(p){ p.classList.toggle('active', p.getAttribute('data-panel') === t); });
      });
    });
  });
})();'''

# 构建搜索索引（JSON 字符串，前端 JS 用）
SEARCH_INDEX_JSON = "[" + ",".join(
    '{"key": "%s", "name": "%s", "models": %s, "desc": "%s", "url": "products/%s/index.html"}' % (
        k, v[0], json.dumps(v[2]), v[3].replace('"', '\\"'), k
    )
    for k, v in SERIES.items()
) + "]"

def search():
    """搜索结果页：URL ?q=xxx 模糊匹配系列产品名/型号/描述"""
    seo = {
        "title": "站内搜索_KEE启英-东莞市启英机械设备有限公司",
        "desc": "搜索KEE启英全系列直线模组产品（丝杆模组、皮带模组、KK模组、电缸等），按关键词匹配产品名、型号、描述。",
        "keywords": "站内搜索,产品搜索,直线模组搜索,KEE模组搜索",
        "canonical": "https://www.kee-qy.com/search.html",
        "og_image": "images/placeholder-banner.svg",
        "jsonld": [_jsonld_breadcrumb([("首页", "https://www.kee-qy.com/"), ("搜索", "https://www.kee-qy.com/search.html")])],
    }
    body = f'''<div class="section search-page">
  <div class="container">
    <div class="section-title"><h3>站内搜索</h3><div class="en">SEARCH PRODUCTS</div><div class="line"></div></div>
    <form class="search-form" role="search" action="search.html" method="get">
      <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
      <input type="search" id="search-input" name="q" placeholder="输入产品关键词（如：丝杆、SF-100、KEE-W）" aria-label="站内搜索" autocomplete="off" autofocus>
      <button type="submit">搜索</button>
    </form>
    <div class="search-tips" id="search-tips">提示：可搜索产品系列名称、型号（如 SF-100）、应用场景（如 激光、搬运）</div>
    <div id="search-empty" class="search-empty" style="display:none">
      <div class="empty-icon">🔍</div>
      <p>未找到匹配 "<span id="search-keyword"></span>" 的产品</p>
      <p class="hint">建议：检查关键词拼写；尝试更通用的词（如 "丝杆" 代替 "丝杠"）；<a href="contact.html">联系我们</a>获取定制方案。</p>
    </div>
    <div id="search-results" class="search-results"></div>
  </div>
</div>
<script>var SEARCH_INDEX = {SEARCH_INDEX_JSON};</script>
<script>
(function(){{
  function esc(s){{return String(s).replace(/[&<>]/g, c=>({{'&':'&amp;','<':'&lt;','>':'&gt;'}})[c]);}}
  function highlight(s, q){{
    if(!q)return esc(s);
    var r=esc(s), low=q.toLowerCase(), rl=r.toLowerCase(), i=0;
    var out='', p=0, hit;
    while((hit=rl.indexOf(low, p))>=0){{
      out += r.substr(p, hit-p) + '<mark>' + r.substr(hit, low.length) + '</mark>';
      p = hit + low.length;
    }}
    return out + r.substr(p);
  }}
  function run(){{
    var q = new URLSearchParams(location.search).get('q') || '';
    q = q.trim();
    var input = document.getElementById('search-input');
    if(input) input.value = q;
    var tips = document.getElementById('search-tips');
    var empty = document.getElementById('search-empty');
    var results = document.getElementById('search-results');
    if(!q){{
      tips.style.display='block'; empty.style.display='none'; results.innerHTML='';
      return;
    }}
    var ql = q.toLowerCase();
    var hits = [];
    (SEARCH_INDEX || []).forEach(function(item){{
      var blob = (item.name + ' ' + (item.models||[]).join(' ') + ' ' + item.desc + ' ' + item.key).toLowerCase();
      if(blob.indexOf(ql) >= 0){{
        var matchedModel = (item.models||[]).filter(function(m){{return String(m).toLowerCase().indexOf(ql)>=0;}})[0] || '';
        hits.push({{item:item, matchedModel:matchedModel}});
      }}
    }});
    tips.style.display='none';
    if(!hits.length){{
      empty.style.display='block';
      document.getElementById('search-keyword').textContent = q;
      results.innerHTML='';
      return;
    }}
    empty.style.display='none';
    results.innerHTML = '<div class="result-meta">共找到 <b>'+hits.length+'</b> 个匹配结果（关键词：'+esc(q)+'）</div>' +
      hits.map(function(h){{
        var it = h.item;
        var modelsHtml = (it.models||[]).slice(0,8).map(function(m){{
          return '<span class="model-tag'+(h.matchedModel===m?' hit':':s')+'">'+highlight(m, q)+'</span>';
        }}).join('');
        return '<a class="result-card" href="'+it.url+'">'+
          '<div class="result-body">'+
            '<h4>'+highlight(it.name, q)+'</h4>'+
            '<div class="result-models">'+modelsHtml+'</div>'+
            '<p>'+highlight(it.desc, q)+'</p>'+
          '</div>'+
          '<div class="result-arrow">查看详情 →</div>'+
        '</a>';
      }}).join('');
  }}
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded', run); else run();
}})();
</script>'''
    return wrap(body, "search.html", seo=seo)

def series_page(key):
    name, img, models, desc = SERIES[key]
    model_html = ""
    model_imgs = SERIES_MODEL_IMAGES.get(key, {})
    for m in models:
        src = model_imgs.get(m, "placeholder-product.svg")
        suffix = "" if (key not in DETAIL_SPLIT or m == models[0]) else f"-{_model_page(m).lower()}"
        href = f"detail{suffix}.html"
        model_html += f'''<div class="product-card"><a href="{href}"><div class="pic"><img src="../../images/{src}" alt="{m}"></div><div class="name">{m}</div></a></div>'''
    body = f'''<div class="page-banner"><div class="container"><h2>{name}</h2></div></div>
{series_nav(key, "../")}
<div class="crumb-bar"><div class="container"><a href="../../index.html">首页</a> &gt; <a href="../sf-sigan-quanfengbi/index.html">产品中心</a> &gt; {name}</div></div>
<div class="page-main"><div class="container"><div class="content">
<h2>{name}</h2>
<p>{desc}</p>
<div class="plist{' feibiao-plist' if key == 'feibiaozidonghua' else ''}">{model_html}</div>
</div></div></div>'''
    url = f"https://www.kee-qy.com/products/{key}/index.html"
    seo = {
        "title": f"{name}-KEE启英厂家",
        "desc": desc,
        "keywords": f"{name},{key}," + ",".join(models),
        "canonical": url,
        "og_image": f"../../images/{img}",
        "jsonld": [
            _jsonld_product(name, models),
            _jsonld_breadcrumb([
                ("首页", "https://www.kee-qy.com/"),
                ("产品中心", "https://www.kee-qy.com/products/sf-sigan-quanfengbi/index.html"),
                (name, url),
            ]),
        ],
    }
    return wrap(body, f"products/{key}/index.html", "../../", seo, body_class="home inner")

def series_sidebar(cur):
    items = ""
    for key, (name, *_ ) in SERIES.items():
        cls = ' class="active"' if key == cur else ""
        items += f'<li><a{cls} href="../{key}/index.html">{name}</a></li>'
    return f'<div class="sidebar"><div class="box"><h3>产品系列</h3><ul>{items}</ul></div></div>'

def series_detail_model(key, model):
    """已分页系列：单个型号的详情页（多 Tab 详情图 + 系列可选型号卡片，链接到各型号独立页）"""
    name, img, models, desc = SERIES[key]
    model_imgs = SERIES_MODEL_IMAGES.get(key, {})
    hero_src = model_imgs.get(model, "placeholder-product.svg")
    drive = "丝杆" if "丝杆" in name else ("皮带" if "皮带" in name else "同步带")
    tabs = DETAIL_TABS.get(key, [("spec","参数选型-型号说明",1),("perf","产品规格-性能参数",1),("size","尺寸参数表",2)])
    imgs = _detail_real_imgs(key, model)
    nav_html, panel_html = "", ""
    idx = 0
    for i, (tkey, tlabel, tcnt) in enumerate(tabs):
        active = " active" if i == 0 else ""
        nav_html += f'<button type="button" class="tab-btn{active}" data-tab="{tkey}">{tlabel}</button>\n      '
        seg = ""
        for _ in range(tcnt):
            seg += f'<img src="{imgs[idx]}" alt="{name} {model} {tlabel}">'
            idx += 1
        panel_html += f'<div class="tab-panel{active}" data-panel="{tkey}">{seg}</div>\n    '
    n_tabs = len(tabs)
    # 2 Tab（如 KEE-W）→ 等宽 1fr 1fr；3 Tab（SF/PF/SH/PH）→ 按字符数比例 auto 1fr auto
    tab_grid_cols = '1fr 1fr' if n_tabs == 2 else 'auto 1fr auto'
    tab_css = _DETAIL_TAB_CSS.replace('grid-template-columns: auto 1fr auto;',
                                       f'grid-template-columns: {tab_grid_cols};')
    plist = ""
    for m in models:
        suffix = "" if m == models[0] else f"-{_model_page(m).lower()}"
        href = f"detail{suffix}.html"
        src = model_imgs.get(m, "placeholder-product.svg")
        plist += f'<div class="product-card"><a href="{href}"><div class="pic"><img src="../../images/{src}" alt="{m}"></div><div class="name">{m}</div></a></div>'
    detail_url = "detail.html" if model == models[0] else f"detail-{_model_page(model).lower()}.html"
    # 显示型号：SH-60 → KEE-SH60；KEE-W60 → KEE-W60（已带前缀时保留原连字符）
    _m = model[4:] if model.startswith("KEE-") else model
    display_model = f"KEE-{_m.replace('-', '')}"
    body = f'''<div class="page-banner"><div class="container"><h2>{name} {model} · 产品详情</h2></div></div>
{series_nav(key, "../")}
<div class="crumb-bar"><div class="container"><a href="../../index.html">首页</a> &gt; <a href="../{key}/index.html">产品中心</a> &gt; <a href="index.html">{name}</a> &gt; {model}</div></div>
<div class="page-main"><div class="container"><div class="content">
<p>&nbsp;</p>
<div class="detail-hero" style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:20px;align-items:stretch">
<div style="position:relative;border:1px solid var(--border);border-radius:8px;overflow:hidden">
  <img src="../../images/{hero_src}" alt="{name}产品图" style="width:100%;display:block">
  <button type="button" class="hero-prev" style="position:absolute;left:8px;top:50%;transform:translateY(-50%);background:rgba(255,255,255,.7);border:none;width:32px;height:32px;border-radius:50%;cursor:pointer;font-size:18px;color:#333">‹</button>
  <button type="button" class="hero-next" style="position:absolute;right:8px;top:50%;transform:translateY(-50%);background:rgba(255,255,255,.7);border:none;width:32px;height:32px;border-radius:50%;cursor:pointer;font-size:18px;color:#333">›</button>
  <div style="position:absolute;right:12px;bottom:8px;background:rgba(0,0,0,.45);color:#fff;padding:2px 10px;border-radius:10px;font-size:12px">1/1</div>
</div>
<div style="display:flex;flex-direction:column">
  <h3 style="font-size:26px;color:var(--text-main);font-weight:600;margin:0 0 10px">{name}</h3>
  <div style="color:var(--text-sub);font-size:15px;font-weight:500;line-height:1.7;margin-bottom:28px">{desc}</div>
  <div style="font-size:16px;line-height:2.2;font-weight:500">
    <div><span style="color:#888">【产品型号】</span>{display_model}</div>
    <div><span style="color:#888">【产品种类】</span>{name}</div>
  </div>
  <div style="height:1px;background:var(--border);margin:28px 0 24px"></div>
  <div style="display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:auto">
    <div style="display:flex;align-items:center;gap:12px">
      <div style="width:46px;height:46px;border-radius:50%;background:#EAF1FF;display:flex;align-items:center;justify-content:center">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="var(--brand)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path></svg>
      </div>
      <div>
        <div style="font-size:13px;color:var(--text-sub)">全国热线</div>
        <div style="font-size:20px;font-weight:600;color:var(--text-main)">{SITE['tel1']}</div>
      </div>
    </div>
    <a href="https://work.weixin.qq.com/ca/cawcdeeec9bbded5d6" target="_blank" rel="noopener" style="background:#E1251B;color:#fff;padding:12px 28px;border-radius:4px;text-decoration:none;font-size:14px;font-weight:500">在线咨询</a>
  </div>
</div>
</div>
{tab_css}
<div class="sh-models">
  <div class="sh-model">
    <div class="tab-nav">
      {nav_html}
    </div>
    {panel_html}
  </div>
</div>
<script>
{_DETAIL_TAB_JS}
</script>
<h3 style="font-size:16px;color:var(--brand-dark);margin:24px 0 12px">系列可选型号</h3>
<div class="plist">{plist}</div>
</div></div></div>'''
    url = f"https://www.kee-qy.com/products/{key}/{detail_url}"
    seo = {
        "title": f"{name}{model}产品详情-型号参数-KEE启英",
        "desc": desc,
        "keywords": f"{name},产品参数,选型,{key}",
        "canonical": url,
        "og_image": f"../../images/{img}",
        "jsonld": [
            _jsonld_product(name, models),
            _jsonld_breadcrumb([
                ("首页", "https://www.kee-qy.com/"),
                ("产品中心", f"https://www.kee-qy.com/products/{key}/index.html"),
                (name, f"https://www.kee-qy.com/products/{key}/index.html"),
                (model, url),
            ]),
        ],
    }
    return wrap(body, f"products/{key}/{detail_url}", "../../", seo, body_class="home inner")

def series_detail(key):
    """单页系列产品详情页：新 hero（左大图带箭头 + 右标题/型号/种类/热线/咨询）+ 系列可选型号"""
    name, img, models, desc = SERIES[key]
    model_imgs = SERIES_MODEL_IMAGES.get(key, {})
    hero_src = model_imgs.get(models[0], "placeholder-product.svg")
    model = models[0]
    _m = model[4:] if model.startswith("KEE-") else model
    display_model = f"KEE-{_m.replace('-', '')}"
    body = f'''<div class="page-banner"><div class="container"><h2>{name} · 产品详情</h2></div></div>
{series_nav(key, "../")}
<div class="crumb-bar"><div class="container"><a href="../../index.html">首页</a> &gt; <a href="../{key}/index.html">产品中心</a> &gt; <a href="index.html">{name}</a> &gt; {model}</div></div>
<div class="page-main"><div class="container"><div class="content">
<p>&nbsp;</p>
<div class="detail-hero" style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:20px;align-items:stretch">
<div style="position:relative;border:1px solid var(--border);border-radius:8px;overflow:hidden">
  <img src="../../images/{hero_src}" alt="{name}产品图" style="width:100%;display:block">
  <button type="button" class="hero-prev" style="position:absolute;left:8px;top:50%;transform:translateY(-50%);background:rgba(255,255,255,.7);border:none;width:32px;height:32px;border-radius:50%;cursor:pointer;font-size:18px;color:#333">‹</button>
  <button type="button" class="hero-next" style="position:absolute;right:8px;top:50%;transform:translateY(-50%);background:rgba(255,255,255,.7);border:none;width:32px;height:32px;border-radius:50%;cursor:pointer;font-size:18px;color:#333">›</button>
  <div style="position:absolute;right:12px;bottom:8px;background:rgba(0,0,0,.45);color:#fff;padding:2px 10px;border-radius:10px;font-size:12px">1/1</div>
</div>
<div style="display:flex;flex-direction:column">
  <h3 style="font-size:26px;color:var(--text-main);font-weight:600;margin:0 0 10px">{name}</h3>
  <div style="color:var(--text-sub);font-size:15px;font-weight:500;line-height:1.7;margin-bottom:28px">{desc}</div>
  <div style="font-size:16px;line-height:2.2;font-weight:500">
    <div><span style="color:#888">【产品型号】</span>{display_model}</div>
    <div><span style="color:#888">【产品种类】</span>{name}</div>
  </div>
  <div style="height:1px;background:var(--border);margin:28px 0 24px"></div>
  <div style="display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:auto">
    <div style="display:flex;align-items:center;gap:12px">
      <div style="width:46px;height:46px;border-radius:50%;background:#EAF1FF;display:flex;align-items:center;justify-content:center">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="var(--brand)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path></svg>
      </div>
      <div>
        <div style="font-size:13px;color:var(--text-sub)">全国热线</div>
        <div style="font-size:20px;font-weight:600;color:var(--text-main)">{SITE['tel1']}</div>
      </div>
    </div>
    <a href="https://work.weixin.qq.com/ca/cawcdeeec9bbded5d6" target="_blank" rel="noopener" style="background:#E1251B;color:#fff;padding:12px 28px;border-radius:4px;text-decoration:none;font-size:14px;font-weight:500">在线咨询</a>
  </div>
</div>
</div>
{_DETAIL_TAB_CSS}
<h3 style="font-size:16px;color:var(--brand-dark);margin:24px 0 12px">系列可选型号</h3>
<div class="plist{' feibiao-plist' if key == 'feibiaozidonghua' else ''}">
{"".join(f'<div class="product-card"><a href="detail.html"><div class="pic"><img src="../../images/{model_imgs.get(m, "placeholder-product.svg")}" alt="{m}"></div><div class="name">{m}</div></a></div>' for m in models)}
</div>
</div></div></div>'''
    url = f"https://www.kee-qy.com/products/{key}/detail.html"
    seo = {
        "title": f"{name}产品详情-型号参数-KEE启英",
        "desc": desc,
        "keywords": f"{name},产品参数,选型,{key}",
        "canonical": url,
        "og_image": f"../../images/{img}",
        "jsonld": [
            _jsonld_product(name, models),
            _jsonld_breadcrumb([
                ("首页", "https://www.kee-qy.com/"),
                ("产品中心", f"https://www.kee-qy.com/products/{key}/index.html"),
                (name, f"https://www.kee-qy.com/products/{key}/index.html"),
                ("产品详情", url),
            ]),
        ],
    }
    return wrap(body, f"products/{key}/detail.html", "../../", seo, body_class="home inner")

# ===================== 关于我们 =====================
def about():
    # 产品应用：8 个行业
    apps = [
        ("锂电池设备", "涂布机、膜切机、极耳机、顶侧封机、卷绕机、注液机、包装机、化成机、分条机、制片机。"),
        ("电子机械", "测量仪器设备、x-y平台、医疗设备。"),
        ("工厂自动化设备", "PCB钻孔机、IC封装机、半导体设备、工厂自动化设备…等。"),
        ("精密工具机", "铣床、磨床、放电加工机、刀具磨床、齿轮加工机、钻床、刨床。"),
        ("CNC 机械", "CNC加工中心、CNC车床、CNC铣床、CNC放电加工机、CNC磨床、CNC线切割机、CNC钻孔机、专用机…等。"),
        ("输送机械", "材料搬送设备、核能反应器，高度致动器等。"),
        ("航太工业", "飞机襟翼、机场负载设备。"),
        ("其它行业", "天线使用的致动器、阀门开关装置等。"),
    ]
    apps_html = "".join(
        f'<div class="app-item"><div class="app-num">{i+1:02d}</div><div class="app-body"><h4>{name}</h4><p>{desc}</p></div></div>'
        for i, (name, desc) in enumerate(apps)
    )
    # 企业实拍图（6 张工厂图）
    factory_caps = [
        ("机加车间.png", "机加车间 · CNC加工中心"),
        ("机加车间2.jpg", "机加车间 · CNC集群"),
        ("机加车间3.jpg", "机加车间 · CNC车床"),
        ("配件仓库.png", "配件仓库 · 标准化备库"),
        ("型材仓库.jpg", "型材仓库 · 整齐码放"),
        ("装配车间.png", "装配车间 · 精细化组装"),
    ]
    factory_html = "".join(
        f'<div class="factory-cell"><img src="../images/{f}" alt="{c}"><div class="fc-cap">{c}</div></div>'
        for f, c in factory_caps
    )
    # 荣誉资质（8 张证书图）
    cert_caps = [
        ("cert-iso.jpg", "ISO9001 质量管理体系认证", "GB/T19001-2016 / ISO9001:2015"),
        ("cert-hntech.jpg", "国家高新技术企业", "国家级科技型企业认定 · 坚持核心技术自主研发"),
        ("cert-robot.jpg", "东莞市机器人产业协会", "第二届理事会会员单位"),
        ("cert-auto.jpg", "东莞市工业自动化行业协会", "第三届会员单位"),
        ("cert-pat-1.jpg", "实用新型专利证书", "一种具有缓冲功能的直线滑台"),
        ("cert-pat-2.jpg", "实用新型专利证书", "一种新型高稳定性铝型材"),
        ("cert-pat-3.jpg", "实用新型专利证书", "一种电气比例阀"),
        ("cert-pat-4.jpg", "外观设计专利证书", "轴承座"),
    ]
    cert_html = "".join(
        f'<div class="cert-cell"><img src="../images/{f}" alt="{n}"><div class="cert-info"><div class="cert-name">{n}</div><div class="cert-desc">{d}</div></div></div>'
        for f, n, d in cert_caps
    )
    body = f'''<div class="page-banner" style="background-image:linear-gradient(90deg, rgba(10,47,108,.75), rgba(26,92,255,.55)), url('../images/gyqy-50.jpg');background-size:cover;background-position:center"><div class="container"><h2>关于我们</h2><div class="en-b">ABOUT US</div></div></div>
{sub_nav([("intro", "公司简介"), ("factory", "企业实拍"), ("apps", "产品应用"), ("service", "服务理念"), ("honor", "荣誉资质")], "intro")}
<div class="crumb-bar"><div class="container"><a href="../index.html">首页</a> &gt; 关于我们</div></div>
<div class="page-main"><div class="container"><div class="content" id="intro">
<h2 class="sec-h2">关于启英 · ABOUT US</h2>
<p>{SITE['company']}成立于2012年2月，14余年来历证了中国智能制造的萌芽及快速成长期，是中国智能制造的推动者及受益者之一，是国家高新技术企业和政府认定的规上企业。</p>
<p>公司扎根东莞14年，拥有2000㎡生产基地与自有CNC精密加工设备，服务珠三角（深圳、广州、佛山、惠州、珠海等）及全国自动化设备厂商，提供直线模组选型、非标定制与技术支持。</p>
<p>研发、生产、销售精密线性传动模组、直线电机、电缸、单轴机械手、多轴平台。经过多年的技术和市场沉淀，不负启英人的努力，终于打造出了国人自己的民族品牌，<strong>KEE</strong> 已成为中国精密领域的可靠品牌。</p>
<p>产品广泛应用于精密机床、半导体、3C、新能源、医疗与航太等行业，是点胶机、喷涂设备、焊接设备、包装机械、搬运设备、喷涂机械、激光设备、雕刻机械的可靠选择。</p>
<p>不负工业4.0的历史使命，发扬中国的勤奋、钻研、创新的工匠精神，KEE 承载着启英人对完美人生价值的追求，对社会奉献和担当的良好愿景。</p>

<h2 id="factory" class="sec-h2">企业实拍 · OUR FACTORY</h2>
<div class="factory-grid">{factory_html}</div>

<h2 id="apps" class="sec-h2">产品应用 · PRODUCT APPLICATION</h2>
<div class="apps-grid">{apps_html}</div>

<h2 id="service" class="sec-h2">服务理念 · SERVICE &amp; PRICE</h2>
<div class="service-block">
  <p>我们以贴心的服务为宗旨，大量的备库，精苛的检验，专职的服务工程师，保证了公司得以提供舒适的服务的客观条件，使客户获得超出其预期的服务价值！</p>
  <p>公司以满足客户需求为服务理念，坚持严苛的产品质量检测标准，坚守合理的商品价位，获得了广大客户的信赖与支持，实现了客户、员工和公司的三方共赢。</p>
  <div class="service-img"><img src="../images/gyqy-32.jpg" alt="销售团队会议"></div>
</div>

<h2 id="honor" class="sec-h2">荣誉资质 · HONORS &amp; QUALIFICATIONS</h2>
<div class="cert-grid">{cert_html}</div>
</div></div></div>'''
    seo = {
        "title": "关于我们-东莞市启英机械设备有限公司-KEE启英厂家",
        "desc": "东莞市启英机械设备有限公司成立于2012年2月，14年来致力于精密线性传动模组、直线电机、电缸的研发制造，是国家高新技术企业。拥有2000㎡生产基地与自有CNC精密加工设备，服务全国自动化设备厂商。",
        "keywords": "关于我们,启英机械,KEE,东莞市启英机械设备有限公司,直线模组厂家,高新技术企业,精密传动",
        "canonical": "https://www.kee-qy.com/about/index.html",
        "og_image": "images/gyqy-50.jpg",
        "jsonld": [_jsonld_breadcrumb([
            ("首页", "https://www.kee-qy.com/"),
            ("关于我们", "https://www.kee-qy.com/about/index.html"),
        ])],
    }
    return wrap(body, "about/index.html", "../", seo, body_class="home inner")

# ===================== 企业优势 =====================
def advantage():
    items = [
        ("非标定制", "支持按工况定制行程、负载、安装方式，提供选型方案与三维图。"),
        ("精度保证", "自有磨床、研磨设备，关键零件精加工自主完成，精度稳定可靠。"),
        ("交期可控", "全套机加工设备在手，无需外协等待，交期有保障。"),
        ("厂家直供", "厂家直销无中间环节，价格有竞争力。"),
        ("经验丰富", "2012年创立，服务数千家自动化设备厂商，行业经验丰富。"),
        ("品质管控", "来料检验、过程检验、出厂测试全流程把控。"),
        ("技术支持", "售前免费选型、售后技术支持，让您用得放心。"),
        ("完善服务", "快速报价、打样支持、售后跟进，一站式服务。"),
    ]
    html = ""
    for i, (t, d) in enumerate(items):
        html += f'''<div class="product-card" style="padding:24px"><h4 style="color:var(--brand-dark);font-size:16px;margin-bottom:8px">{i+1}. {t}</h4><p style="font-size:13px;color:var(--text-sub)">{d}</p></div>'''
    body = f'''<div class="page-banner"><div class="container"><h2>资料下载</h2></div></div>
<div class="crumb-bar"><div class="container"><a href="../index.html">首页</a> &gt; 资料下载</div></div>
<div class="page-main"><div class="container"><div class="content">
<h2>资料下载</h2>
<div class="doc-intro">
<p>以下为KEE启英可下载的技术资料与选型手册，建议您下载后按需使用。如需定制资料，请联系：<strong>潘小姐 <a href="tel:{SITE['tel1']}">{SITE['tel1']}</a></strong>（微信同号）</p>
</div>
<div class="doc-table-wrap">
<table class="doc-table">
<thead><tr><th>资料名称</th><th>格式</th><th>大小</th><th>操作</th></tr></thead>
<tbody>
{ "".join(f'''<tr><td data-label="资料名称"><div class="doc-name"><span class="doc-icon {"pdf" if fmt=="PDF" else "docx"}">{fmt}</span>{t}</div></td><td data-label="格式">{fmt}</td><td data-label="大小"><span class="doc-size">{size}</span></td><td data-label="操作"><a href="{href}"{" target=\"_blank\"" if href!="#" else ""} class="doc-btn">下载</a></td></tr>''' for t, fmt, size, href in [
    ("KEE系列直线模组综合型录", "PDF", "158 MB", "../download/KEE系列直线模组综合型录.pdf"),
    ("全封闭丝杆模组选型手册", "PDF", "9.5 MB", "../download/SF全封闭丝杆模组.pdf"),
    ("全封闭皮带模组选型手册", "PDF", "30.6 MB", "../download/PF全封闭皮带模组.pdf"),
    ("半封闭丝杆模组选型手册", "PDF", "31.7 MB", "../download/SH半封闭丝杆模组.pdf"),
    ("半封闭皮带模组选型手册", "PDF", "65.5 MB", "../download/PH半封闭皮带模组.pdf"),
    ("欧规同步带模组选型手册", "PDF", "7.0 MB", "../download/W欧规同步带模组.pdf"),
])}
</tbody>
</table>
</div>
<div class="doc-tip">
如需其他系列选型手册、历史版本或定制资料，请随时联系潘小姐 {SITE['tel1']}（微信同号）。
</div>
</div></div></div>'''
    seo = {
        "title": "资料下载-直线模组选型手册-KEE启英",
        "desc": "下载KEE启英综合样本、各系列选型手册、技术规格书等资料，含SF/PF/SH/PH/KEE-W等系列。",
        "keywords": "资料下载,直线模组选型手册,KEE样本,模组技术资料",
        "canonical": "https://www.kee-qy.com/advantage/index.html",
        "jsonld": [_jsonld_breadcrumb([
            ("首页", "https://www.kee-qy.com/"),
            ("资料下载", "https://www.kee-qy.com/advantage/index.html"),
        ])],
    }
    return wrap(body, "advantage/index.html", "../", seo, body_class="home inner")

# ===================== 新闻资讯 =====================
# 应用案例数据（迁移自旧官网 kee-qy.com/article/khal.html），供新闻页列表与独立详情页共用
CASE_DATA = [
    {
        "slug": "beijing-machine-tool-research",
        "tag": "机床制造",
        "customer": "北京机床研究所",
        "title": "启英滚珠丝杆走进北京机床研究所",
        "product": "启英滚珠丝杆",
        "year": "2018",
        "image": "case-beijing-machine-tool-research.jpg",
        "summary": "与我国机床行业技术实力领先的综合性研究所多年合作，以高精、高速、高效的滚珠丝杆服务于制造业。",
        "paras": [
            "北京机床研究所始建于1956年，是我国机床行业中技术实力较强的综合性研究所，从事高效精密立卧式加工中心、高精度数控车床、超精密数控机床与专机、数控电加工机床、精密滚珠丝杠副、气动液压技术等的研发与生产。",
            "启英机械滚珠丝杆与北京机床研究所合作多年，一直以高精、高速、高效和智能化的技术及产品服务于我国制造业，开创了包括立、卧式加工中心、超精密车床、超精密铣床、纳米级超精密车床等十余项国内前茅。",
            "东莞市启英机械设备有限公司是华南地区较具实力的传动元件生产厂家及服务商，客户遍布全国各地，主营直线滑轨、滚珠丝杠、滚珠花键等传动元件，为各类精密设备提供核心传动支持。",
        ],
    },
    {
        "slug": "shenyang-machine-tool",
        "tag": "机床制造",
        "customer": "沈阳机床厂",
        "title": "沈阳机床厂采用启英机械滚珠丝杆",
        "product": "启英滚珠丝杆",
        "year": "2018",
        "image": "case-shenyang-machine-tool.jpg",
        "summary": "国内规模较大的综合性机床制造厂、国家级数控机床开发制造基地，采用启英机械滚珠丝杆作为核心传动部件。",
        "paras": [
            "沈阳机床厂是国内规模较大的综合性机床制造厂和国家级数控机床开发制造基地，拥有现代化制造体系，工艺手段、装备实力处于国内同行业高水平，设计人员40余名，研发实力强大。",
            "其生产的CSK车床产品多年连续蝉联中四名牌产品称号，主要适用于汽车、航空航天、船舶、铁路、石油化工、环保等行业，远销美国、加拿大、法国等80多个国家和地区，在国内外广大用户中享有盛誉。",
            "启英机械滚珠丝杆作为其核心传动部件，随主机一同服务于全球客户，以稳定的精度与寿命支撑高端机床的长期可靠运行。",
        ],
    },
    {
        "slug": "guangdong-borunte",
        "tag": "机器人与激光",
        "customer": "广东伯朗特智能装备股份有限公司",
        "title": "广东伯朗特采用启英机械滚珠丝杆作传动元件",
        "product": "滚珠丝杆",
        "year": "2018",
        "image": "case-guangdong-borunte.jpg",
        "summary": "国家高新技术企业伯朗特专注线性机械手及工业机器人，采用启英机械滚珠丝杆作为传动元件，支撑高精密产品生产。",
        "paras": [
            "广东伯朗特智能装备股份有限公司是国家技术企业，专注生产线性机械手及工业机器人，成员有近十年的机械手销售经营管理经验，秉承欧美技术生产理念，制造高质量、高精密、高速度的自动化机械手。",
            "随着业务的不断发展，技术也要求越来越高，伯朗特找到了启英机械，并采用了启英机械滚珠丝杆作为传动元件，为高精密高质量的产品生产提供了支持。",
            "公司产品广泛应用于电脑及周边零件业、电子通讯产业、光电产业、汽车产业、医疗及包装产业等。",
        ],
    },
    {
        "slug": "dazu-laser",
        "tag": "机器人与激光",
        "customer": "大族激光",
        "title": "大族激光与启英机械成功展开合作",
        "product": "滚珠丝杆",
        "year": "2018",
        "image": "case-dazu-laser.jpg",
        "summary": "大族激光为国内外客户提供整套激光加工解决方案，与启英机械合作，采用启英滚珠丝杆作为核心传动元件。",
        "paras": [
            "近年，大族激光与启英机械成功展开合作。大族激光为国内外客户提供一整套激光加工解决方案及相关配套设施，主要产品包括激光打标机、激光焊接机、激光切割机、高功率激光切割及焊接设备、PCB钻孔机、直线电机、LED设备等多个系列二百余种工业激光设备及其配套产品。",
            "其产品涉及电子电路、集成电路、仪器仪表、计算机制造、手机通讯、汽车配件、精密器械、建筑建材、服装服饰、城市灯光、金银首饰、工艺礼品等多种行业。",
            "启英机械为其提供稳定的滚珠丝杆等传动元件支持，助力激光设备实现高精度运动控制。",
        ],
    },
    {
        "slug": "chutian-tech",
        "tag": "医药与汽车",
        "customer": "楚天科技股份有限公司",
        "title": "启英机械与楚天科技正式达成合作",
        "product": "滚珠丝杆 / 直线模组",
        "year": "2018",
        "image": "case-chutian-tech.jpg",
        "summary": "世界医药装备行业领航企业楚天科技与启英机械达成合作，为智慧医药工厂的研究与开发奠定基础。",
        "paras": [
            "楚天科技股份有限公司成立于2000年，经过十余年发展，现已成为世界医药装备行业的领航企业之一。",
            "为致力于医药装备的生产，启英机械与楚天科技正式达成合作，为楚天科技推动智慧医药工厂的研究和开发奠定了坚实的基础。",
            "公司拥有长沙和德国两大运营总部及多个技术研发机构，设有国家级企业技术中心、国家级创新基地、博士后科研工作站、院士专家工作站等多个技术与创新平台。",
        ],
    },
    {
        "slug": "auto-paint-inspection",
        "tag": "医药与汽车",
        "customer": "汽车行业（车漆缺陷检测）",
        "title": "直线模组在汽车车漆识别检测中的重要性",
        "product": "高精度直线模组（重复定位精度≤±0.01mm）",
        "year": "2026",
        "image": "ph140.png",
        "summary": "针对汽车车漆强镜面反射、检测精度要求达0.02mm/pixel的难题，以高精度直线模组提供运动控制方案，缺陷检出率≥99.5%。",
        "paras": [
            ("一、方案背景", "随着汽车消费市场对外观品质的要求持续升级，车漆作为汽车的“第一视觉名片”，其表面缺陷直接影响车辆的防护性能、市场价值及品牌口碑。车漆检测已成为整车出厂前不可或缺的关键质控环节。汽车车漆表面具有强镜面反射特性，传统检测方法易受反射干扰，难以精准识别微小缺陷，而行业对检测精度的要求已提升至 0.02mm/pixel，亟需适配高反光场景、兼具精度与效率的自动化检测解决方案。"),
            ("二、核心检测需求", "抑制镜面反射干扰，实现缺陷精准捕捉；适配自动化生产线，提升检测效率；运动过程稳定，避免对检测结果造成干扰。"),
            ("三、整体解决方案", "传动核心采用高精度滚珠丝杠直线模组（重复定位精度≤±0.01mm），有效行程可按车型定制，最高运行速度可达 1m/s，负载能力 10-50kg，支持伺服电机驱动；配合面阵相机+FA镜头成像系统、同轴相位面阵光控光源，在直线模组匀速移动过程中完成全区域覆盖拍摄与缺陷识别。"),
            ("四、方案应用价值", "通过直线模组的高精度运动控制配合相位成像技术，实现车漆缺陷的精准识别，缺陷检出率≥99.5%；自动化检测较传统人工目视提升 3-5 倍效率，单台车检测时间控制在分钟级；同时减少人工成本与人为误差，模组寿命长、维护成本低，助力车企质控环节自动化、智能化升级。"),
            ("五、拓展应用场景", "本方案除汽车车漆检测外，还可适配汽车铝制零部件、玻璃盖板、后视镜外壳等外观件检测，以及电池包外壳、车身框架等金属表面涂装缺陷检测，可根据客户具体需求提供定制化直线模组型号与运动控制方案。"),
        ],
    },
]

INDUSTRY_NEWS_DATA = [
    # 迁移自旧站 zsbk.html（知识文章）+ faq-* 问答页，正文/配图/发布日期均取自旧站真实内容
    # 全部按时间倒序：列表与详情页以真实发布日期排序，最新在上（无日期项排最末）
    {
        "slug": "tbi-ballscrew-in-lathe",
        "title": "浅谈启英TBI滚珠丝杆在车床中的应用",
        "date": "2018-07-21",
        "image": "news-tbi-ballscrew-in-lathe.jpg",
        "summary": "车床是制造业比较常用的一款机床设备，常用于加工工件的内外回转表面、端面和各种内外螺纹，采用相应的刀具和附件还可进行钻孔、扩孔、攻丝和滚花等。启英TBI滚珠丝杆在车床设备中担任着动力传动的角色，对于高精密件的加工更加适合。",
        "paras": [
            "车床是制造业比较常用的一款机床设备，常用于加工工件的内外回转表面、端面和各种内外螺纹，采用相应的刀具和附件还可进行钻孔、扩孔、攻丝和滚花等。启英TBI滚珠丝杆在车床设备中担任着动力传动的角色，对于高精密件的加工更加适合。",
            "普通车床的重要组成部分有：主轴箱、进给箱、溜板箱、刀架、丝杠、导轨和床身。主轴箱的主要任务是将主电机传来的旋转运动经过一系列的变速机构使主轴得到所需的正反两种转向的不同转速，同时主轴箱分出部分动力将运动传给进给箱。进给箱中装有进给运动的变速机构，调整其变速机构，可得到所需的进给量或螺距，通过TBI丝杠和导轨将运动传至刀架以进行切削。由此可见，整个加工流程都离不开TBI滚珠丝杆的动力传送，其精度将直接决定了车床加工的稳定性。",
            "车床属于加工型设备，定期的维护是必不可少的，特别是核心传动元件——TBI滚珠丝杆的定期表面清理、性能检查以及润滑等环节需要落实到位。用户可以选择带有自润滑系统的TBI丝杆或者自己加装润滑系统，在使用中充分保证丝杆的润滑效果对设备能起到保护作用。",
            "目前车床的使用领域越来越广泛，高端数控车床也将成为未来制造业的主流发展方向，对于启英TBI滚珠丝杆的要求也会更加严格。",
            "东莞市启英机械设备有限公司是华南地区较具实力的传动元件生产厂家及服务商，公司客户遍布全国各地。主营产品有SMC气动元件（SMC授权代理）、直线滑轨、TBI滚珠丝杠、滚珠花键等精密传动元件。",
        ],
    },
    {
        "slug": "linear-module-correct-usage",
        "title": "直线模组的正确使用方法",
        "date": "2022-05-05",
        "image": "news-linear-module-correct-usage.png",
        "summary": "直线模组是一种使用方便、运用广泛的自动化设备，它结构简略、节约空间、操作简略、维修便利、安装便利、等一系列优点。越是自动化高的设备，越需要注意正确操作。",
        "paras": [
            "直线模组是一种使用方便、运用广泛的自动化设备，它结构简略、节约空间、操作简略、维修便利、安装便利、等一系列优点。",
            "自诞生以来，直线模组一向作为一种高度自动化的物品。众所周知，越是自动化高的设备，一旦呈现失误，其形成的结果也就越严峻。所以我们必定要注意对直线模组的正确操作。今天我们请来了东莞启英机械为大家解说一下直线模组的正确操作：",
            "一、直线模组是运用电动机带动，它是一种电磁运动，所以在一些有电搅扰、磁搅扰、电磁搅扰的环境下，尽量不要运用。假如必定要运用，请务必要正确标准的运用，不然可能会发生严峻风险。",
            "二、对直线模组本身进行操作时，必定要断电后再操作，不然会引起轴脱落，从而对自身形成风险。",
            "三、由于直线模组在运行时会发生电火花，所以在具有可燃气体的环境中切勿运用，并且在运用非密封的直线模组时，也不要在具有粉尘、粉末环境下运用。",
            "四、终端效果是为了防备力忽然消失或者忽然增大从而发生风险。它在反应中物体有可能会脱落，因此在周围应当恰当的布置一些防护办法，起到更好的防备效果。",
        ],
    },
    {
        "slug": "linear-module-selection-factors",
        "title": "直线模组的选型要素",
        "date": "2022-04-28",
        "image": "news-linear-module-correct-usage.png",
        "summary": "有的人选直线模组选品牌，牌子响的直线模组，质量肯定差不了！知名品牌的产品一般在质量上都有确保，但相对的，价格也不低。也有的人选择直线模组看价格，不选廉价的，也不选最贵的，选个中间的。",
        "paras": [
            "有的人选直线模组选品牌，牌子响的直线模组，质量肯定差不了！知名品牌的产品一般在质量上都有确保，但相对的，价格也不低。也有的人选择直线模组看价格，不选廉价的，也不选最贵的，选个中间的。这样也不是不行，但问题是就算你选的直线模组质量好，但它就真的合适你用吗？",
            "咱们如何来评判直线模组是不是合适咱们呢？有什么参考数据吗？东莞启英机械设备有限公司告诉您以下几点：",
            "1.对直线模组的运动精度需求是多少？运动精度是指重复运动精度，即直线模组往复30次后回到结束时与原点的距离。不一样用途的机械手对运动精度的需求是不一样的，一般步进电机驱动同步带的直线模组，运动精度可以抵达0.02mm，伺服电机驱动滚珠丝杆时，运动精度可以抵达0.01mm。不过有用行程大于400mm时，运动精度会降低。",
            "2.直线模组的负荷要求是多少？负荷分为水平负荷和笔直负荷。直线模组在实践使用时，负荷多重的物体，需求经过实践测算。当负荷重量大于15KG时，需求采用滚珠丝杆传动或齿轮齿条传动。",
            "3.直线模组的行程需求是多少？也便是从一端运动到另一端的距离需求多少。实践选用的，有用行程需求比实践的多50mm左右，以预留扩大的空间。",
            "4.直线模组的最高速度需求是多少？速度会影响直线模组是精度，所以在选用的过程中要充分考虑模组所需的最大速度。",
            "东莞启英机械设备专业研发、制造直线模组，欢迎各界同仁莅临我司参观领导。",
        ],
    },
    {
        "slug": "ballscrew-module-selection",
        "title": "滚珠丝杆模组如何选型？",
        "date": "2022-04-26",
        "image": "news-involution-strategy.png",
        "summary": "滚珠丝杆模组是工具机械和精密机械上最常使用的传动元件，其主要功能是将旋转运动转换成线性运动，兼具高精度、可逆性和高效率的特点。",
        "paras": [
            "滚珠丝杆模组是工具机械和精密机械上最常使用的传动元件，其主要功能是将旋转运动转换成线性运动，或将扭矩转换成轴向反复作用力，同时兼具高精度、可逆性和高效率的特点。由于具有很小的摩擦阻力，滚珠丝杆被广泛应用于各种工业设备和精密仪器！与东莞启英机械一起探讨。",
            "滚珠丝杆模组规格型号选型的11个要点：",
            "1、确定定位精度。",
            "2、通过马达及对速度的要求来确定丝杠导程。",
            "3、查看螺母尺寸确定行程及相关丝杠轴端数据。",
            "4、通过负载及速度分布（加减速）来确定平均轴向力和转速。",
            "5、通过平均轴向力确定预压力。",
            "6、预期寿命，轴向负荷，转速确定动额定负荷。",
            "7、基本动额定负荷，导程，临界转速，DmN值限制确定丝杠外径及螺母形式。",
            "8、外径，螺母，预压，负荷确定刚性（机台设计）。",
            "9、环境温度，螺母总长确定热变及累积导程。",
            "10、丝杠刚性，热变位确定预拉力。",
            "11、机床最高速度，温升时间，丝杠规格确定马达驱动扭矩及规格。",
            "选择定制加工滚珠丝杆模组认准东莞启英机械，专业品质保障，因为专业，所以卓越！",
        ],
    },
    {
        "slug": "timing-belt-module-precision",
        "title": "同步带模组的精度",
        "date": "2022-04-23",
        "image": "news-linear-module-correct-usage.png",
        "summary": "业内人都知道的，机械产品精度越高，质量就会越高，用于生产某些产品的时候，良品率就越高。同步带模组的应用范围广，并且用户对其精度的要求也越来越高。",
        "paras": [
            "业内人都知道的，机械产品精度越高，质量就会越高，用于生产某些产品的时候，良品率就越高，同样的道理，同步带模组的应用范围广，并且用户对其精度的要求也越来越高。那么，同步带的精度究竟能达到多少呢？",
            "东莞启英机械设备同步带按材质可分为氯丁橡胶加纤维绳同步带，聚氨酯加钢丝同步带，按齿的形主要分为梯形齿和圆弧齿两大类，按带齿的排布面又可分为单面齿同步带和双面齿同步带。同步带传动具有准确的传动比，无滑差，可获得恒定的速比，可精密传动，传动平稳，能吸震，噪音小，传动速比范围大，一般可达1∶10，允许线速度可达50m/s，传动效率高，一般可达98%—99%。",
        ],
    },
    {
        "slug": "linear-module-maintenance",
        "title": "直线模组需要定期保养吗？",
        "date": "2022-04-06",
        "image": "news-linear-module-correct-usage.png",
        "summary": "直线模组是一种非常好用的自动化设备，它有结构简单、节省空间、操作简单、维修方便、安装方便、等一系列优点。直线模组是继直线导轨、滚珠丝杆直线传动机构的自动化升级单元。",
        "paras": [
            "直线模组是一种非常好用的自动化设备，它有结构简单、节省空间、操作简单、维修方便、安装方便、等一系列优点。直线模组是继直线导轨、滚珠丝杆直线传动机构的自动化升级单元。直线模组可以通过各个单元的组合实现负载的直线、曲线运动，是轻负载的自动化更加灵活、定位更加精准。直线模组最早是在德国开发使用的，直线模组市场定位在光伏设备，上下料机械手、裁移设备、涂胶设备、贴片设备等，这种机械手直线模组能给这个行业的设备带来便利的点有：单体运动速度快、重复定位精度高、直线模组体质量轻、占设备空间小、寿命长。现在直线模组运用的范围一直在扩大。",
            "那么，自动化企业在使用直线模组的过程中需不需要定期做保养呢？答案是肯定的，下面由东莞启英机械给大家分析一下：",
            "1.防止生锈：不管是长期不使用，还是经常使用的直线模组，都需要定期做防锈，刷防锈漆，去除水份，保持干燥。",
            "2.备用电源保养：如果是配备了备用电源、电池的直线模组，那就更需要定期开启，顺便进行充电，保持备用电源、电池的电量。",
            "3.防尘罩的保养：如带防尘罩或其他防尘配套设备的，需要定期对其进行保养，定期检查是否还能正常运行，如长期不用的，考虑拆除防尘罩，单独存储。",
        ],
    },
    {
        "slug": "linear-module-price",
        "title": "直线模组多少钱一个？价格怎么算",
        "date": "2026-08-07",
        "image": "news-involution-strategy.png",
        "summary": "直线模组价格没有统一标准，主要看五方面：规格宽度、行程长度、传动方式、电机及配件、是否非标定制。",
        "paras": [
            "价格影响因素：直线模组价格没有统一标准，主要看五方面：规格宽度（60/80/100/120/140/170/220，越大用料越多越贵）、行程长度（行程加长导轨和丝杆/皮带成本同步增加）、传动方式（丝杆模组精度高成本高于同步带，全封闭结构高于半封闭）、电机及配件（是否配电机、感应器、拖链、安装座）、是否非标定制（开模和定制件加价）。",
            "市场参考价：常规60-80规格、500mm行程左右的半封闭丝杆模组，市场价一般在800-2000元区间；同规格同步带模组便宜20%-40%；全封闭结构、长行程或重载型号价格可达3000元以上。同型号不同厂家价差可达30%，建议对比精度和做工而非只看低价。",
            "规格常规半封闭丝杆(约)同步带(约)全封闭(约)：60规格/500mm 800-1200元 / 500-900元 / 1200-1800元；80规格/500mm 1000-1600元 / 700-1200元 / 1600-2400元；100规格/800mm 1500-2500元 / 1000-1800元 / 2500-3500元；120规格/1000mm 2000-3500元 / 1500-2500元 / 3500-5000元。注：以上为市场参考价，具体以选型参数报价为准，启英机械支持免费选型报价。",
            "怎么获得准确报价：报价格需要明确：行程长度、负载要求、定位精度、运行速度、是否配电机、安装方式（水平/侧挂/倒装）、使用环境（有无粉尘油污）。提供这些参数后可快速报价，启英机械支持免费选型与打样，联系电话13712894698。",
        ],
    },
    {
        "slug": "linear-module-accuracy-grade",
        "title": "直线模组精度等级怎么选",
        "date": "2026-08-07",
        "image": "news-linear-module-correct-usage.png",
        "summary": "直线模组重复定位精度分三档：滚珠丝杆模组±0.01-0.02mm、同步带模组±0.02-0.05mm、梯形丝杆±0.05-0.1mm。精度并非越高越好，需结合场景选择。",
        "paras": [
            "常见精度等级：需要±0.01mm以上？→是→滚珠丝杆模组；否→需要±0.05mm以内？→是→同步带模组；否→梯形丝杆模组。按此流程逐级判断，可快速锁定传动类型；再结合行程、负载选具体规格。",
            "直线模组重复定位精度一般分三档：滚珠丝杆模组（±0.01-0.02mm，最高可做到±0.005mm，配研磨丝杆+预压螺母）、同步带模组（±0.02-0.05mm，配防跳齿结构后可达±0.05）、梯形丝杆模组（±0.05-0.1mm，适合低成本工况）。",
            "按应用场景选精度：点胶机、CCD检测、精密装配需要±0.01-0.02mm选滚珠丝杆模组；锂电上下料、包装搬运、激光切割定位用±0.02-0.05mm的同步带模组即可；简单推送、限位类用途可选用梯形丝杆降低成本。精度并非越高越好，过高会造成浪费。",
            "精度与价格关系：以同规格为例：滚珠丝杆模组比同步带模组贵30%-60%；全封闭比半封闭贵20%-40%；研磨丝杆比轧制丝杆贵约一倍。选型时建议同时考虑长期使用后的精度保持性，滚珠丝杆模组维护得当可保持多年精度。",
        ],
    },
    {
        "slug": "cross-module-xy",
        "title": "十字模组是什么？XY轴滑台应用",
        "date": "2026-08-07",
        "image": "ph80.png",
        "summary": "十字模组（XY轴十字滑台）由两条直线模组垂直组合，实现平面内双向定位，广泛用于点胶机、焊锡机、CCD检测、贴标机等。",
        "paras": [
            "十字模组的结构：下模组（X轴，含底座+滑块）→上模组（Y轴，固定于X轴滑块上）→工件/治具安装在Y轴滑台面。叠加式结构紧凑，龙门式（桥式）适合大跨度。十字模组通常由两条直线模组组成：下模组（X轴）承载整体重量，上模组（Y轴）安装在X轴滑块上。结构形式分叠加式和龙门式两种，叠加式体积小适合轻型负载，龙门式（桥式）适合大行程和重负载场景。",
            "主要应用场景：点胶/涂胶设备（走XY轨迹）、自动焊锡机（焊点定位）、CCD视觉检测（相机XY移动）、贴标机/螺丝机（工件定位）、激光打标机（XY振镜替代）、小型分拣搬运等。行程从100mm到1000mm都可定制。",
            "定制要点：十字模组定制需明确：X/Y行程、Z向负载（Y轴负载含工件+上模组自重）、精度要求、速度、控制方式（脉冲/总线）。两条轴的精度会叠加，要求±0.02mm以下精度时两条轴都应选滚珠丝杆传动。启英机械可整套定制，电话13712894698。",
        ],
    },
    {
        "slug": "gantry-module",
        "title": "龙门架模组是什么？双驱龙门应用",
        "date": "2026-08-07",
        "image": "news-linear-module-correct-usage.png",
        "summary": "龙门架模组（双驱龙门）由两根同步驱动直线模组加横梁组成，刚性好、跨度大、速度快，用于大幅面点胶、激光切割、视觉检测、3C装配线等场景。",
        "paras": [
            "龙门结构优势：龙门架模组相比悬臂式结构的核心优势是刚性和稳定性：负载由两侧导轨共同支撑，无悬臂弯矩，可承载更大负载和更宽跨距（常见500mm-3000mm）；双驱同步后速度快、抖动小，适合高速高精度大幅面作业。",
            "典型应用：大幅面点胶机（面板、手机后盖点胶）、激光切割/打标机（大幅面光路移动）、PCB检测设备、3C装配线（跨工位搬运）、汽车零部件检测等。Y轴（横梁）行程和X轴行程按工件尺寸定制。",
            "选型注意事项：适用行业：3C电子装配、锂电设备、光伏组件、PCB检测、面板点胶、汽车零部件检测等大幅面高精度作业场景。双驱龙门需重点关注两轴同步性（建议同一驱动器+龙门算法或机械同步轴）、横梁刚度（避免高速时共振）、地基安装水平度。启英机械提供龙门架模组整体方案，含横梁加工与同步调试，电话13712894698。",
        ],
    },
]

COMPANY_NEWS_DATA = [
    {
        "slug": "qiying-predicts-ballscrew-trends",
        "title": "启英机械预测未来滚珠丝杠的发展趋势",
        "date": "2018-07-21",
        "image": "news-tbi-ballscrew-in-lathe.jpg",
        "summary": "多年以来，由于滚珠丝杠具有高效率、高精度、高刚度等特点，被广泛应用于机械、航天、航空、核工业等领域。",
        "paras": [
            "多年以来，由于滚珠丝杠具有高效率、高精度、高刚度等特点，被广泛应用于机械、航天、航空、核工业等领域。现在，滚珠丝杠副已成为机械传动与定位的精选部件。启英机械设备是一家丝杆制造技术相对成熟的企业，精密滚珠丝杠无论是质量还是精密度，都是国内丝杆行业的先行者。",
            ("预测未来滚珠丝杠的发展趋势", "未来直线模组奔着大型、重载、精密的方向去发展。滚珠丝杠副的发展以及在各个方面的创新，都可以实现机械装置的高速化、智能化模式，为机电一体化技术的发展提供了优越的条件。21世纪机电一体化技术将成为机械工业的主宰，为经济效益与社会效益带来显著的创新文明趋势。"),
            "东莞市启英机械设备有限公司是华南地区较具实力的传动元件生产厂家及服务商，公司客户遍布全国各地。主营产品包括直线模组、同步带模组、丝杆模组等精密传动元件，广泛应用于自动化设备、数控机床、电子装配等领域。",
        ],
    },
    {
        "slug": "2026-robot-industry-conference",
        "title": "2026机器人产业大会总结",
        "date": "2026-02-04",
        "image": "news-2026-robot-conference.webp",
        "summary": "本次2026年东莞机器人产业大会以“聚智赋能・智造未来”为核心，汇聚了机器人产业链上下游企业、行业专家及协会代表。",
        "paras": [
            ("（一）2026东莞机器人产业大会：锚定前沿，链接产业核心资源", "本次2026年东莞机器人产业大会以“聚智赋能・智造未来”为核心，汇聚了机器人产业链上下游企业、行业专家及协会代表，全方位展现了行业前沿技术与应用成果，是一场兼具专业性与实效性的产业盛会。大会主旨演讲与圆桌对话环节聚焦具身智能、AI与企业管理融合、工业质检智能化等核心议题，拓斯达、越疆科技等企业分享的场景化产品创新、跨行业应用案例，为我司突破技术瓶颈、优化产品布局提供了重要参考。"),
            ("公司概况", "东莞市启英机械设备有限公司成立于2012年2月。我们拥有高性价比、稳定可靠、快速响应、定制服务等优势，在工业模组行业深耕多年，10余年来历证了中国智能制造的萌芽及快速成长期，是中国智能制造的推动者及受益者之一，是国家高新技术企业和政府认定的规上企业。"),
            ("技术实力和竞争优势", "我们的产品广泛应用于精密机床、半导体、3C、新能源、医疗与航天等行业，是点胶机、喷涂设备、焊接设备、包装机械、搬运设备、喷涂机械、激光设备、雕刻机械的可靠选择。我们研发、生产、销售精密线性传动模组。经过多年的技术和市场沉淀，不负启英人的努力，终于打造出了国人自己的民族品牌，KEE已成为中国精密线性传动领军品牌之一。以可靠的品质、优良的性价比为中国智能制造添砖加瓦。"),
            ("总结", "此次大会之行，是一次学习之旅，更是一次聚力之旅。未来，我们将把本次收获转化为发展动力，持续打磨欧规模组、皮带模组、丝杆模组等核心产品，聚焦技术创新与场景适配，以更优质的直线传动解决方案，赋能工业机器人与自动化装备产业发展，与行业伙伴携手共绘智造新蓝图。"),
        ],
    },
    {
        "slug": "qiying-breaks-involution",
        "title": "启英是如何在内卷中谋发展",
        "date": "2022-05-10",
        "image": "news-involution-strategy.png",
        "summary": "从2020年起，“内卷”这个词便在主流知识界中被广泛流传。启英公司始终坚信“自主创新、智能制造”才是真正的对症良方。",
        "paras": [
            "从2020年起，“内卷”这个词便在主流知识界中被广泛流传。随着经济社会的发展和知识分享之风的流行，再加上每年大量高校毕业生的涌入加持，以往的行业知识壁垒正逐步被打破，各行业的准入门槛也逐渐降低。同一行业的企业数量的增加，往往导致同类产品的供给量的加大，进而加剧同类产品的内卷，导致如今产品同质化的现象越来越严重。对此，大部分企业为了生存不得不选择走价格战的道路来争夺本来就有限的国内消费市场。",
            "那么，东莞市启英机械设备有限公司是如何打破产品内卷、同质化的困局呢？",
            ("技术创新", "面对产品日益内卷与同质化，部分企业试图通过拓展海外市场来解决当前的燃眉之急。然而，这只能解决一时之困。对于产品的内卷与同质化，启英公司始终坚信“自主创新、智能制造”才是真正的对症良方，才是企业可持续发展的制胜法宝。为此，自2020年起，启英公司不断加大其KEE品牌直线模组核心技术的研发投入，在同步带模组项目与丝杠模组项目的生产工艺上都取得了显著成效，且在丝杆模组静音降噪方面取得了重大突破，并把丝杆模组的底座平面度控制到0.02内，实现了丝杆直线模组的“静运作”，为广大企业解决了生产制造过程中的噪音难题。启英直线模组以“静”制胜，从智能机械手、物流仓储到液晶面板、生物制药，都有启英静音模组的应用实例。"),
            ("质管系统", "东莞市启英机械设备有限公司，作为一家专业从事直线模组的研发、制造、销售于一体的企业，始终以“质量是市场赋予的使命”为理念，严格把控产品质量，并为此组建了一支经验丰富的，拥有先进检测技术和手段的技术团队，为稳定产品质量保驾护航。"),
            "东莞市启英机械设备有限公司为了不断提高自身的科研水平和行业市场的宏观把控力，从2020年起便致力于加入东莞智能制造行业协会，并于2021年正式加入成为“东莞市万江智能制造行业协会”的一员，为东莞市智能制造的攻坚克难贡献出自身的“智能量”！",
        ],
    },
]

def news_thumb(img):
    """新闻卡片缩略图文件名：thumb_<原名无扩展名>.jpg（由 gen_news_thumbs.py 生成）"""
    return "thumb_" + img.rsplit(".", 1)[0] + ".jpg"

def news_section(section):
    """新闻资讯分类页（产品中心同款：每个分类独立页面，胶囊导航点击切换）"""
    if section == "company":
        title = "公司新闻"
        intro = "了解KEE启英最新企业动态、产品交付与展会资讯。"
        # 所有新闻均按时间倒序（最新在上）排列，新增新闻自动遵循此规则
        company_items = sorted(COMPANY_NEWS_DATA, key=lambda c: c["date"], reverse=True)
        rows_html = (
            '<div class="news-list" style="display:flex;flex-direction:column;gap:16px">'
            + "".join(
                f'<a class="news-item case-link" href="news-{c["slug"]}.html"><div class="pic"><img src="../images/{news_thumb(c["image"])}" alt="{c["title"]}"></div>'
                f'<div class="body"><h4>{c["title"]}</h4><div class="date">{c["date"]}</div>'
                f'<p>{c["summary"]}</p></div><span class="more">查看详情</span></a>'
                for c in company_items
            )
            + '</div>'
        )
    else:  # industry -> 行业动态（应用案例 + 行业资讯 合并为单一列表，按时间倒序）
        title = "行业动态"
        intro = "KEE启英行业动态：汇集客户应用案例、技术干货与行业一线资讯，助您把握直线模组应用趋势。"
        # 合并两类数据，统一按时间倒序（最新在上）排序
        combined = []
        for c in CASE_DATA:
            combined.append({
                "kind": "case", "slug": c["slug"], "image": c["image"], "title": c["title"],
                "tag": c["tag"], "year": c["year"], "customer": c["customer"], "summary": c["summary"],
                "sort": (c["year"] + "-01-01") if c.get("year") else "1900-01-01",
            })
        for n in INDUSTRY_NEWS_DATA:
            combined.append({
                "kind": "news", "slug": n["slug"], "title": n["title"], "date": n["date"],
                "summary": n["summary"], "image": n["image"],
                "sort": n["date"] if n.get("date") else "1900-01-01",
            })
        combined.sort(key=lambda x: x["sort"], reverse=True)
        rows = []
        for it in combined:
            if it["kind"] == "case":
                rows.append(
                    f'<a class="news-item case-link" href="case-{it["slug"]}.html"><div class="pic"><img src="../images/{news_thumb(it["image"])}" alt="{it["title"]}"></div>'
                    f'<div class="body"><h4>{it["title"]}</h4>'
                    f'<div class="date">合作时间：{it["year"]} · 客户：{it["customer"]}</div>'
                    f'<p>{it["summary"]}</p></div><span class="more">查看详情</span></a>'
                )
            else:
                rows.append(
                    f'<a class="news-item case-link" href="industry-{it["slug"]}.html"><div class="pic"><img src="../images/{news_thumb(it["image"])}" alt="{it["title"]}"></div>'
                    f'<div class="body"><h4>{it["title"]}</h4><div class="date">{it["date"]}</div>'
                    f'<p>{it["summary"]}</p></div><span class="more">查看详情</span></a>'
                )
        rows_html = '<div class="news-list" style="display:flex;flex-direction:column;gap:16px">' + "".join(rows) + '</div>'
    body = f'''<div class="page-banner"><div class="container"><h2>{title}</h2></div></div>
{news_nav(section)}
<div class="crumb-bar"><div class="container"><a href="../index.html">首页</a> &gt; <a href="company.html">新闻资讯</a> &gt; {title}</div></div>
<div class="page-main"><div class="container"><div class="content">
<h2 class="sec-h2">{title}</h2>
<p>{intro}</p>
{rows_html}
</div></div></div>'''
    seo = {
        "title": title + "-KEE启英新闻资讯",
        "desc": intro,
        "keywords": "新闻资讯," + title + ",KEE启英",
        "canonical": "https://www.kee-qy.com/news/" + section + ".html",
        "jsonld": [_jsonld_breadcrumb([
            ("首页", "https://www.kee-qy.com/"),
            ("新闻资讯", "https://www.kee-qy.com/news/company.html"),
            (title, "https://www.kee-qy.com/news/" + section + ".html"),
        ])],
    }
    return wrap(body, f"news/{section}.html", "../", seo, body_class="home inner news")

# ===================== 上一篇 / 下一篇 导航 =====================
def prev_next_nav(ordered, cur_slug):
    """ordered: 列表(显示顺序, 最新在上) 元素为 dict{slug,url,title}；返回上一篇/下一篇 HTML。"""
    idx = next((i for i, v in enumerate(ordered) if v["slug"] == cur_slug), None)
    if idx is None:
        return ""
    prev = ordered[idx - 1] if idx > 0 else None
    nxt = ordered[idx + 1] if idx + 1 < len(ordered) else None

    def cell(item, side):
        if not item:
            return '<span class="pn-cell pn-empty"></span>'
        label = "← 上一篇" if side == "prev" else "下一篇 →"
        return (f'<a class="pn-cell {side}" href="{item["url"]}">'
                f'<span class="pn-label">{label}</span>'
                f'<span class="pn-title">{item["title"]}</span></a>')
    return f'<div class="post-nav">{cell(prev, "prev")}{cell(nxt, "next")}</div>'


# ===================== 应用案例详情页 =====================
def case_detail(c):
    tag = c["tag"]; title = c["title"]; customer = c["customer"]
    product = c["product"]; year = c["year"]; image = c["image"]; slug = c["slug"]; summary = c["summary"]
    text = ""
    for p in c["paras"]:
        if isinstance(p, tuple):
            text += f'<h3 class="case-sub">{p[0]}</h3><p>{p[1]}</p>'
        else:
            text += f'<p>{p}</p>'
    ordered = [{"slug": x["slug"], "url": f"case-{x['slug']}.html", "title": x["title"]}
               for x in sorted(CASE_DATA, key=lambda x: x["year"], reverse=True)]
    nav = prev_next_nav(ordered, slug)
    body = f'''<div class="page-banner"><div class="container"><h2>应用案例</h2><div class="en-b">CUSTOMER CASE</div></div></div>
<div class="crumb-bar"><div class="container"><a href="../index.html">首页</a> &gt; <a href="industry.html">新闻资讯</a> &gt; <a href="industry.html">行业动态</a> &gt; {title}</div></div>
<div class="page-main"><div class="container"><div class="content">
<article class="case-detail">
  <span class="case-tag">{tag}</span>
  <h1 class="case-detail-title">{title}</h1>
  <div class="case-meta"><span>客户：<b>{customer}</b></span><span>合作产品：<b>{product}</b></span><span>合作时间：<b>{year}</b></span></div>
  <div class="case-detail-pic"><img src="../images/{image}" alt="{title}"></div>
  <div class="case-detail-text">{text}</div>
  <div class="case-cta">需要同类方案？欢迎联系 <a href="tel:{SITE["tel1"]}">潘小姐 {SITE["tel1"]}</a>（微信同号），获取直线模组选型与定制支持。</div>
  {nav}
  <div class="case-back"><a href="industry.html">← 返回行业动态</a></div>
</article>
</div></div></div>'''
    seo = {
        "title": title + "-应用案例-KEE启英",
        "desc": summary,
        "keywords": "应用案例," + customer + "," + product + ",KEE启英",
        "canonical": "https://www.kee-qy.com/news/case-" + slug + ".html",
        "jsonld": [_jsonld_breadcrumb([
            ("首页", "https://www.kee-qy.com/"),
            ("新闻资讯", "https://www.kee-qy.com/news/company.html"),
            (title, "https://www.kee-qy.com/news/case-" + slug + ".html"),
        ])],
    }
    return wrap(body, "news/case-" + slug + ".html", "../", seo, body_class="home inner case-detail-page")

# ===================== 公司新闻详情页 =====================
def company_news_detail(c):
    title = c["title"]; date = c["date"]; image = c["image"]; slug = c["slug"]; summary = c["summary"]
    text = ""
    for p in c["paras"]:
        if isinstance(p, tuple):
            text += f'<h3 class="case-sub">{p[0]}</h3><p>{p[1]}</p>'
        else:
            text += f'<p>{p}</p>'
    ordered = [{"slug": x["slug"], "url": f"news-{x['slug']}.html", "title": x["title"]}
               for x in sorted(COMPANY_NEWS_DATA, key=lambda x: x["date"], reverse=True)]
    nav = prev_next_nav(ordered, slug)
    body = f'''<div class="page-banner"><div class="container"><h2>公司新闻</h2><div class="en-b">COMPANY NEWS</div></div></div>
<div class="crumb-bar"><div class="container"><a href="../index.html">首页</a> &gt; <a href="company.html">新闻资讯</a> &gt; <a href="company.html">公司新闻</a> &gt; {title}</div></div>
<div class="page-main"><div class="container"><div class="content">
<article class="case-detail">
  <h1 class="case-detail-title">{title}</h1>
  <div class="case-meta"><span>发布时间：<b>{date}</b></span></div>
  <div class="case-detail-pic"><img src="../images/{image}" alt="{title}"></div>
  <div class="case-detail-text">{text}</div>
  <div class="case-cta">如需了解更多KEE启英产品动态，欢迎联系 <a href="tel:{SITE["tel1"]}">潘小姐 {SITE["tel1"]}</a>（微信同号）。</div>
  {nav}
  <div class="case-back"><a href="company.html">← 返回公司新闻列表</a></div>
</article>
</div></div></div>'''
    seo = {
        "title": title + "-公司新闻-KEE启英",
        "desc": summary,
        "keywords": "公司新闻," + title + ",KEE启英",
        "canonical": "https://www.kee-qy.com/news/news-" + slug + ".html",
        "jsonld": [_jsonld_breadcrumb([
            ("首页", "https://www.kee-qy.com/"),
            ("新闻资讯", "https://www.kee-qy.com/news/company.html"),
            (title, "https://www.kee-qy.com/news/news-" + slug + ".html"),
        ])],
    }
    return wrap(body, "news/news-" + slug + ".html", "../", seo, body_class="home inner news-detail-page")

def industry_news_detail(c):
    title = c["title"]; date = c["date"]; image = c["image"]; slug = c["slug"]; summary = c["summary"]
    text = ""
    for p in c["paras"]:
        if isinstance(p, tuple):
            text += f'<h3 class="case-sub">{p[0]}</h3><p>{p[1]}</p>'
        else:
            text += f'<p>{p}</p>'
    combined = []
    for x in CASE_DATA:
        combined.append({"slug": x["slug"], "url": f"case-{x['slug']}.html", "title": x["title"],
                         "sort": (x["year"] + "-01-01") if x.get("year") else "1900-01-01"})
    for n in INDUSTRY_NEWS_DATA:
        combined.append({"slug": n["slug"], "url": f"industry-{n['slug']}.html", "title": n["title"],
                         "sort": n["date"] if n.get("date") else "1900-01-01"})
    combined.sort(key=lambda z: z["sort"], reverse=True)
    nav = prev_next_nav(combined, slug)
    body = f'''<div class="page-banner"><div class="container"><h2>行业动态</h2><div class="en-b">INDUSTRY NEWS</div></div></div>
<div class="crumb-bar"><div class="container"><a href="../index.html">首页</a> &gt; <a href="industry.html">新闻资讯</a> &gt; <a href="industry.html">行业动态</a> &gt; {title}</div></div>
<div class="page-main"><div class="container"><div class="content">
<article class="case-detail">
  <h1 class="case-detail-title">{title}</h1>
  <div class="case-meta"><span>发布时间：<b>{date}</b></span></div>
  <div class="case-detail-pic"><img src="../images/{image}" alt="{title}"></div>
  <div class="case-detail-text">{text}</div>
  <div class="case-cta">如需了解更多KEE启英产品资讯，欢迎联系 <a href="tel:{SITE["tel1"]}">潘小姐 {SITE["tel1"]}</a>（微信同号）。</div>
  {nav}
  <div class="case-back"><a href="industry.html">← 返回行业动态列表</a></div>
</article>
</div></div></div>'''
    seo = {
        "title": title + "-行业动态-KEE启英",
        "desc": summary,
        "keywords": "行业动态," + title + ",KEE启英",
        "canonical": "https://www.kee-qy.com/news/industry-" + slug + ".html",
        "jsonld": [_jsonld_breadcrumb([
            ("首页", "https://www.kee-qy.com/"),
            ("新闻资讯", "https://www.kee-qy.com/news/industry.html"),
            (title, "https://www.kee-qy.com/news/industry-" + slug + ".html"),
        ])],
    }
    return wrap(body, "news/industry-" + slug + ".html", "../", seo, body_class="home inner news-detail-page")

# ===================== 联系我们 =====================
# 百度地图嵌入块（key / 地址 / 公司名 由 SITE 注入）；优先按公司名 POI 搜索定位，fallback 地址解析
MAP_HTML = '''<div id="company-map" style="height:340px;width:100%;border-radius:8px;overflow:hidden;background:#EEEDFE"></div>
<script>
(function(){
  var isPreview = /github\\.io$/.test(location.hostname);
  var mapEl = document.getElementById('company-map');
  var form = document.getElementById('inquiryForm');
  var msg = document.getElementById('formMsg');
  var btn = document.getElementById('submitBtn');
  function setMsg(type, text){
    msg.className = 'form-msg ' + type;
    msg.textContent = text;
    msg.style.display = 'block';
  }
  if (isPreview) {
    // ===== GitHub Pages 预览：百度地图 AK 白名单不含 github.io → 静态位置卡 =====
    mapEl.innerHTML = '<div style="height:100%;width:100%;box-sizing:border-box;padding:28px 20px;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#EEEDFE 0%,#dde6f5 100%)">'
      + '<div style="text-align:center;max-width:580px">'
      +   '<div style="font-size:46px;line-height:1;margin-bottom:10px">📍</div>'
      +   '<div style="font-size:18px;font-weight:600;color:#1a2342;margin-bottom:10px">__COMPANY__</div>'
      +   '<div style="font-size:14px;color:#4a5578;line-height:1.8;margin-bottom:18px">广东省东莞市寮步镇沿河南路11号<br>松湖智谷科技产业园<strong>2栋（F2栋）402室</strong></div>'
      +   '<div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap">'
      +     '<a href="https://map.baidu.com/search/%E5%90%AF%E8%8B%B1%E6%9C%BA%E6%A2%B0%E8%AE%BE%E5%A4%87%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8" target="_blank" rel="noopener" style="padding:9px 18px;background:#135aa3;color:#fff;border-radius:4px;text-decoration:none;font-size:14px;display:inline-block">百度地图</a>'
      +     '<a href="https://uri.amap.com/search?keyword=%E5%90%AF%E8%8B%B1%E6%9C%BA%E6%A2%B0%E8%AE%BE%E5%A4%87%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8" target="_blank" rel="noopener" style="padding:9px 18px;background:#00b6f7;color:#fff;border-radius:4px;text-decoration:none;font-size:14px;display:inline-block">高德地图</a>'
      +     '<a href="https://www.google.com/maps/search/?api=1&query=%E6%9D%BE%E6%B9%96%E6%99%BA%E8%B0%B7%E7%A7%91%E6%8A%80%E4%BA%A7%E4%B8%9A%E5%9B%AD+%E4%B8%9C%E8%8E%9E" target="_blank" rel="noopener" style="padding:9px 18px;background:#4285f4;color:#fff;border-radius:4px;text-decoration:none;font-size:14px;display:inline-block">Google Maps</a>'
      +   '</div>'
      +   '<div style="margin-top:16px;font-size:12px;color:#8a93a6">GitHub Pages 预览 · 百度地图 AK 白名单不含 github.io</div>'
      + '</div></div>';
    // ===== 表单：预览模式用 mailto 唤起邮件客户端 =====
    if (form) {
      form.addEventListener('submit', function(e){
        e.preventDefault();
        e.stopImmediatePropagation();
        var name = form.name.value.trim();
        var phone = form.phone.value.trim();
        var model = form.model.value.trim();
        var detail = form.detail.value.trim();
        [form.name, form.phone, form.model].forEach(function(f){ f.classList.remove('invalid'); });
        var ok = true, firstBad = null;
        if(!name){ form.name.classList.add('invalid'); ok=false; if(!firstBad) firstBad=form.name; }
        if(!phone || !/^[0-9\\-\\+\\s]{6,20}$/.test(phone)){ form.phone.classList.add('invalid'); ok=false; if(!firstBad) firstBad=form.phone; }
        if(!model){ form.model.classList.add('invalid'); ok=false; if(!firstBad) firstBad=form.model; }
        if(!ok){
          setMsg('error','提交失败：请完善标红项（称呼、联系电话、所需型号为必填，电话格式需正确）。');
          if(firstBad) firstBad.focus();
          return;
        }
        var subject = '【官网询价】' + name + ' - ' + model;
        var body = '称呼：' + name + '\\n电话：' + phone + '\\n所需型号：' + model + '\\n需求描述：' + (detail || '（无）') + '\\n\\n—— 来自 GitHub Pages 预览站 jery7799.github.io/kee-qy';
        var mailto = 'mailto:panjie@kee-qy.com?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
        setMsg('success','正在唤起您的默认邮件客户端…若未弹出，请将以上信息发送至 panjie@kee-qy.com');
        try { window.location.href = mailto; } catch(err) { window.open(mailto); }
      }, true);
    }
  } else {
    // ===== 生产站：动态加载百度地图 + callback 触发 init =====
    window.__companyMapReady = false;
    function initCompanyMap(){
      window.__companyMapReady = true;
      var map = new BMap.Map("company-map");
      function setMarker(point){
        map.centerAndZoom(point, 17);
        var marker = new BMap.Marker(point);
        map.addOverlay(marker);
        var opts = { width: 240, title: "__COMPANY__" };
        var info = new BMap.InfoWindow("__ADDR__", opts);
        marker.addEventListener("click", function(){ map.openInfoWindow(info, point); });
        map.openInfoWindow(info, point);
      }
      var local = new BMap.LocalSearch(map, {
        renderOptions: { map: null, panel: null, autoViewport: false },
        onSearchComplete: function(results){
          if (local.getStatus() === BMAP_STATUS_SUCCESS && results && results.getPoi(0)) {
            setMarker(results.getPoi(0).point);
            return;
          }
          fallbackGeo();
        }
      });
      function fallbackGeo(){
        var geo = new BMap.Geocoder();
        geo.getPoint("__ADDR__", function(point){
          if (point) { setMarker(point); }
          else { mapEl.innerHTML = '<div style="height:100%;display:flex;align-items:center;justify-content:center;color:#8a93a6;padding:0 16px;text-align:center">地址解析失败，请检查 SITE.addr 或百度 AK 的权限</div>'; }
        }, "东莞市");
      }
      try { local.search("__COMPANY__"); }
      catch(e) { fallbackGeo(); }
    }
    setTimeout(function(){
      if (!window.__companyMapReady) {
        mapEl.innerHTML = '<div style="height:100%;display:flex;align-items:center;justify-content:center;color:#8a93a6;padding:0 16px;text-align:center">地图加载失败：请在 _build.py 的 SITE.baidu_ak 填入有效的百度地图 AK</div>';
      }
    }, 4000);
    var s = document.createElement('script');
    s.type = 'text/javascript';
    s.src = '__BAIDU_SRC__&callback=initCompanyMap';
    document.body.appendChild(s);
  }
})();
</script>'''
PREVIEW_FLAG_JS = r'<script>window.__isStaticPreview = /github\.io$/.test(location.hostname);</script>'

def contact():
    # 询价表单前端校验 + 成功/失败反馈（纯静态站无后端，成功为模拟提交）
    FORM_JS = r'''
<script>
(function(){
  var form = document.getElementById('inquiryForm');
  if (!form) return;
  if (window.__isStaticPreview) return; // GitHub Pages 预览：表单改走 mailto
  var msg = document.getElementById('formMsg');
  var btn = document.getElementById('submitBtn');
  function setMsg(type, text){
    msg.className = 'form-msg ' + type;
    msg.textContent = text;
    msg.style.display = 'block';
  }
  function validate(){
    var ok = true, firstBad = null;
    [form.name, form.phone, form.model].forEach(function(f){ f.classList.remove('invalid'); });
    if(!form.name.value.trim()){ form.name.classList.add('invalid'); ok=false; if(!firstBad) firstBad=form.name; }
    var phone = form.phone.value.trim();
    if(!phone){ form.phone.classList.add('invalid'); ok=false; if(!firstBad) firstBad=form.phone; }
    else if(!/^[0-9\-\+\s]{6,20}$/.test(phone)){ form.phone.classList.add('invalid'); ok=false; if(!firstBad) firstBad=form.phone; }
    if(!form.model.value.trim()){ form.model.classList.add('invalid'); ok=false; if(!firstBad) firstBad=form.model; }
    return {ok:ok, firstBad:firstBad};
  }
  form.addEventListener('submit', function(e){
    e.preventDefault();
    var r = validate();
    if(!r.ok){
      setMsg('error','提交失败：请完善标红项（称呼、联系电话、所需型号为必填，电话格式需正确）。');
      if(r.firstBad) r.firstBad.focus();
      return;
    }
    btn.disabled = true; btn.textContent = '提交中…';
    var action = form.getAttribute('action');
    if(action && action.trim() !== ''){
      // 上线模式：真实提交到 form-handler.php
      fetch(action, { method:'POST', body: new FormData(form) })
        .then(function(res){ return res.json(); })
        .then(function(data){
          btn.disabled = false; btn.textContent = '提交询价';
          if(data && data.ok){
            setMsg('success', (data.msg || '提交成功！我们已收到您的询价，会尽快与您联系。'));
            form.reset();
          } else {
            setMsg('error', (data && data.msg) || '提交失败，请稍后重试或直接电话联系。');
          }
        })
        .catch(function(){
          btn.disabled = false; btn.textContent = '提交询价';
          setMsg('error','网络异常，提交失败，请稍后重试或直接电话联系。');
        });
    } else {
      // 本地预览模式：前端模拟提交反馈
      setTimeout(function(){
        setMsg('success','提交成功！我们已收到您的询价，会尽快与您联系。');
        form.reset();
        btn.disabled = false; btn.textContent = '提交询价';
        try { msg.scrollIntoView({behavior:'smooth', block:'center'}); } catch(e){}
      }, 600);
    }
  });
})();
</script>
'''
    baidu_src = "https://api.map.baidu.com/api?v=3.0&ak=" + SITE["baidu_ak"]
    if SITE.get("baidu_sk"):
        baidu_src += "&s=" + SITE["baidu_sk"]
    map_block = MAP_HTML.replace('__BAIDU_SRC__', baidu_src).replace('__ADDR__', SITE['addr']).replace('__COMPANY__', SITE['company'])
    FORM_LIVE = SITE.get("form_live", False)
    form_action = "form-handler.php" if FORM_LIVE else ""
    body = f'''<div class="page-banner"><div class="container"><h2>联系我们</h2></div></div>
{sub_nav([("contact", "联系方式"), ("map", "公司地图")], "contact")}
<div class="crumb-bar"><div class="container"><a href="../index.html">首页</a> &gt; 联系我们</div></div>
<div class="page-main"><div class="container"><div class="content" id="contact">
<h2>联系方式</h2>
<p>无论您需要选型咨询、非标定制还是批量采购，欢迎随时联系我们：</p>
<div class="contact-grid">
  <div class="contact-card">
    <h3 class="card-title">联系方式</h3>
    <ul class="contact-info">
      <li><b>销售电话</b>{SITE['tel1']}（潘小姐）</li>
      <li><b>电子邮箱</b>{SITE['email']}</li>
      <li><b>公司地址</b>{SITE['addr']}</li>
    </ul>
  </div>
  <div class="inquiry-card">
    <h3 class="card-title">快速询价</h3>
    <p class="card-sub">填写下方信息，我们将尽快与您联系</p>
    <form id="inquiryForm" class="inquiry-form" method="post" action="{form_action}" novalidate>
      <div class="field">
        <label>您的称呼 <span class="req">*</span></label>
        <input type="text" name="name" placeholder="如：张先生">
      </div>
      <div class="field">
        <label>联系电话 <span class="req">*</span></label>
        <input type="tel" name="phone" placeholder="手机或座机">
      </div>
      <div class="field">
        <label>所需型号/规格 <span class="req">*</span></label>
        <input type="text" name="model" placeholder="如：SF80 丝杆模组 / KK86">
      </div>
      <div class="field">
        <label>需求描述</label>
        <textarea name="detail" rows="4" placeholder="行程 / 负载 / 精度 / 数量等"></textarea>
      </div>
      <div id="formMsg" class="form-msg" style="display:none"></div>
      <button type="submit" id="submitBtn" class="btn-submit">提交询价</button>
      <input type="text" name="website" class="hp-field" tabindex="-1" autocomplete="off" aria-hidden="true">
    </form>
  </div>
</div>
{PREVIEW_FLAG_JS}
{FORM_JS}
<h2 id="map">公司地图</h2>
<p>公司位于{SITE['addr']}，地图位置如下（百度地图，可按地址自动定位）：</p>
{map_block}
</div></div></div>'''
    seo = {
        "title": "联系我们-直线模组采购询价-KEE启英",
        "desc": "联系东莞市启英机械设备有限公司，直线模组选型咨询、非标定制、批量采购。电话13712894698（潘小姐），邮箱panjie@kee-qy.com。",
        "keywords": "联系我们,直线模组报价,KEE启英,采购询价,13712894698",
        "canonical": "https://www.kee-qy.com/contact/index.html",
        "jsonld": [_jsonld_breadcrumb([
            ("首页", "https://www.kee-qy.com/"),
            ("联系我们", "https://www.kee-qy.com/contact/index.html"),
        ])],
    }
    return wrap(body, "contact/index.html", "../", seo, body_class="home inner")

# ===================== 写入 =====================
def write(path, html):
    full = os.path.join(BASE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)
    print("生成:", path)

# ===================== sitemap & robots =====================
def gen_sitemap():
    """生成 sitemap.xml（百度/必应收录清单）"""
    base = "https://www.kee-qy.com"
    urls = [
        (base + "/", "1.0", "daily"),
        (base + "/search.html", "0.5", "monthly"),
        (base + "/about/index.html", "0.8", "monthly"),
        (base + "/advantage/index.html", "0.7", "monthly"),
        (base + "/news/company.html", "0.6", "weekly"),
        (base + "/news/industry.html", "0.6", "weekly"),
        (base + "/contact/index.html", "0.8", "monthly"),
    ]
    for key in SERIES:
        urls.append((f"{base}/products/{key}/index.html", "0.9", "weekly"))
        if key in DETAIL_SPLIT:
            for m in SERIES[key][2]:
                href = "detail.html" if m == SERIES[key][2][0] else f"detail-{_model_page(m).lower()}.html"
                urls.append((f"{base}/products/{key}/{href}", "0.8", "monthly"))
        else:
            urls.append((f"{base}/products/{key}/detail.html", "0.8", "monthly"))
    for c in CASE_DATA:
        urls.append((f"{base}/news/case-{c['slug']}.html", "0.6", "monthly"))
    for c in COMPANY_NEWS_DATA:
        urls.append((f"{base}/news/news-{c['slug']}.html", "0.6", "monthly"))
    for n in INDUSTRY_NEWS_DATA:
        urls.append((f"{base}/news/industry-{n['slug']}.html", "0.6", "monthly"))
    entries = "\n".join(
        f'  <url>\n    <loc>{loc}</loc>\n    <changefreq>{freq}</changefreq>\n    <priority>{pri}</priority>\n  </url>'
        for loc, pri, freq in urls
    )
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{entries}
</urlset>'''

def gen_robots():
    return f'''User-agent: *
Allow: /
Disallow: /_build.py

Sitemap: https://www.kee-qy.com/sitemap.xml
'''

if __name__ == "__main__":
    PAGE_TITLE = "KEE启英-直线模组_滑台模组_十字模组_龙门架模组_非标自动化设备_东莞市启英机械设备有限公司"
    PAGE_DESC = "东莞市启英机械设备有限公司专业生产直线模组、滑台模组、十字模组、龙门架模组、多轴滑台、点胶机及非标自动化设备，自有精密加工设备，支持非标定制。"
    KEE_NAME = "KEE启英"

    write("index.html", index())
    write("search.html", search())
    for key in SERIES:
        write(f"products/{key}/index.html", series_page(key))
        if key in DETAIL_SPLIT:
            for m in SERIES[key][2]:
                path = "detail.html" if m == SERIES[key][2][0] else f"detail-{_model_page(m).lower()}.html"
                write(f"products/{key}/{path}", series_detail_model(key, m))
        else:
            write(f"products/{key}/detail.html", series_detail(key))
    write("about/index.html", about())
    write("advantage/index.html", advantage())
    write("news/company.html", news_section("company"))
    write("news/industry.html", news_section("industry"))
    for c in CASE_DATA:
        write(f"news/case-{c['slug']}.html", case_detail(c))
    for c in COMPANY_NEWS_DATA:
        write(f"news/news-{c['slug']}.html", company_news_detail(c))
    for n in INDUSTRY_NEWS_DATA:
        write(f"news/industry-{n['slug']}.html", industry_news_detail(n))
    write("contact/index.html", contact())
    write("sitemap.xml", gen_sitemap())
    write("robots.txt", gen_robots())
    print("\n全部页面生成完成（含 sitemap.xml / robots.txt）")
