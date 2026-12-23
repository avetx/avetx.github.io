// Keep native disclosures usable when JavaScript is unavailable.
for (const paper of document.querySelectorAll('.paper')) {
  const links = paper.querySelector('.paper-links');
  if (!links) continue;

  const abstract = paper.querySelector('.paper-panel[id$="-abstract"]');
  for (const panel of paper.querySelectorAll('.paper-panel')) {
    const summary = panel.querySelector('summary');
    const toggle = document.createElement('button');
    toggle.type = 'button';
    toggle.textContent = summary.textContent;
    toggle.setAttribute('aria-controls', panel.id);
    toggle.setAttribute('aria-expanded', String(panel.open));
    toggle.addEventListener('click', () => {
      panel.open = !panel.open;
      if (panel.open && panel.id.endsWith('-bibtex') && abstract) {
        abstract.open = false;
      }
    });
    panel.addEventListener('toggle', () => {
      toggle.setAttribute('aria-expanded', String(panel.open));
    });
    links.append(toggle);
    summary.hidden = true;
  }
}

for (const button of document.querySelectorAll('.copy-citation')) {
  const panel = button.closest('details');
  const code = panel.querySelector('code');
  const status = panel.querySelector('.copy-status');
  button.hidden = false;
  panel.addEventListener('toggle', () => { status.textContent = ''; });
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(code.textContent);
      status.textContent = 'Copied';
    } catch {
      const selection = window.getSelection();
      selection.selectAllChildren(code);
      status.textContent = 'Citation selected. Press Ctrl+C or ⌘C to copy.';
    }
  });
}

