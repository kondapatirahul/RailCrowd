import { mount } from './engine.mjs';
import { validate } from './packing_validation.mjs';
import { summarize } from './packing_summary.mjs';
mount({key: 'packing', fields: ["item", "quantity", "weight", "state"], validate, summarize, display: row => [row.item, row.quantity, row.weight.toFixed(2), row.state]});
