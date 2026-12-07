export function summarize(rows) {
    const pieces = rows.reduce((sum, row) => sum + row.quantity, 0);
    const packed = rows.filter(row => row.state === 'Packed').reduce((sum, row) => sum + row.quantity, 0);
    const weight = rows.reduce((sum, row) => sum + Math.round(row.weight * 100) * row.quantity, 0) / 100;
    return [`Items packed: ${packed} of ${pieces}`, `Remaining: ${pieces - packed}`, `Total estimated weight: ${weight.toFixed(2)} kg`, 'Check the railway luggage rules separately.'].join('\n');
}
