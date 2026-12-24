/* Theme độc lập: mọi chuyển động đều tua được qua timeline của engine. */
(() => {
  const safe = value => String(value ?? '').normalize('NFC').replace(/[&<>"']/g,
    c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  if (new URLSearchParams(location.search).has('overlay')) document.documentElement.classList.add('anh-ai-overlay');
  window.GSAP_SCENES = window.GSAP_SCENES || {};
  L.photo = sc => {
    window.GSAP_SCENES[sc.id] = (tl, el, scene) => {
      const duration = scene.dur;
      const motion = {
        'zoom-in': [{scale:1}, {scale:1.12}],
        'zoom-out': [{scale:1.12}, {scale:1}],
        'pan-left': [{scale:1.12,xPercent:3}, {scale:1.12,xPercent:-3}],
        'pan-right': [{scale:1.12,xPercent:-3}, {scale:1.12,xPercent:3}],
        'drift-up': [{scale:1.12,yPercent:3}, {scale:1.12,yPercent:-3}]
      }[scene.chuyen_dong] || [{scale:1}, {scale:1.12}];
      tl.fromTo(el.querySelector('.ai-camera'), {xPercent:0,yPercent:0,...motion[0]},
        {...motion[1],duration,ease:'sine.inOut'}, 0);
      if (scene.nhan) {
        tl.fromTo(el.querySelector('.ai-label-text'), {opacity:0,y:8},
          {opacity:1,y:0,duration:.5,ease:'power1.out'}, .6);
        tl.fromTo(el.querySelector('.ai-label path'), {drawSVG:'0%'},
          {drawSVG:'100%',duration:.85,ease:'power1.inOut'}, .6);
        tl.fromTo(el.querySelector('.ai-label circle'), {opacity:0},
          {opacity:1,duration:.25}, 1.2);
      }
      if (scene.endcard) {
        tl.fromTo(el.querySelector('.ai-end-dim'),{opacity:0},{opacity:1,duration:.6,ease:'power1.out'},.1);
        tl.fromTo(el.querySelector('.ai-end-logo'),{opacity:0,letterSpacing:'2px',y:14},{opacity:1,letterSpacing:'9px',y:0,duration:1,ease:'power2.out'},.3);
        tl.fromTo(el.querySelector('.ai-end-line'),{scaleX:0},{scaleX:1,duration:.7,ease:'power1.inOut'},.8);
        tl.fromTo(el.querySelector('.ai-end-tag'),{opacity:0,y:10},{opacity:1,y:0,duration:.6,ease:'power1.out'},1.1);
        tl.fromTo(el.querySelector('.ai-end-cta'),{opacity:0},{opacity:1,duration:.5},1.6);
        tl.to(el.querySelector('.ai-end-cta'),{opacity:.45,duration:.6,yoyo:true,repeat:Math.max(1,Math.floor((duration-2.2)/.6)),ease:'sine.inOut'},2.1);
      }
      scene.L.forEach((line, i) => {
        const paragraph = el.querySelectorAll('.ai-karaoke')[i];
        const words = paragraph.querySelectorAll('.ai-word');
        tl.set(paragraph,{visibility:'visible'},line.t0);
        words.forEach((word,k) => tl.fromTo(word,{opacity:.25},
          {opacity:1,duration:Math.min(.1,(line.t1-line.t0)/words.length),ease:'power1.out'},
          line.t0+k*(line.t1-line.t0)/words.length));
        tl.set(paragraph,{visibility:'hidden'},line.t1+.25);
      });
    };
    return `<div class="ai-photo"><div class="ai-camera"><img src="${safe(sc.image)}" alt=""></div><div class="ai-shade"></div>
      ${sc.nhan ? `<div class="ai-label"><div class="ai-label-text">${safe(sc.nhan)}</div><svg viewBox="0 0 1080 1920"><path d="M108 710 H340 L540 960"/><circle cx="540" cy="960" r="4"/></svg></div>` : ''}
      ${sc.endcard ? `<div class="ai-endcard"><div class="ai-end-dim"></div><div class="ai-end-logo">${safe((typeof TL!=='undefined'&&TL.logo)||'BÍ ẨN CƠ THỂ')}</div><div class="ai-end-line"></div><div class="ai-end-tag">${safe(sc.endcard.tag||'')}</div><div class="ai-end-cta">${safe(sc.endcard.cta||'')}</div></div>` : ''}
      ${sc.lines.map(line=>`<div class="ai-karaoke${sc.endcard?' ai-karaoke-end':''}" style="visibility:hidden">${line.trim().split(/\s+/u).map(word=>`<span class="ai-word">${safe(word)}</span>`).join(' ')}</div>`).join('')}
      <div class="ai-logo">${safe((typeof TL!=='undefined'&&TL.logo)||'BÍ ẨN CƠ THỂ')}</div></div>`;
  };
  // Giữ cảnh trước phủ kín nền, cảnh mới hòa vào trong 0,45 giây.
  // Không đổi mốc lời đọc; seek lại cảnh trước để kết quả không phụ thuộc lịch sử tua.
  window.THEME_TICK = (t, cur, entries) => {
    entries.forEach((entry,i) => {
      const local = t-entry.sc.start;
      const active = local>=0 && local<entry.sc.dur;
      const under = i===cur-1 && t-entries[cur].sc.start<.45;
      entry.el.style.display=active||under?'block':'none';
      entry.el.style.opacity=active && i>0 ? clamp(local/.45) : 1;
      if(under) window.VIDEO_GSAP.seek(entry,entry.sc.dur);
    });
  };
})();
