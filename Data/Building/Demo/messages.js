import { parseTimeline, filterEvents } from './message-parser.mjs?v=attachments-6';
import { tokenize } from './code-tokens.mjs';

const $ = id => document.getElementById(id);
const labels = { sent: '发送消息', received: '接收检查', code: '代码工作', ready: '完成状态', other: '其他' };
let events = [];
let version = 0;
let tasks = [];

async function loadPublishedTask(taskPath, request) {
  const container = $('published-task');
  container.replaceChildren();
  container.hidden = !taskPath;
  if (!taskPath) return;
  container.append(el('p', '正在读取任务描述……', 'task-status'));
  try {
    const response = await fetch(new URL(taskPath, document.baseURI), { cache: 'no-store' });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const task = await response.json();
    if (request !== version) return;
    if (typeof task.question !== 'string' || !task.question.trim()) throw new Error('缺少 question 任务描述');
    const article = el('article', undefined, 'event published-task');
    const row = el('div', undefined, 'chat-row');
    const avatar = el('div', '我', 'avatar');
    avatar.setAttribute('aria-hidden', 'true');
    const body = el('div', undefined, 'body');
    const head = el('div', undefined, 'event-head');
    head.append(el('h2', '我'), el('span', '任务发布者', 'badge'));
    const bubble = el('div', undefined, 'bubble');
    bubble.append(el('h3', '任务描述', 'task-heading'));
    if (typeof task.id === 'string') bubble.append(el('p', task.id, 'task-id'));
    bubble.append(el('p', task.question, 'text task-description'));
    body.append(head, bubble);
    row.append(avatar, body);
    article.append(row);
    container.replaceChildren(article);
  } catch (error) {
    if (request === version) container.replaceChildren(el('p', `任务描述加载失败：${error.message}`, 'task-status'));
  }
}
function el(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}

