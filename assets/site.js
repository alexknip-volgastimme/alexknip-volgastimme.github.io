const list = document.querySelector('#module-list');
if (list) {
  fetch('assets/catalog.json').then(response => {
    if (!response.ok) throw new Error('Catalog unavailable');
    return response.json();
  }).then(data => {
    const filters = document.querySelector('#filters');
    const controls = document.createElement('div');
    controls.className = 'catalog-pages';
    controls.setAttribute('aria-label', 'Catalog pages');
    list.after(controls);
    const categories = ['All', ...new Set(data.modules.map(module => module.category))];
    const descriptions = {
      'PITSCHMASCHINE': 'Pitch shifting and 16-step sequencing',
      'GLITSCHMASCHINE': 'Stereo glitch, freeze and stutter',
      'NEBELMASCHINE': 'Granular processing with freeze',
      'SCHWARZLOCH': 'Modulated stereo reverb',
      'STIMMASCHINE': 'External-input formant modulation',
      'KENTAUR': 'Circuit-modelled overdrive with parallel blend',
      'RITMIK AMP': 'Four algorithmic amp channels',
      'CAB IR': 'Impulse-response cabinet convolution',
      'CAB OPEN': 'Algorithmic speaker models',
      'NAM': 'Experimental capture playback'
    };
    let active = 'All';
    let page = 0;
    const pageSize = 12;
    function render() {
      filters.replaceChildren();
      for (const category of categories) {
        const button = document.createElement('button');
        button.type = 'button';
        button.textContent = category;
        button.setAttribute('aria-pressed', String(category === active));
        button.onclick = () => { active = category; page = 0; render(); };
        filters.append(button);
      }
      const matching = data.modules.filter(module => active === 'All' || module.category === active);
      const pages = Math.ceil(matching.length / pageSize);
      list.replaceChildren();
      for (const module of matching.slice(page * pageSize, (page + 1) * pageSize)) {
        const link = document.createElement('a');
        link.className = 'module';
        link.href = 'https://alexknip-volgastimme.github.io/compute-blackbox/editor.html#library';
        link.setAttribute('aria-label', `${module.name}, ${module.category}, open LLFX library`);
        const label = document.createElement('div');
        const name = document.createElement('strong');
        name.textContent = module.name;
        label.append(name);
        if (descriptions[module.name]) {
          const detail = document.createElement('small');
          detail.textContent = descriptions[module.name];
          label.append(detail);
        }
        const category = document.createElement('span'); category.textContent = module.category;
        const origin = document.createElement('span'); origin.textContent = module.origin || '—';
        const arrow = document.createElement('span'); arrow.className = 'module-arrow'; arrow.textContent = '↗';
        link.append(label, category, origin, arrow);
        list.append(link);
      }
      controls.replaceChildren();
      const previous = document.createElement('button');
      previous.type = 'button'; previous.textContent = 'Previous'; previous.disabled = page === 0;
      previous.onclick = () => { page--; render(); list.scrollIntoView({block:'start'}); };
      const status = document.createElement('span');
      status.setAttribute('aria-live', 'polite');
      status.textContent = `${page + 1} / ${pages} · ${matching.length} modules`;
      const next = document.createElement('button');
      next.type = 'button'; next.textContent = 'Next'; next.disabled = page >= pages - 1;
      next.onclick = () => { page++; render(); list.scrollIntoView({block:'start'}); };
      controls.append(previous, status, next);
    }
    render();
  }).catch(() => { list.textContent = 'The catalog could not be loaded. Visit the COMPUTE library using the link above.'; });
}
