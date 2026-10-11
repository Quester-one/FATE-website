const response = await fetch(new URL('./config.json?v=taskview-4', import.meta.url), { cache: 'no-store' });
if (!response.ok) throw new Error(`配置读取失败（HTTP ${response.status}）`);
export const config = await response.json();
config.domains.sort((left, right) => left.label.localeCompare(right.label, 'en', { sensitivity: 'base' }));
const params = new URLSearchParams(globalThis.location?.search || '');
export const domain = params.has('domain')
  ? config.domains.find(item => item.id === params.get('domain'))
  : config.domains[0];
if (!domain) throw new Error('未找到所选领域');
export const task = params.has('task')
  ? domain.tasks.find(item => item.id === params.get('task'))
  : domain.tasks[0];
if (!task) throw new Error('未找到所选任务');
export const dataURL = path => new URL(path, new URL('../../', import.meta.url)).href;
export const occupations = task.occupations || domain.occupations;
export function logoURL(file) {
  // Some example profiles store just the avatar filename, others include Avatars/.
  // A missing avatar intentionally resolves to a missing resource so the browser
  // renders its native broken-image state instead of substituting another avatar.
  const requested = typeof file === 'string' && file.trim() ? file : 'Avatars/__missing-avatar__.png';
  const asset = /^[^/]+\.(?:png|webp|jpe?g|svg)$/i.test(requested) ? 'Avatars/' + requested : requested;
  return new URL(asset, dataURL(task.logoPath || domain.logoPath)).href;
}
export function viewerURL(domainId, taskId) {
  const url = new URL('./index.html', import.meta.url);
  url.searchParams.set('domain', domainId);
  url.searchParams.set('task', taskId);
  return url.href;
}

export function createAvatar(role) {
  const node = document.createElement('div');
  node.className = 'avatar';
  node.setAttribute('aria-hidden', 'true');
  const profile = occupations.find(item => item.roles.includes(role));
  const isUser = ['我', 'User', 'user'].includes(role);
  node.textContent = isUser ? '我' : role.split(/\s+/).filter(word => !['and', '&'].includes(word)).slice(0, 2).map(word => word[0]).join('').toUpperCase();
  if (profile || isUser) {
    node.style.background = profile?.color || '#e4f0ff';
    node.textContent = '';
    const image = document.createElement('img');
    // Task-level occupation entries often identify only their Profile JSON.
    // Profile and avatar names share a basename across the data directory.
    const inferredAvatar = profile?.file?.replace(/^Profiles\//, '').replace(/\.json$/i, '.png');
    image.src = logoURL(isUser ? 'Avatars/user.png' : (profile?.avatar || inferredAvatar));
    image.alt = '';
    image.addEventListener('load', () => node.classList.add('avatar-loaded'));
    node.append(image);
  }
  return node;
}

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

// Lightweight Python highlighting; tokens preserve the exact source text.
export function tokenize(code, language = 'python') {
  if (!/^(python|py)$/i.test(language)) return [{ text: code, kind: '' }];
  const pattern = /#[^\n]*|(?:[rRuUbBfF]{0,2})(?:"""[\s\S]*?(?:"""|$)|'''[\s\S]*?(?:'''|$)|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')|\b(?:False|None|True|and|as|assert|async|await|break|class|continue|def|del|elif|else|except|finally|for|from|global|if|import|in|is|lambda|nonlocal|not|or|pass|raise|return|try|while|with|yield)\b|\b\d+(?:\.\d+)?(?:[eE][+-]?\d+)?\b|\b[A-Za-z_]\w*(?=\s*\()|[+*/%=<>!&|^-]+/g;
  const tokens = [];
  let position = 0;
  for (const match of code.matchAll(pattern)) {
    if (match.index > position) tokens.push({ text: code.slice(position, match.index), kind: '' });
    const text = match[0];
    const kind = text.startsWith('#') ? 'comment' : /^[rRuUbBfF]*["']/.test(text) ? 'string'
      : /^\d/.test(text) ? 'number' : /^[+*/%=<>!&|^-]+$/.test(text) ? 'operator'
      : /^\s*\(/.test(code.slice(match.index + text.length)) && !/^(if|for|while|return|not|and|or|in|is|with|assert|yield|raise)$/.test(text) ? 'function' : 'keyword';
    tokens.push({ text, kind });
    position = match.index + text.length;
  }
  if (position < code.length) tokens.push({ text: code.slice(position), kind: '' });
  return tokens;
}
