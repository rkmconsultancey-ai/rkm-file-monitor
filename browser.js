let mode = 'local';

function setMode(m) {
  mode = m;
  document.getElementById('btnLocal').classList.toggle('btn-active', m === 'local');
  document.getElementById('btnGithub').classList.toggle('btn-active', m === 'github');
  search();
}

async function search() {
  const q = document.getElementById('q').value.trim();
  const list = document.getElementById('list');
  list.textContent = 'Searching...';

  const url = mode === 'local'
    ? '/api/search/local?q=' + encodeURIComponent(q)
    : '/api/search/github?q=' + encodeURIComponent(q);

  const res = await fetch(url);
  const data = await res.json();
  list.innerHTML = '';

  if (data.error) {
    list.textContent = 'Error: ' + data.error;
    return;
  }

  if (!data.results || data.results.length === 0) {
    list.textContent = 'No matching projects found.';
    return;
  }

  data.results.forEach(item => {
    const row = document.createElement('div');
    row.className = 'row';

    const info = document.createElement('div');
    const title = document.createElement('strong');
    title.textContent = item.name + ' (' + (mode === 'local' ? item.type : (item.isPrivate ? 'Private' : 'Public')) + ')';
    const sub = document.createElement('div');
    sub.className = 'path';
    sub.textContent = mode === 'local' ? item.path : (item.description || item.url);
    info.append(title, sub);

    const actions = document.createElement('div');
    actions.style.display = 'flex';
    actions.style.gap = '8px';

    if (mode === 'local') {
      const b1 = document.createElement('button');
      b1.className = 'btn';
      b1.textContent = '+ App';
      b1.onclick = () => addLocal(item.path, 'application');

      const b2 = document.createElement('button');
      b2.className = 'btn btn-outline';
      b2.textContent = '+ Ext';
      b2.onclick = () => addLocal(item.path, 'extension');
      actions.append(b1, b2);
    } else {
      const b = document.createElement('button');
      b.className = 'btn btn-green';
      b.textContent = '⬇ Clone & Add';
      b.onclick = () => cloneRepo(item, b);
      actions.append(b);
    }

    row.append(info, actions);
    list.appendChild(row);
  });
}

async function addLocal(path, type) {
  await fetch('/api/add/local', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ path, type })
  });
  document.getElementById('status').textContent = '✓ Added ' + path.split('/').pop() + ' as ' + type;
}

async function cloneRepo(repo, btn) {
  btn.disabled = true;
  btn.textContent = 'Cloning...';
  const res = await fetch('/api/add/github', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(repo)
  });
  const data = await res.json();
  btn.textContent = '✓ Done';
  document.getElementById('status').textContent = data.message || ('✓ Cloned ' + repo.name);
}

window.addEventListener('DOMContentLoaded', search);
