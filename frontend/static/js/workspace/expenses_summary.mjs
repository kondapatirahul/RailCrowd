export function summarize(rows) {
    const planned = rows.reduce((sum, row) => sum + Math.round(row.planned * 100), 0);
    const actual = rows.reduce((sum, row) => sum + Math.round(row.actual * 100), 0);
    const money = cents => `INR ${(cents / 100).toFixed(2)}`;
    const categories = new Map();
    for (const row of rows) categories.set(row.category, (categories.get(row.category) || 0) + Math.round(row.actual * 100));
    return [`Planned: ${money(planned)}`, `Spent: ${money(actual)}`, `${actual > planned ? 'Over budget' : 'Remaining'}: ${money(Math.abs(planned - actual))}`, ...[...categories].map(([name, total]) => `${name}: ${money(total)}`)].join('\n');
}
