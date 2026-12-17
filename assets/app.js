(() => {
  const sidebar = document.querySelector('#sidebar');
  const menu = document.querySelector('#menu');
  const input = document.querySelector('#search');
  const results = document.querySelector('#search-results');
  const nav = document.querySelector('#nav');
  const base = document.body.dataset.base;
  const pages = JSON.parse(document.querySelector('#search-data').textContent);
  const normalize = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const toggle = open => {
    sidebar.classList.toggle('open', open);
    menu.setAttribute('aria-expanded', String(open));
  };
  menu.addEventListener('click', () => toggle(!sidebar.classList.contains('open')));
  document.addEventListener('keydown', e => {
    if (e.key === '/' && !['INPUT','TEXTAREA'].includes(document.activeElement.tagName)) {
      e.preventDefault(); toggle(true); input.focus();
    }
    if (e.key === 'Escape') { input.value = ''; input.dispatchEvent(new Event('input')); toggle(false); input.blur(); }
  });
  document.querySelector('main').addEventListener('click', () => toggle(false));
  input.addEventListener('input', () => {
    const terms = normalize(input.value.trim()).split(/\s+/).filter(Boolean);
    results.replaceChildren();
    results.hidden = !terms.length;
    nav.hidden = terms.length > 0;
    if (!terms.length) return;
    const matches = pages.map(p => ({p, score: terms.reduce((n,t) => n + (normalize(p.title).includes(t) ? 4 : normalize(p.summary).includes(t) ? 2 : normalize(p.body).includes(t) ? 1 : 0), 0)}))
      .filter(({p}) => terms.every(t => normalize([p.title,p.summary,p.body].join(' ')).includes(t)))
      .sort((a,b) => b.score-a.score);
    if (!matches.length) {
      const empty = document.createElement('p'); empty.className = 'no-results'; empty.textContent = 'No se encontraron artículos.'; results.append(empty);
    }
    for (const {p} of matches) {
      const a = document.createElement('a'); a.href = base+p.path; a.className = 'search-result';
      const strong = document.createElement('strong'); strong.textContent = p.title;
      const small = document.createElement('small'); small.textContent = p.group+' · '+p.summary;
      a.append(strong,small); results.append(a);
    }
  });
})();
