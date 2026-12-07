import { mount } from './engine.mjs';
import { validate } from './group_validation.mjs';
import { summarize } from './group_summary.mjs';
mount({key: 'group', fields: ["alias", "meeting", "status", "bags"], validate, summarize, display: row => [row.alias, row.meeting, row.status, row.bags]});