// 日志一律作为文本呈现，不执行其中的 HTML、脚本或代码。
function renderBody(body, container) {
  const lines = body.split('\n');
  let i = 0;
  while (i < lines.length) {
    const fence = lines[i].match(/^\s*(`{3,}|~{3,})(.*)$/);
    if (fence) {
      const code = [];
      i++;
      while (i < lines.length) {
        const end = lines[i].match(/^\s*(`{3,}|~{3,})\s*$/);
        if (end && end[1][0] === fence[1][0] && end[1].length >= fence[1].length) { i++; break; }
        code.push(lines[i++]);
      }
      const terminal = el('div', undefined, 'terminal');
      const bar = el('div', undefined, 'terminal-bar');
      const dots = el('span', '● ● ●', 'terminal-dots');
      dots.setAttribute('aria-hidden', 'true');
      const language = fence[2].trim() || 'code';
      bar.append(dots, el('span', `${language} · 工作记录`));
      terminal.append(bar);
      const pre = el('pre');
      const source = el('code');
      for (const token of tokenize(code.join('\n'), language)) {
        source.append(el('span', token.text, token.kind ? `syntax-${token.kind}` : undefined));
      }
      pre.append(source);
      terminal.append(pre);
      container.append(terminal);
    } else if (lines[i].startsWith('>')) {
      const quote = [];
      while (i < lines.length && lines[i].startsWith('>')) quote.push(lines[i++].replace(/^> ?/, ''));
      container.append(el('blockquote', quote.join('\n'), 'text'));
    } else {
      const text = [];
      while (i < lines.length && !/^\s*(`{3,}|~{3,})/.test(lines[i]) && !lines[i].startsWith('>')) text.push(lines[i++]);
      if (text.join('\n').trim()) container.append(el('p', text.join('\n').trim(), 'text'));
    }
  }
}

function renderAttachments(event, container) {
  if (!event.attachments.length) return;
  const section = el('section', undefined, 'attachment-transfer');
  section.dataset.direction = event.kind;
  const action = event.kind === 'sent' ? '发送附件' : '接收附件';
  section.setAttribute('aria-label', action);
  section.append(el('h3', `📎 ${action} · ${event.attachments.length} 个文件`, 'attachment-heading'));
  const list = el('ul', undefined, 'attachment-list');
  for (const attachment of event.attachments) {
    const card = el('li', undefined, 'attachment-card');
    const extension = attachment.name.match(/\.([a-z0-9]+)$/i)?.[1].toUpperCase() || 'FILE';
    const icon = el('span', extension, 'attachment-icon');
    icon.setAttribute('aria-hidden', 'true');
    const info = el('div', undefined, 'attachment-info');
    info.append(el('p', attachment.name, 'attachment-name'));
    const sender = event.kind === 'sent' ? event.role : attachment.sender;
    const receiver = event.kind === 'sent' ? event.recipients.join('、') : event.role;
    info.append(el('p', sender ? `${sender} → ${receiver}` : `接收者：${receiver}`, 'attachment-route'));
    card.append(icon, info, el('span', event.kind === 'sent' ? '已发送' : '已接收', 'attachment-state'));
    list.append(card);
  }
  section.append(list);
  container.append(section);
}

function render() {
  const filtered = filterEvents(events, { role: $('role').value, kind: $('kind').value, query: $('search').value });
  $('count').textContent = `显示 ${filtered.length} / ${events.length} 条事件`;
  const fragment = document.createDocumentFragment();
  for (const event of filtered) {
    const article = el('article', undefined, 'event');
    article.dataset.kind = event.kind;
    const time = el('time', event.time);
    time.dateTime = event.time;
    if (event.kind === 'ready') {
      article.classList.add('system-event');
      const pill = el('div', `✓ ${event.role} · 工作完成`, 'system-pill');
      article.append(time, pill);
      fragment.append(article);
      continue;
    }
    const row = el('div', undefined, 'chat-row');
    const avatar = el('div', event.role.split(/\s+/).filter(word => !['and', '&'].includes(word)).slice(0, 2).map(word => word[0]).join('').toUpperCase(), 'avatar');
    avatar.setAttribute('aria-hidden', 'true');
    let hash = 0;
    for (const char of event.role) hash = (hash * 31 + char.charCodeAt(0)) >>> 0;
    avatar.style.setProperty('--avatar-hue', String(hash % 360));
    const body = el('div', undefined, 'body');
    const head = el('div', undefined, 'event-head');
    head.append(el('h2', event.role), el('span', labels[event.kind], 'badge'));
    body.append(head);
    const bubble = el('div', undefined, 'bubble');
    if (event.kind === 'sent') {
      bubble.append(el('p', `发送给：${event.recipients.join('、')}`, 'message-route'));
    } else if (event.kind === 'received') {
      bubble.append(el('p', `本次接收 ${event.receivedCount} 条 TeamHub 消息`, 'message-route'));
    }
    if (event.attachments.length && event.messageBody) bubble.append(el('h3', '文本消息', 'message-heading'));
    renderBody(event.messageBody, bubble);
    renderAttachments(event, bubble);
    body.append(bubble);
    row.append(avatar, body);
    article.append(time, row);
    fragment.append(article);
  }
  if (!filtered.length) fragment.append(el('p', '没有匹配的记录。', 'empty'));
  $('timeline').replaceChildren(fragment);
}

async function loadTask() {
  const request = ++version;
  const selectedTask = tasks.find(task => task.path === $('task').value);
  void loadPublishedTask(selectedTask?.taskPath, request);
  events = [];
  $('timeline').replaceChildren();
  $('stats').replaceChildren();
  $('count').textContent = '';
  $('source').hidden = true;
  $('role').replaceChildren(new Option('全部角色', ''));
  $('kind').value = '';
  $('search').value = '';
  $('notice').textContent = '正在读取日志……';
  try {
    const url = new URL($('task').value, document.baseURI);
    const response = await fetch(url, { cache: 'no-store' });
    if (!response.ok) throw new Error(`日志读取失败（HTTP ${response.status}）`);
    const markdown = await response.text();
    if (request !== version) return;
    events = parseTimeline(markdown);
    if (!events.length) throw new Error('未找到“## 时间 · 角色”格式的事件记录。');
    const roles = [...new Set(events.map(event => event.role))];
    roles.forEach(role => $('role').append(new Option(role, role)));
    for (const [kind, label] of [['all', '全部事件'], ['sent', '发送消息'], ['attachment-sent', '附件发送'], ['received', '接收检查'], ['code', '代码工作'], ['ready', '完成状态']]) {
      const card = el('div', undefined, 'stat');
      card.append(el('strong', String(kind === 'all' ? events.length : filterEvents(events, { kind }).length)), el('span', label));
      $('stats').append(card);
    }
    $('notice').textContent = `${roles.length} 个角色 · ${events[0].time} — ${events.at(-1).time} · 时间与内容按原始日志呈现；省略或缺失的内容不作补全。`;
    $('source').href = url.href;
    $('source').hidden = false;
    render();
  } catch (error) {
    if (request === version) $('notice').textContent = error.message;
  }
}

for (const id of ['role', 'kind', 'search']) $(id).addEventListener('input', render);
$('reset').addEventListener('click', () => { $('role').value = ''; $('kind').value = ''; $('search').value = ''; render(); });
$('task').addEventListener('change', loadTask);
async function start() {
  try {
    const response = await fetch('./messages.json', { cache: 'no-store' });
    if (!response.ok) throw new Error(`任务列表读取失败（HTTP ${response.status}）`);
    tasks = await response.json();
    if (!Array.isArray(tasks) || !tasks.length) throw new Error('暂无消息记录。');
    $('task').replaceChildren(...tasks.map(task => new Option(task.title, task.path)));
    $('task').disabled = false;
    await loadTask();
  } catch (error) { $('notice').textContent = error.message; }
}
start();
