const filters = document.querySelector('.filters');

if (filters) {
  const buttons = [...filters.querySelectorAll('button')];
  const stories = [...document.querySelectorAll('#archivo .story')];
  const status = document.querySelector('#resultados');

  for (const button of buttons) {
    button.addEventListener('click', () => {
      const category = button.dataset.filter;
      for (const item of buttons) {
        item.setAttribute('aria-pressed', String(item === button));
      }
      for (const story of stories) {
        story.hidden = category !== 'Todas' && story.dataset.category !== category;
      }
      const count = stories.filter(story => !story.hidden).length;
      status.textContent = count === 1 ? '1 nota visible' : count + ' notas visibles';
    });
  }
  filters.hidden = false;
}

if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.replace('reveal-ready', 'reveal-in');
      observer.unobserve(entry.target);
    }
  }, { threshold: 0.12 });

  for (const element of document.querySelectorAll('[data-reveal]')) {
    if (element.getBoundingClientRect().top < window.innerHeight) continue;
    element.classList.add('reveal-ready');
    observer.observe(element);
  }
}
