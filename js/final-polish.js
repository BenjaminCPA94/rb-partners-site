(() => {
  const getLang = () => window.rbI18n?.getLang?.() || document.documentElement.lang || 'fr';
  const isHome = !!document.querySelector('.hero');

  function polishVisibleCopy() {
    const l = getLang();
    const missionLead = document.querySelector('#expertises .section__lead');
    if (missionLead) {
      missionLead.textContent = l === 'en'
        ? 'Compliance, management, people, legal, owner-manager advice and e-invoicing, brought together in one firm.'
        : 'Conformité, pilotage, social, juridique, conseil au dirigeant et facturation électronique, réunis au sein d’un même cabinet.';
    }

    const cards = [...document.querySelectorAll('.v5-modern-card')];
    const french = [
      'Comptabilité, fiscalité, paie et juridique courant, organisés autour de vos obligations françaises.',
      'Reporting FR / EN, coordination avec le siège et lecture claire des sujets français.',
      'Pennylane, Silae et des échanges digitalisés pour simplifier la collecte et le suivi.',
      'Deux associés identifiés, au plus près du dossier et des décisions.'
    ];
    const english = [
      'Accounting, tax, payroll and recurring legal work organised around French requirements.',
      'FR / EN reporting, head-office coordination and clear explanations of French matters.',
      'Pennylane, Silae and digital workflows that simplify collection and follow-up.',
      'Two identified partners who stay close to the file and key decisions.'
    ];
    cards.forEach((card, i) => {
      const p = card.querySelector('p');
      if (p && (l === 'en' ? english[i] : french[i])) p.textContent = l === 'en' ? english[i] : french[i];
    });

    /* Remove the spaced long-dash punctuation pattern that can feel overly generated. */
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    const nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(node => {
      const parent = node.parentElement;
      if (!parent || /^(SCRIPT|STYLE|TEXTAREA|INPUT|OPTION)$/.test(parent.tagName)) return;
      if (node.nodeValue && /\s[—–]\s/.test(node.nodeValue)) {
        node.nodeValue = node.nodeValue.replace(/\s+[—–]\s+/g, ', ');
      }
    });
  }

  function buildTrustBand() {
    if (!isHome) return;
    const strip = document.querySelector('.trust-strip');
    const grid = document.getElementById('v2-trust');
    if (!strip || !grid) return;
    const l = getLang();

    strip.className = 'rb-trust-band';
    grid.className = 'container rb-trust-band__inner';
    grid.innerHTML = l === 'en' ? `
      <div class="rb-trust-stat">
        <div class="rb-trust-stat__value"><span data-count="5" data-decimals="1">0.0</span><small>/5</small><span class="rb-trust-stat__stars">★★★★★</span></div>
        <div class="rb-trust-stat__label">Client rating</div>
      </div>
      <div class="rb-trust-stat">
        <div class="rb-trust-stat__value"><span data-count="50">0</span><small>+</small></div>
        <div class="rb-trust-stat__label">Clients supported</div>
      </div>
      <div class="rb-trust-stat">
        <div class="rb-trust-stat__value"><span data-count="48">0</span><small>h</small></div>
        <div class="rb-trust-stat__label">Average response time</div>
      </div>` : `
      <div class="rb-trust-stat">
        <div class="rb-trust-stat__value"><span data-count="5" data-decimals="1">0,0</span><small>/5</small><span class="rb-trust-stat__stars">★★★★★</span></div>
        <div class="rb-trust-stat__label">Note clients</div>
      </div>
      <div class="rb-trust-stat">
        <div class="rb-trust-stat__value"><span data-count="50">0</span><small>+</small></div>
        <div class="rb-trust-stat__label">Clients accompagnés</div>
      </div>
      <div class="rb-trust-stat">
        <div class="rb-trust-stat__value"><span data-count="48">0</span><small>h</small></div>
        <div class="rb-trust-stat__label">Délai de réponse moyen</div>
      </div>`;

    const counters = [...grid.querySelectorAll('[data-count]')];
    const animate = () => counters.forEach(el => {
      const target = Number(el.dataset.count || 0);
      const decimals = Number(el.dataset.decimals || 0);
      const start = performance.now();
      const duration = 900;
      const step = now => {
        const k = Math.min((now - start) / duration, 1);
        const eased = 1 - Math.pow(1 - k, 3);
        const value = target * eased;
        el.textContent = decimals ? value.toFixed(decimals).replace('.', l === 'fr' ? ',' : '.') : String(Math.round(value));
        if (k < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    });

    if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver(entries => {
        if (entries.some(e => e.isIntersecting)) { animate(); io.disconnect(); }
      }, { threshold: .45 });
      io.observe(strip);
    } else animate();
  }

  function removeReviewPlaceholder() {
    document.getElementById('v4-reviews')?.remove();
  }

  // Booking: every booking button goes to the booking page (rendez-vous.html / book-a-meeting.html), which asks the topic
  // and opens the right partner's own calendar (links are set in that page). Buttons tied to a partner, or placed on a page
  // whose topic is obvious, skip the question with ?with=rachel / ?with=benjamin.
  function contextPartner() {
    const path = location.pathname;
    if (/(pole-franco-americain|us-france-desk|itin-|expert-comptable-international|international-accountant-france|implantation-france|french-accountant-france|immatriculation-tva|vat-registration)/.test(path)) return 'rachel';
    if (getLang() === 'fr' && /(creation-entreprise|expert-comptable-startup|expert-comptable-pme|expert-comptable-paris|expert-comptable-pennylane|expert-comptable-en-ligne|daf-externalise|conseil-dirigeant|impot-sur-le-revenu|facturation-electronique|changer-expert|tarif-expert|expertises\/(comptabilite|conseil-gestion|creation-juridique|fiscalite|social-paie))/.test(path)) return 'benjamin';
    return '';
  }

  function bindBooking() {
    const nested = /\/(expertises|simulateurs|blog)\//.test(location.pathname);
    const page = (nested ? '../' : '') + (getLang() === 'en' ? 'book-a-meeting.html' : 'rendez-vous.html');
    document.querySelectorAll('[data-booking]').forEach(link => {
      const own = link.dataset.booking === 'rachel' || link.dataset.booking === 'benjamin' ? link.dataset.booking : contextPartner();
      link.setAttribute('href', page + (own ? '?with=' + own : ''));
      link.removeAttribute('target');
      link.removeAttribute('rel');
    });
  }

  function init() {
    polishVisibleCopy();
    buildTrustBand();
    removeReviewPlaceholder();
    bindBooking();
    document.documentElement.dataset.finalPolish = 'ready';
  }

  init();
  document.addEventListener('rb:langchange', () => setTimeout(() => {
    document.getElementById('rb-booking-backdrop')?.remove();
    init();
  }, 0));
})();
