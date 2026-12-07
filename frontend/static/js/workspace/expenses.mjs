import { mount } from './engine.mjs';
import { validate } from './expenses_validation.mjs';
import { summarize } from './expenses_summary.mjs';
mount({key: 'expenses', fields: ["item", "category", "planned", "actual"], validate, summarize, display: row => [row.item, row.category, row.planned.toFixed(2), row.actual.toFixed(2)]});
