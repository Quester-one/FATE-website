import { occupations, logoURL } from './role-profiles.mjs?v=1';
const $ = id => document.getElementById(id);
const fields = { role: '角色名称', display_name: '中文名称', onet_code: 'O*NET 编码', onet_title: '官方职业名称', summary: '职业概述', tasks: '主要任务', work_activities: '工作活动', knowledge: '知识领域', avatar: '角色头像', source: '信息来源' };
let cards = [];
let current = 0;
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
function el(tag, text, className) { const node = document.createElement(tag); if (text !== undefined) node.textContent = text; if (className) node.className = className; return node; }
function renderCard(profile, item, index) {
  const card = el('article', undefined, 'career-card');
  card.setAttribute('aria-label', `${index + 1}. ${profile.display_name}`);
  card.style.setProperty('--role-color', item.color);
  const portrait = el('div', undefined, 'portrait');
  const image = el('img'); image.src = logoURL(profile.avatar); image.alt = profile.display_name; image.draggable = false;
  portrait.append(image);
  const content = el('div', undefined, 'career-content');
  content.append(el('h3', profile.display_name), el('p', profile.role, 'role-name'), el('p', profile.summary, 'summary'));
  const details = el('details'); details.append(el('summary', '查看 10 项职业信息'));
  const list = el('dl');
  for (const [key, label] of Object.entries(fields)) {
    const row = el('div', undefined, 'field'); row.append(el('dt', label)); const value = el('dd');
    if (Array.isArray(profile[key])) { const ul = el('ul'); profile[key].forEach(text => ul.append(el('li', text))); value.append(ul); }
    else if (key === 'source') {
      const source = profile.source;
      const link = el('a', `${source.name} · 查看原文 ↗`); link.href = source.url; link.target = '_blank'; link.rel = 'noopener noreferrer';
      value.append(link, el('p', `查阅：${source.accessed} · ${source.adaptation}`, 'source-note'), el('p', source.mapping_note, 'source-note'));
    } else value.textContent = profile[key];
    row.append(value); list.append(row);
  }
  details.append(list); content.append(details); card.append(portrait, content); return card;
}
function updatePosition() {
  if (!cards.length) return;
  const left = $('cards').scrollLeft;
  current = cards.reduce((closest, card, index) => Math.abs(card.offsetLeft - cards[0].offsetLeft - left) < Math.abs(cards[closest].offsetLeft - cards[0].offsetLeft - left) ? index : closest, 0);
  $('position').textContent = `${current + 1} / ${cards.length}`;
  $('previous').disabled = current === 0; $('next').disabled = current === cards.length - 1;
  [...$('pages').children].forEach((button, index) => button.setAttribute('aria-current', String(index === current)));
}
function go(index) { const card = cards[Math.max(0, Math.min(cards.length - 1, index))]; if (card) $('cards').scrollTo({ left: card.offsetLeft - cards[0].offsetLeft, behavior: reducedMotion.matches ? 'instant' : 'smooth' }); }
$('previous').addEventListener('click', () => go(current - 1)); $('next').addEventListener('click', () => go(current + 1));
$('cards').addEventListener('keydown', event => { if (event.target !== $('cards')) return; const next = { ArrowLeft: current - 1, ArrowRight: current + 1, Home: 0, End: cards.length - 1 }[event.key]; if (next !== undefined) { event.preventDefault(); go(next); } });
$('cards').addEventListener('scroll', updatePosition, { passive: true });
let drag;
$('cards').addEventListener('pointerdown', event => { if (event.pointerType !== 'mouse' || event.button !== 0 || event.target.closest('a, button, summary, details')) return; drag = { x: event.clientX, left: $('cards').scrollLeft, id: event.pointerId }; });
$('cards').addEventListener('pointermove', event => { if (!drag || Math.abs(event.clientX - drag.x) < 5) return; $('cards').setPointerCapture(drag.id); $('cards').classList.add('dragging'); $('cards').scrollLeft = drag.left - (event.clientX - drag.x); });
function endDrag() { if (!drag) return; drag = undefined; $('cards').classList.remove('dragging'); updatePosition(); go(current); }
$('cards').addEventListener('pointerup', endDrag); $('cards').addEventListener('pointercancel', endDrag);
$('cards').addEventListener('lostpointercapture', endDrag);
window.addEventListener('resize', () => go(current));
async function start() {
  const results = await Promise.allSettled(occupations.map(async item => { const response = await fetch(logoURL(item.file), { cache: 'no-store' }); if (!response.ok) throw new Error(`HTTP ${response.status}`); return response.json(); }));
  let failures = 0;
  results.forEach((result, index) => { if (result.status !== 'fulfilled') { failures++; return; } const profile = result.value; const card = renderCard(profile, occupations[index], cards.length); cards.push(card); $('cards').append(card); const page = el('button'); page.type = 'button'; page.setAttribute('aria-label', profile.display_name); const pageIndex = cards.length - 1; page.addEventListener('click', () => go(pageIndex)); $('pages').append(page); });
  $('roster-status').hidden = !failures; $('roster-status').textContent = cards.length ? `${failures} 个职业介绍暂时无法读取。` : '职业介绍加载失败，请刷新重试。';
  updatePosition();
}
start().catch(error => { $('roster-status').hidden = false; $('roster-status').textContent = `职业介绍加载失败：${error.message}`; });
