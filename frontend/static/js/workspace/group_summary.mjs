export function summarize(rows) {
    const ready = rows.filter(row => row.status === 'At meeting point').length;
    const confirmed = rows.filter(row => row.status === 'Confirmed').length;
    const bags = rows.reduce((sum, row) => sum + row.bags, 0);
    return [`Passengers: ${rows.length}`, `At meeting point: ${ready}`, `Confirmed, not arrived: ${confirmed}`, `Not confirmed: ${rows.length - ready - confirmed}`, `Total bags: ${bags}`].join('\n');
}
