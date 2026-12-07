function text(value, label) {
    const result = String(value ?? '').trim();
    if (!result || result.length > 100) throw new Error(`${label} must contain 1–100 characters.`);
    return result;
}
function choice(value, options) {
    if (!options.includes(value)) throw new Error('Select a valid option.');
    return value;
}
function amount(value, maximum = 1000000) {
    if (value === null || value === undefined || !/^\d+(?:\.\d{1,2})?$/.test(String(value))) throw new Error('Enter a non-negative number with up to two decimal places.');
    const number = Number(value);
    if (!Number.isFinite(number) || number > maximum) throw new Error(`Maximum value is ${maximum}.`);
    return number;
}
export function validate(row) {
    const item = text(row.item, 'Expense');
    const category = choice(row.category, ['Fare','Food','Local transport','Accommodation','Other']);
    return {item, category, planned: amount(row.planned), actual: amount(row.actual)};
}
