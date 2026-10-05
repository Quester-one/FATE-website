function extractAttachments(body, kind) {
  const attachments = [];
  const text = [];
  let fence = null;
  for (const line of body.split('\n')) {
    const marker = line.match(/^\s*(`{3,}|~{3,})(.*)$/);
    const header = !fence && line.match(/^📎\s*Files (sent|received):\s*(.+)$/);
    if (header && header[1] === kind) {
      for (const entry of header[2].split(/,\s*/)) {
        const sender = kind === 'received' && entry.match(/^([^:]+):\s*(.+)$/);
        const name = (sender ? sender[2] : entry).trim();
        if (name) attachments.push({ name, sender: sender ? sender[1].trim() : null, direction: kind });
      }
    } else text.push(line);
    if (marker) {
      if (!fence) fence = marker[1];
      else if (marker[1][0] === fence[0] && marker[1].length >= fence.length && !marker[2].trim()) fence = null;
    }
  }
  return { attachments, messageBody: text.join('\n').trim() };
}

export function parseTimeline(markdown) {
  const events = [];
  let event = null;
  let fence = null;
  for (const line of markdown.replace(/^\uFEFF/, '').replace(/\r\n?/g, '\n').split('\n')) {
    const marker = line.match(/^\s*(`{3,}|~{3,})/);
    const heading = !fence && line.match(/^##\s+(\d{2}:\d{2}:\d{2})\s*·\s*(.+)$/);
    if (heading) {
      event = { time: heading[1], role: heading[2].trim(), lines: [] };
      events.push(event);
    } else if (event) {
      event.lines.push(line);
    }
    if (marker) {
      if (!fence) fence = marker[1];
      else if (marker[1][0] === fence[0] && marker[1].length >= fence.length && /^\s*(`{3,}|~{3,})\s*$/.test(line)) fence = null;
    }
  }
  return events.map((event, index) => {
    const body = event.lines.join('\n').trim();
    const first = body.split('\n')[0] || '';
    const sent = first.match(/^(?:✉\uFE0F?\s*)?Message sent to\s+(.+)$/);
    const received = first.match(/^(?:📥\s*)?Received\s+(\d+)\s+TeamHub\s+message(?:\(s\)|s)?\s*$/);
    const kind = sent ? 'sent'
      : received ? 'received'
      : /entered ready state/.test(first) ? 'ready'
      : /^(`{3,}|~{3,})/.test(first) ? 'code' : 'other';
    const recipients = sent ? sent[1].split(/,\s*/).map(role => role.replace(/^@/, '').trim()).filter(Boolean) : [];
    const receivedCount = received ? Number(received[1]) : null;
    // Keep the original body for searching; only remove a recognized transport header for display.
    const { attachments, messageBody } = extractAttachments(sent || received ? body.slice(first.length).trim() : body, kind);
    return { id: index, time: event.time, role: event.role, body, kind, recipients, receivedCount, messageBody, attachments };
  });
}

export function filterEvents(events, { role = '', kind = '', query = '' }) {
  query = query.trim().toLowerCase();
  return events.filter(event => (!role || event.role === role) && (!kind || event.kind === kind
    || (kind === 'attachment-sent' && event.kind === 'sent' && event.attachments?.length)
    || (kind === 'attachment-received' && event.kind === 'received' && event.attachments?.length))
    && (!query || `${event.role}\n${event.body}\n${event.time}`.toLowerCase().includes(query)));
}
