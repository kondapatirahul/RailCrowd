export function summarize(rows) {
    const ordered = [...rows].sort((a,b) => a.departure.localeCompare(b.departure));
    let conflicts = 0, short = 0, latest = '';
    for (const row of ordered) {
        if (latest && row.departure < latest) conflicts++;
        else if (latest && (Date.parse(row.departure) - Date.parse(latest)) / 60000 < 30) short++;
        if (row.arrival > latest) latest = row.arrival;
    }
    return [`Segments: ${rows.length}`, `Overlapping segments: ${conflicts}`, `Gaps under 30 minutes: ${short}`, ordered.length ? `First departure: ${ordered[0].departure.replace('T',' ')}\nLast arrival: ${latest.replace('T',' ')}` : 'Add a segment to begin.'].join('\n');
}
