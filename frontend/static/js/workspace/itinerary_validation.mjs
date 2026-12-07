function text(value, label) {
    const result = String(value ?? '').trim();
    if (!result || result.length > 100) throw new Error(`${label} must contain 1–100 characters.`);
    return result;
}
function choice(value, options) {
    if (!options.includes(value)) throw new Error('Select a valid option.');
    return value;
}
function dateTime(value) {
    if (typeof value !== 'string' || !/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$/.test(value) || !Number.isFinite(Date.parse(value))) throw new Error('Enter a valid date and time.');
    const d = new Date(value);
    const pad = number => String(number).padStart(2, '0');
    const canonical = `${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())}T${pad(d.getHours())}:${pad(d.getMinutes())}`;
    if (canonical !== value) throw new Error('Enter a valid local date and time.');
    return value;
}
export function validate(row) {
    const segment = text(row.segment, 'Segment');
    const departure = dateTime(row.departure), arrival = dateTime(row.arrival);
    if (arrival <= departure) throw new Error('Arrival must be after departure.');
    return {segment, departure, arrival, mode: choice(row.mode, ['Train','Bus','Taxi','Walk','Other'])};
}
