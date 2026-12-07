// A bounded, browser-local list editor. No passenger data is sent to the server.
export function mount({key, fields, validate, summarize, display = row => fields.map(field => row[field])}) {
    const root = document.querySelector('[data-workspace]');
    if (!root) return;
    const find = selector => root.querySelector(selector);
    const form = find('[data-entry-form]');
    const status = find('[data-status]');
    const storageKey = `railcrowd.workspace.v1.${key}`;
    let rows = [];
    let editing = null;
    let storageAvailable = true;
    let loadFailed = false;
    try {
        const raw = localStorage.getItem(storageKey);
        if (raw) {
            const parsed = JSON.parse(raw);
            if (!Array.isArray(parsed) || parsed.length > 250) throw new Error('Invalid saved list');
            rows = parsed.map(item => ({...validate(item), id: String(item.id)}));
            if (new Set(rows.map(row => row.id)).size !== rows.length) throw new Error('Duplicate identifiers');
        }
    } catch {
        rows = [];
        storageAvailable = false;
        loadFailed = true;
        status.textContent = 'Saved data could not be loaded. Changes will remain in memory; existing storage is not overwritten.';
    }
    function persist(message) {
        if (storageAvailable) {
            try { localStorage.setItem(storageKey, JSON.stringify(rows)); }
            catch { storageAvailable = false; }
        }
        status.textContent = storageAvailable ? message : `${message} Browser storage unavailable; export before leaving.`;
        render();
    }
    function reset() {
        editing = null;
        form.reset();
        find('[data-form-title]').textContent = 'Add entry';
        find('[data-cancel]').hidden = true;
    }
    function action(label, callback, style) {
        const button = document.createElement('button');
        button.type = 'button';
        button.className = `btn btn-sm ${style} me-1`;
        button.textContent = label;
        button.addEventListener('click', callback);
        return button;
    }
    function render() {
        const query = find('[data-filter]').value.trim().toLowerCase();
        const body = find('[data-rows]');
        body.replaceChildren();
        const visible = rows.filter(row => display(row).some(value => String(value).toLowerCase().includes(query)));
        for (const row of visible) {
            const tr = document.createElement('tr');
            for (const value of display(row)) {
                const cell = document.createElement('td');
                cell.textContent = String(value);
                tr.append(cell);
            }
            const actions = document.createElement('td');
            actions.append(action('Edit', () => {
                editing = row.id;
                for (const field of fields) form.elements.namedItem(field).value = row[field];
                find('[data-form-title]').textContent = 'Edit entry';
                find('[data-cancel]').hidden = false;
                form.elements.namedItem(fields[0]).focus();
            }, 'btn-outline-primary'), action('Delete', () => {
                if (!window.confirm('Delete this entry?')) return;
                rows = rows.filter(item => item.id !== row.id);
                if (editing === row.id) reset();
                persist('Entry deleted.');
            }, 'btn-outline-danger'));
            tr.append(actions);
            body.append(tr);
        }
        find('[data-empty]').hidden = visible.length > 0;
        find('[data-summary]').textContent = summarize(rows);
    }
    form.addEventListener('submit', event => {
        event.preventDefault();
        try {
            const values = Object.fromEntries(new FormData(form));
            const entry = validate(values);
            if (!editing && rows.length >= 250) throw new Error('Limit of 250 entries reached.');
            const id = editing || (globalThis.crypto?.randomUUID?.() ?? `${Date.now()}-${Math.random()}`);
            if (editing) rows = rows.map(row => row.id === editing ? {...entry, id} : row);
            else rows.push({...entry, id});
            reset();
            persist('Entry saved.');
        } catch (error) { status.textContent = error.message; }
    });
    find('[data-cancel]').addEventListener('click', reset);
    find('[data-filter]').addEventListener('input', render);
    find('[data-clear]').addEventListener('click', () => {
        if (!rows.length || !window.confirm('Delete all entries in this workspace?')) return;
        rows = []; reset(); persist('Workspace cleared.');
    });
    find('[data-export]').addEventListener('click', () => {
        const blob = new Blob([JSON.stringify({workspace: key, entries: rows}, null, 2)], {type:'application/json'});
        const url = URL.createObjectURL(blob);
        const link = document.createElement('a');
        link.href = url; link.download = `railcrowd-${key}.json`;
        document.body.append(link); link.click(); link.remove();
        setTimeout(() => URL.revokeObjectURL(url), 1000);
    });
    render();
}
