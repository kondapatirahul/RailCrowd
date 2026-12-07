"""Discover and expose local browser-based passenger workspaces."""
from importlib import import_module
from pathlib import Path
from pkgutil import iter_modules
from flask import abort, render_template

WORKSPACES = {}
for module in sorted(iter_modules([str(Path(__file__).parent)]), key=lambda item: item.name):
    if module.name.startswith('workspace_'):
        definition = import_module(f'{__package__}.{module.name}').WORKSPACE
        key = definition['key']
        if key in WORKSPACES:
            raise RuntimeError(f'Duplicate workspace: {key}')
        WORKSPACES[key] = definition


def register_workspaces(bp):
    @bp.get('/workspace')
    def workspace_index():
        return render_template('travel_tools/workspace_index.html', workspaces=WORKSPACES.values())

    @bp.get('/workspace/<key>')
    def workspace_page(key):
        if key not in WORKSPACES:
            abort(404)
        return render_template(f'travel_tools/workspace_{key}.html', workspace=WORKSPACES[key])
