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

export function attachEvaluationFunctions(groups, definition) {
  const teams = Array.isArray(definition?.teams) ? definition.teams : [];
  const finalFunctions = Array.isArray(definition?.evals) ? definition.evals : [];
  return groups.map(group => ({
    ...group,
    items: group.items.map(item => {
      let definitions = [];
      if (group.key === 'member') {
        const team = teams.find(team => team.occupation === item.name);
        definitions = Array.isArray(team?.member_eval) ? team.member_eval : [];
      } else if (group.key === 'final') {
        const number = item.name.match(/^Final evaluator (\d+)$/i);
        if (number && Number(number[1]) > 0) definitions = [finalFunctions[Number(number[1]) - 1]];
      }
      const functions = definitions.filter(fn => fn && typeof fn.code === 'string' && fn.code.trim()).map(fn => ({
        code: fn.code,
        file: typeof fn.file === 'string' ? fn.file : '',
        type: typeof fn.type === 'string' ? fn.type : '',
        signature: fn.code.match(/^\s*(?:async\s+)?def\s+([^\n]+?)\s*:/m)?.[1] || '评测函数'
      }));
      return { ...item, functions };
    })
  }));
}

function renderFunction(fn, tokenize) {
  const details = element('details', undefined, 'eval-function');
  details.append(element('summary', fn.signature + ' · 查看函数'));
  const toolbar = element('div', undefined, 'function-toolbar');
  const caption = element('span', 'Python · ' + fn.code.split('\n').length + ' 行');
  const copy = element('button', '复制代码');
  copy.type = 'button';
  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(fn.code);
      copy.textContent = '已复制';
    } catch {
      copy.textContent = '复制失败，请选择代码复制';
    }
  });
  toolbar.append(caption, copy);
  details.append(toolbar);
  if (fn.file) details.append(element('p', '评测文件：' + fn.file, 'function-file'));
  const pre = element('pre');
  const code = element('code');
  for (const token of tokenize(fn.code, 'python')) {
    code.append(element('span', token.text, token.kind ? 'syntax-' + token.kind : undefined));
  }
  pre.append(code);
  details.append(pre);
  return details;
}

async function start() {
  const $ = id => document.getElementById(id);
  $('retry').hidden = true;
  $('source').hidden = $('overview').hidden = $('results').hidden = true;
  $('status').hidden = false;
  $('status').dataset.state = 'loading';
  $('status').textContent = '正在读取评测结果…';
  $('function-status').hidden = true;
  try {
    const { task, dataURL, occupations, logoURL, createAvatar, tokenize } = await import('./shared.mjs?v=taskview-5');
    $('example').textContent = task.label;
    document.title = task.label + ' · 评测结果 | FATE';
    if (!task.evaluationPath) {
      $('status').dataset.state = 'empty';
      $('status').textContent = '这个 Example 暂无评测结果。';
      return;
    }
    const url = dataURL(task.evaluationPath);
    const [response, definition] = await Promise.all([
      fetch(url, { cache: 'no-store' }),
      fetch(dataURL(task.taskPath), { cache: 'no-store' }).then(response => {
        if (!response.ok) throw new Error('评测函数读取失败');
        return response.json();
      }).catch(() => null)
    ]);
    if (!response.ok) throw new Error('评测结果读取失败（HTTP ' + response.status + '）');
    const groups = attachEvaluationFunctions(normalizeEvaluation(await response.json()), definition);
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
    if (!definition) {
      $('function-status').textContent = '评测函数暂时无法读取，得分仍可查看。';
      $('function-status').hidden = false;
    }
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
        const head = element('div', undefined, 'result-item-head');
        if (group.key === 'member') head.append(createAvatar(item.name));
        const name = element('span', names.get(item.name) || item.name, 'result-name');
        name.title = item.name;
        const score = element('span', item.score.toFixed(2), 'item-score');
        score.dataset.zero = String(item.score === 0);
        score.setAttribute('aria-label', '得分 ' + item.score);
        head.append(name, score);
        row.append(head);
        for (const fn of item.functions) row.append(renderFunction(fn, tokenize));
        if (!item.functions.length) row.append(element('p', '未提供对应的评测函数。', 'function-unavailable'));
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
