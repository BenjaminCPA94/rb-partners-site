// Typographie : une partie du texte est insérée par script (menus, FAQ, listes, blog).
// Ce petit module applique à ce texte la règle de la langue affichée.
//   français : espace insécable avant « : ; ? ! » et « % », après « « », avant « » ».
//   anglais  : pas d'espace avant « : ; ? ! ».
// Il ne touche qu'aux nœuds de texte, jamais aux attributs ni aux scripts. Idempotent.
(() => {
  const NB = ' ';
  const SKIP = /^(SCRIPT|STYLE|CODE|PRE|TEXTAREA|NOSCRIPT|SVG)$/i;
  const fr = (t) => t
    .replace(/([^\s>]) +([:;?!»])(?=[\s.,)\]…]|$)/g, '$1' + NB + '$2')
    .replace(/(«) +/g, '$1' + NB)
    .replace(/(\d) +(%|€)/g, '$1' + NB + '$2');
  const en = (t) => t.replace(/([\p{L}\d)\]%])[  ]+([:;?!])(?=[\s.,)\]…]|$)/gu, '$1$2');

  const fix = (node) => {
    const p = node.parentElement;
    if (!p || SKIP.test(p.tagName) || p.closest('svg')) return;
    const lang = (document.documentElement.lang || 'fr').slice(0, 2);
    const v = node.nodeValue;
    const out = lang === 'en' ? en(v) : lang === 'fr' ? fr(v) : v;
    if (out !== v) node.nodeValue = out;
  };

  const walk = (root) => {
    if (root.nodeType === 3) return fix(root);
    if (root.nodeType !== 1 || SKIP.test(root.tagName)) return;
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = w.nextNode())) fix(n);
  };

  let queue = new Set();
  let scheduled = false;
  const flush = () => {
    scheduled = false;
    const todo = queue;
    queue = new Set();
    todo.forEach((n) => { if (n.isConnected) walk(n); });
  };
  const start = () => {
    walk(document.body);
    new MutationObserver((list) => {
      list.forEach((m) => {
        if (m.type === 'characterData') queue.add(m.target);
        else m.addedNodes.forEach((n) => queue.add(n));
      });
      if (!scheduled && queue.size) { scheduled = true; requestAnimationFrame(flush); }
    }).observe(document.body, { childList: true, subtree: true, characterData: true });
  };
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
})();
