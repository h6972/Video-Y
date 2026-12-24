/* Chỉ được build.py chèn cho dự án bật GSAP. Không có đồng hồ riêng. */
window.VIDEO_GSAP = (() => {
  const timelines = new Map();
  const capture = location.search.includes('capture');
  gsap.registerPlugin(SplitText, DrawSVGPlugin, MorphSVGPlugin,
    MotionPathPlugin, CustomEase, TextPlugin);
  gsap.ticker.lagSmoothing(0);
  gsap.config({autoSleep: 1});
  // Ticker không tham gia capture, kể cả khi một thao tác GSAP đánh thức nó.
  if (capture) gsap.ticker.sleep();
  return {
    init() {
      for (const S of scenes) {
        const factory = (window.GSAP_SCENES || {})[S.sc.id];
        if (typeof factory !== 'function') continue;
        const at = value => parseT(value, S.sc);
        // Chuẩn hóa NFC giữ dấu tiếng Việt; SplitText dùng grapheme cho chars.
        const split = (target, type = 'words') => {
          const nodes = typeof target === 'string' ? S.el.querySelectorAll(target)
            : target instanceof Element ? [target] : target;
          for (const node of nodes) {
            const walker = document.createTreeWalker(node, NodeFilter.SHOW_TEXT);
            while (walker.nextNode()) walker.currentNode.data = walker.currentNode.data.normalize('NFC');
          }
          return SplitText.create(nodes, {type, autoSplit: false});
        };
        // Tách chữ trước khi tạo timeline; không bật autoSplit theo resize.
        const prepared = typeof factory.prepare === 'function'
          ? factory.prepare(S.el, S.sc, {at, split}) : undefined;
        const tl = gsap.timeline({paused: true, defaults: {ease: 'power3.out'}});
        factory(tl, S.el, S.sc, {at, prepared});
        tl.pause(0, true);
        timelines.set(S.sc.id, tl);
      }
      if (capture) gsap.ticker.sleep();
      return true;
    },
    seek(S, lt) {
      const tl = timelines.get(S.sc.id);
      if (tl) tl.time(Math.max(0, lt), true);
      if (capture) gsap.ticker.sleep();
    }
  };
})();
window.FONTS_READY = window.FONTS_READY.then(() => window.VIDEO_GSAP.init());
