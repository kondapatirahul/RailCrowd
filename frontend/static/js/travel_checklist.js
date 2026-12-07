(() => {
  const inputs = [...document.querySelectorAll('#travel-checklist input')];
  const key = 'railcrowd-checklist-v1';
  let saved = [];
  try { const value = JSON.parse(localStorage.getItem(key) || '[]'); if (Array.isArray(value)) saved = value; } catch (_) {}
  function update() {
    const checked = inputs.filter(i => i.checked).map(i => i.value);
    document.querySelector('#checklist-progress').textContent = `${checked.length} of ${inputs.length} completed`;
    try { localStorage.setItem(key, JSON.stringify(checked)); } catch (_) {}
  }
  inputs.forEach(i => { i.checked = saved.includes(i.value); i.addEventListener('change', update); });
  document.querySelector('#checklist-reset').addEventListener('click', () => { inputs.forEach(i => i.checked = false); update(); });
  update();
})();
