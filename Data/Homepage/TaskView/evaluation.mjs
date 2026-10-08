function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}

export function normalizeEvaluation(data) {
  if (!data || typeof data !== 'object') throw new Error('评测数据格式不正确');
  const validScore = value => typeof value === 'number' && Number.isFinite(value) && value >= 0 && value <= 1;
  return [['member', '中间评估'], ['final', '最终评估']].map(([key, fallback]) => {
    const group = data[key];
    if (!group || !validScore(group.average) || !Array.isArray(group.items)) {
      throw new Error('评测数据缺少有效的' + fallback + '得分');
    }
    const items = group.items.map(item => {
      if (!item || typeof item.name !== 'string' || !validScore(item.score)) {
        throw new Error(fallback + '明细格式不正确');
      }
      return { name: item.name, score: item.score };
    });
    return { key, label: typeof group.label === 'string' ? group.label : fallback, average: group.average, items };
  });
}

async function start() {
  const $ = id => document.getElementById(id);
  $('retry').hidden = true;
  $('source').hidden = $('overview').hidden = $('results').hidden = true;
  $('status').hidden = false;
  $('status').dataset.state = 'loading';
  $('status').textContent = '正在读取评测结果…';
  try {
    const { task, dataURL, occupations, logoURL, createAvatar } = await import('./shared.mjs?v=taskview-4');
    $('example').textContent = task.label;
    document.title = task.label + ' · 评测结果 | FATE';
    if (!task.evaluationPath) {
      $('status').dataset.state = 'empty';
      $('status').textContent = '这个 Example 暂无评测结果。';
      return;
    }
    const url = dataURL(task.evaluationPath);
    const response = await fetch(url, { cache: 'no-store' });
    if (!response.ok) throw new Error('评测结果读取失败（HTTP ' + response.status + '）');
    const groups = normalizeEvaluation(await response.json());
    const profiles = await Promise.allSettled(occupations.map(async item => {
      const response = await fetch(logoURL(item.file));
      if (!response.ok) throw new Error('职业介绍读取失败');
      return { item, data: await response.json() };
    }));
    const names = new Map();
    for (const result of profiles) {
      if (result.status !== 'fulfilled') continue;
      for (const role of result.value.item.roles) names.set(role, result.value.data.display_name);
    }
    $('overview').replaceChildren();
    $('results').replaceChildren();
    for (const group of groups) {
      const card = element('section', undefined, 'score-card');
      card.append(element('h2', group.label, 'score-label'));
      const score = element('strong', (group.average * 100).toFixed(1), 'score-value');
      score.append(element('small', '%'));
      const meter = element('meter');
      meter.min = 0;
      meter.max = 1;
      meter.value = group.average;
      meter.setAttribute('aria-label', group.label + '平均得分');
      card.append(score, meter, element('span', '平均得分 · ' + group.items.length + ' 项', 'score-caption'));
      $('overview').append(card);
      const details = element('details', undefined, 'result-group');
      details.append(element('summary', group.label + '明细 · ' + group.items.length + ' 项'));
      const list = element('ul', undefined, 'result-list');
      for (const item of group.items) {
        const row = element('li', undefined, 'result-item');
        if (group.key === 'member') row.append(createAvatar(item.name));
        const name = element('span', names.get(item.name) || item.name, 'result-name');
        name.title = item.name;
        const score = element('span', item.score.toFixed(2), 'item-score');
        score.dataset.zero = String(item.score === 0);
        score.setAttribute('aria-label', '得分 ' + item.score);
        row.append(name, score);
        list.append(row);
      }
      details.append(list);
      $('results').append(details);
    }
    $('source').href = url;
    $('source').hidden = $('overview').hidden = $('results').hidden = false;
    $('status').textContent = '';
    $('status').hidden = true;
  } catch (error) {
    $('status').dataset.state = 'error';
    $('status').textContent = location.protocol === 'file:' ? '请通过 HTTP 服务打开页面。' : error.message;
    $('retry').hidden = false;
  }
}

if (typeof document !== 'undefined') {
  document.getElementById('retry').addEventListener('click', start);
  start();
}
