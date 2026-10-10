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
  const sourcesFor = definitions => definitions.flatMap(fn => {
    if (!fn || typeof fn !== 'object') return [];
    const file = typeof fn.file === 'string' ? fn.file : '';
    if (typeof fn.code === 'string' && fn.code.trim()) {
      return [{
        kind: 'code',
        source: fn.code,
        file,
        signature: fn.code.match(/^\s*(?:async\s+)?def\s+([^\n]+?)\s*:/m)?.[1] || '评测函数'
      }];
    }
    if (fn.type === 'llm' && typeof fn.prompt === 'string' && fn.prompt.trim()) {
      return [{ kind: 'prompt', source: fn.prompt.trim(), file }];
    }
    return [];
  });
  return groups.map(group => {
    const occurrences = new Map();
    const scoredItems = group.items.map(item => {
      let definitions = [];
      if (group.key === 'member') {
        const team = teams.find(team => team.occupation === item.name);
        const index = occurrences.get(item.name) || 0;
        occurrences.set(item.name, index + 1);
        definitions = Array.isArray(team?.member_eval) ? [team.member_eval[index]] : [];
      } else if (group.key === 'final') {
        const number = item.name.match(/^Final evaluator (\d+)$/i);
        if (number && Number(number[1]) > 0) definitions = [finalFunctions[Number(number[1]) - 1]];
      }
      const functions = sourcesFor(definitions);
      return { name: item.name, evaluations: [{ score: item.score, functions }] };
    });
    if (group.key !== 'member') return { ...group, items: scoredItems };

    const roles = new Map();
    for (const item of scoredItems) {
      const role = roles.get(item.name) || { name: item.name, evaluations: [] };
      role.evaluations.push(...item.evaluations);
      roles.set(item.name, role);
    }
    return { ...group, items: [...roles.values()] };
  });
}

function renderFunction(fn, tokenize) {
  const isPrompt = fn.kind === 'prompt';
  const details = element('details', undefined, 'eval-function');
  details.append(element('summary', isPrompt ? 'LLM 评估提示词 · 查看 prompt' : fn.signature + ' · 查看函数'));
  const toolbar = element('div', undefined, 'function-toolbar');
  const caption = element('span', (isPrompt ? 'LLM prompt' : 'Python') + ' · ' + fn.source.split('\n').length + ' 行');
  const copy = element('button', '复制代码');
  if (isPrompt) copy.textContent = '复制 prompt';
  copy.type = 'button';
  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(fn.source);
      copy.textContent = '已复制';
    } catch {
      copy.textContent = '复制失败，请手动选择内容复制';
    }
  });
  toolbar.append(caption, copy);
  details.append(toolbar);
  if (fn.file) details.append(element('p', '评测文件：' + fn.file, 'function-file'));
  const pre = element('pre');
  const code = element('code');
  if (isPrompt) {
    code.textContent = fn.source;
  } else {
    for (const token of tokenize(fn.source, 'python')) {
      code.append(element('span', token.text, token.kind ? 'syntax-' + token.kind : undefined));
    }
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
    const { task, dataURL, occupations, logoURL, createAvatar, tokenize } = await import('./shared.mjs?v=taskview-6');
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
      const groupScoreCount = group.key === 'member'
        ? group.items.reduce((total, item) => total + item.evaluations.length, 0)
        : group.items.length;
      const caption = group.key === 'member'
        ? '平均得分 · ' + group.items.length + ' 个角色 · ' + groupScoreCount + ' 项评分'
        : '平均得分 · ' + groupScoreCount + ' 项评分';
      card.append(score, meter, element('span', caption, 'score-caption'));
      $('overview').append(card);
      const details = element('details', undefined, 'result-group');
      const scoreCount = group.key === 'member'
        ? group.items.reduce((total, item) => total + item.evaluations.length, 0)
        : group.items.length;
      details.append(element('summary', group.label + '明细 · ' + group.items.length + ' 个' + (group.key === 'member' ? '角色 · ' : '评分项 · ') + scoreCount + ' 项评分'));
      const list = element('ul', undefined, 'result-list');
      for (const item of group.items) {
        const row = element('li', undefined, 'result-item');
        const head = element('div', undefined, 'result-item-head');
        if (group.key === 'member') head.append(createAvatar(item.name));
        const name = element('span', names.get(item.name) || item.name, 'result-name');
        name.title = item.name;
        head.append(name);
        if (item.evaluations.length === 1) {
          const score = element('span', item.evaluations[0].score.toFixed(2), 'item-score');
          score.dataset.zero = String(item.evaluations[0].score === 0);
          score.setAttribute('aria-label', '得分 ' + item.evaluations[0].score);
          head.append(score);
        } else {
          head.append(element('span', item.evaluations.length + ' 项评分', 'evaluation-count'));
        }
        row.append(head);
        item.evaluations.forEach((evaluation, index) => {
          const entry = element('section', undefined, item.evaluations.length > 1 ? 'member-evaluation' : 'single-evaluation');
          if (item.evaluations.length > 1) {
            const evaluationHead = element('div', undefined, 'member-evaluation-head');
            evaluationHead.append(element('span', '评估 ' + (index + 1)));
            const score = element('span', evaluation.score.toFixed(2), 'item-score');
            score.dataset.zero = String(evaluation.score === 0);
            score.setAttribute('aria-label', '得分 ' + evaluation.score);
            evaluationHead.append(score);
            entry.append(evaluationHead);
          }
          for (const fn of evaluation.functions) entry.append(renderFunction(fn, tokenize));
          if (!evaluation.functions.length) entry.append(element('p', '未提供对应的评测函数。', 'function-unavailable'));
          row.append(entry);
        });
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
