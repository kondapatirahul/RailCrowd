import { mount } from './engine.mjs';
import { validate } from './itinerary_validation.mjs';
import { summarize } from './itinerary_summary.mjs';
mount({key: 'itinerary', fields: ["segment", "departure", "arrival", "mode"], validate, summarize, display: row => [row.segment, row.departure.replace("T", " "), row.arrival.replace("T", " "), row.mode]});
