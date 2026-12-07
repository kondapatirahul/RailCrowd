function text(value, label) {
    const result = String(value ?? '').trim();
    if (!result || result.length > 100) throw new Error(`${label} must contain 1–100 characters.`);
    return result;
}
function choice(value, options) {
    if (!options.includes(value)) throw new Error('Select a valid option.');
    return value;
}
function integer(value, minimum, maximum) {
    if (!/^\d+$/.test(String(value))) throw new Error('Enter a whole number.');
    const number = Number(value);
    if (!Number.isSafeInteger(number) || number < minimum || number > maximum) throw new Error(`Enter a value from ${minimum} to ${maximum}.`);
    return number;
}
export function validate(row) {
    return {alias: text(row.alias, 'Alias'), meeting: text(row.meeting, 'Meeting point'), status: choice(row.status, ['Not confirmed','Confirmed','At meeting point']), bags: integer(row.bags, 0, 20)};
}
