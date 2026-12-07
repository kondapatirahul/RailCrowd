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
function integer(value, minimum, maximum) {
    if (!/^\d+$/.test(String(value))) throw new Error('Enter a whole number.');
    const number = Number(value);
    if (!Number.isSafeInteger(number) || number < minimum || number > maximum) throw new Error(`Enter a value from ${minimum} to ${maximum}.`);
    return number;
}
export function validate(row) {
    return {item: text(row.item, 'Item'), quantity: integer(row.quantity, 1, 100), weight: amount(row.weight, 50), state: choice(row.state, ['To pack','Packed'])};
}
