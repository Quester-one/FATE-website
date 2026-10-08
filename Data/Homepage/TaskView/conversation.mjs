let shared;
try { shared = await import('./shared.mjs?v=taskview-4'); }
catch (error) {
  document.getElementById('overview').textContent = '加载失败';
  document.getElementById('notice').textContent = location.protocol === 'file:' ? '请通过 HTTP 服务打开页面。' : '配置加载失败：' + error.message;
  document.getElementById('timeline').replaceChildren();
  throw error;
}
const {createAvatar,parseTimeline,filterEvents,tokenize,occupations,logoURL,task,dataURL}=shared;
const $=id=>document.getElementById(id);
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
      const terminal = el('details', undefined, 'terminal');
      const bar = el('summary', undefined, 'terminal-bar');
      const dots = el('span', '⌘', 'terminal-dots');
      dots.setAttribute('aria-hidden', 'true');
      const language = fence[2].trim() || 'code';
      bar.append(dots, el('span', `${language} · ${code.length} 行工作记录`));
      terminal.append(bar);
      const pre = el('pre');
      const source = el('code');
      for (const token of tokenize(code.join('\n'), language)) {
        source.append(el('span', token.text, token.kind ? `syntax-${token.kind}` : undefined));
      }
      pre.append(source);
      terminal.append(pre);
      const copy = el('button', '复制代码', 'copy-code'); copy.type = 'button';
      copy.addEventListener('click', async () => { try { await navigator.clipboard.writeText(code.join('\n')); copy.textContent = '已复制'; } catch { copy.textContent = '复制失败，请选择代码复制'; } });
      terminal.append(copy);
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

let events=[],profiles=[],activeTab='all',activeMatch=-1,matched=[],searchTimer;
const expanded=new Set();
const displayName=role=>profiles.find(p=>p.item.roles.includes(role))?.data.display_name||role;
const labels={sent:'沟通',received:'接收检查',code:'代码工作',ready:'完成',other:'工作记录'};
function roleChanged(role){$('role').value=role;render();}
function renderTeam(){const team=$('team');team.replaceChildren();const all=el('button','全部角色','role-chip');all.type='button';all.setAttribute('aria-pressed',String(!$('role').value));all.onclick=()=>roleChanged('');team.append(all);for(const role of [...new Set(events.map(e=>e.role))]){const b=el('button',undefined,'role-chip');b.type='button';b.title=role;b.setAttribute('aria-pressed',String($('role').value===role));b.append(createAvatar(role),el('span',displayName(role)));b.onclick=()=>roleChanged($('role').value===role?'':role);team.append(b);}}
function renderRecipients(event) {
  const route = el('div', undefined, 'message-route');
  route.setAttribute('aria-label', '发送给：' + event.recipients.map(displayName).join('、'));
  const label = el('span', '发送给', 'route-label');
  const arrow = el('span', '→', 'route-arrow');
  arrow.setAttribute('aria-hidden', 'true');
  route.append(label, arrow);
  for (const role of event.recipients) {
    const recipient = el('span', undefined, 'recipient-chip');
    recipient.title = role;
    recipient.append(createAvatar(role), el('span', displayName(role), 'recipient-name'));
    route.append(recipient);
  }
  return route;
}
function makeContent(event,bubble){const content=el('div',undefined,'message-content');renderBody(event.messageBody,content);if(event.messageBody.length>650 && event.kind!=='code'){const key='message-'+event.id;content.classList.toggle('collapsed',!expanded.has(key));const toggle=el('button',expanded.has(key)?'收起全文':'展开全文','expand');toggle.type='button';toggle.onclick=()=>{const open=!expanded.has(key);if(open)expanded.add(key);else expanded.delete(key);content.classList.toggle('collapsed',!open);toggle.textContent=open?'收起全文':'展开全文';if(!open)bubble.scrollIntoView({block:'nearest'});};bubble.append(content,toggle);}else bubble.append(content);renderAttachments(event,bubble);}
function highlight(container,query){if(!query)return;const walker=document.createTreeWalker(container,NodeFilter.SHOW_TEXT);const nodes=[];while(walker.nextNode())if(!walker.currentNode.parentElement.closest('button'))nodes.push(walker.currentNode);for(const node of nodes){const text=node.data,lower=text.toLowerCase();let start=0,index=lower.indexOf(query);if(index<0)continue;const frag=document.createDocumentFragment();while(index>=0){frag.append(document.createTextNode(text.slice(start,index)),el('mark',text.slice(index,index+query.length)));start=index+query.length;index=lower.indexOf(query,start);}frag.append(document.createTextNode(text.slice(start)));node.replaceWith(frag);}}
function render(){const scroll=window.scrollY;renderTeam();document.querySelectorAll('[data-tab]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.tab===activeTab)));const query=$('search').value.trim().toLowerCase();let filtered=filterEvents(events,{role:$('role').value,kind:$('kind').value});filtered=filtered.filter(e=>activeTab==='all'||activeTab==='conversation'&&e.kind==='sent'||activeTab==='work'&&['code','received','ready','other'].includes(e.kind)||activeTab==='files'&&e.attachments.length);
// Include translated role names while retaining full original-log search.
if(query)filtered=filtered.filter(e=>(e.role+'\n'+displayName(e.role)+'\n'+e.body+'\n'+e.time).toLowerCase().includes(query));
$('count').textContent='显示 '+filtered.length+' / '+events.length+' 条记录';const frag=document.createDocumentFragment();for(const event of filtered){const article=el('article',undefined,'event');article.dataset.kind=event.kind;article.dataset.event=event.id;const time=el('time',event.time);if(event.kind==='ready'){article.classList.add('system-event');article.append(el('span',displayName(event.role)+' · 工作完成','system-pill'),time);frag.append(article);continue;}const row=el('div',undefined,'chat-row');const avatar=createAvatar(event.role);const body=el('div',undefined,'body');const head=el('div',undefined,'event-head');const name=el('h2',displayName(event.role));name.title=event.role;head.append(name,el('span',labels[event.kind],'badge'),time);const bubble=el('div',undefined,'bubble');if(event.kind==='sent')bubble.append(renderRecipients(event));
if(event.kind==='received'){const record=el('details',undefined,'record');record.open=expanded.has('record-'+event.id);record.append(el('summary','接收 '+event.receivedCount+' 条消息'+(event.attachments.length?' · '+event.attachments.length+' 个文件':'')));makeContent(event,record);record.ontoggle=()=>{if(record.open)expanded.add('record-'+event.id);else expanded.delete('record-'+event.id);};bubble.append(record);}else makeContent(event,bubble);
body.append(head,bubble);row.append(avatar,body);article.append(row);for(const [index,terminal]of [...article.querySelectorAll('.terminal')].entries()){const key='code-'+event.id+'-'+index;terminal.open=expanded.has(key);terminal.ontoggle=()=>{if(terminal.open)expanded.add(key);else expanded.delete(key);};}highlight(article,query);frag.append(article);}
if(!filtered.length)frag.append(el('p','没有匹配的记录。试试其他关键词，或重置筛选。','empty'));$('timeline').replaceChildren(frag);matched=query?[...$('timeline').querySelectorAll('.event')]:[];activeMatch=-1;updateSearch();window.scrollTo(0,scroll);}
function updateSearch(){$('matches').textContent=matched.length?(activeMatch<0?'':(activeMatch+1)+' / ')+matched.length+' 条':$('search').value.trim()?'无结果':'';$('previous').disabled=$('next').disabled=!matched.length;}
function navigateMatch(step){if(!matched.length)return;matched[activeMatch]?.classList.remove('search-current');activeMatch=activeMatch<0?(step<0?matched.length-1:0):(activeMatch+step+matched.length)%matched.length;const node=matched[activeMatch];node.classList.add('search-current');node.querySelectorAll('details').forEach(d=>d.open=true);node.querySelectorAll('.collapsed').forEach(c=>{c.classList.remove('collapsed');const toggle=c.nextElementSibling;if(toggle?.classList.contains('expand')){expanded.add('message-'+node.dataset.event);toggle.textContent='收起全文';}});node.style.scrollMarginTop=(document.querySelector('.controls').offsetHeight+16)+'px';node.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});updateSearch();}
function showProfile(index){const profile=profiles[index];if(!profile)return;document.querySelectorAll('[data-profile]').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.profile)===index)));const container=$('profile-content');container.replaceChildren();const hero=el('div',undefined,'profile-hero');const image=el('img');image.src=logoURL(profile.data.avatar);image.alt='';const title=el('div');title.append(el('h2',profile.data.display_name),el('p',profile.data.role));hero.append(image,title);container.append(hero,el('p',profile.data.summary));for(const [key,label]of [['tasks','主要任务'],['work_activities','工作活动'],['knowledge','知识领域']]){container.append(el('h3',label));const list=el('ul');for(const text of profile.data[key]||[])list.append(el('li',text));container.append(list);}if(profile.data.source?.url){const source=el('a','职业信息来源 ↗');source.href=profile.data.source.url;source.target='_blank';source.rel='noopener noreferrer';container.append(source);}}
async function start(){try{const results=await Promise.allSettled([fetch(dataURL(task.path)).then(async r=>{if(!r.ok)throw Error('日志加载失败：HTTP '+r.status);return r.text();}),fetch(dataURL(task.taskPath)).then(async r=>{if(!r.ok)throw Error('任务简报加载失败');return r.json();}),...occupations.map(async item=>{const r=await fetch(logoURL(item.file));if(!r.ok)throw Error('职业介绍加载失败');return {item,data:await r.json()};})]);if(results[0].status!=='fulfilled')throw results[0].reason;events=parseTimeline(results[0].value);if(!events.length)throw Error('暂无可读取的团队记录');profiles=results.slice(2).filter(r=>r.status==='fulfilled').map(r=>r.value);const roles=[...new Set(events.map(e=>e.role))];$('role').replaceChildren(new Option('全部角色',''),...roles.map(r=>new Option(displayName(r),r)));$('overview').textContent=roles.length+' 位成员 · '+events.length+' 条记录';$('source').href=dataURL(task.path);$('source').hidden=false;
if(results[1].status==='fulfilled'){const data=results[1].value;if(typeof data.question==='string'){const brief=el('details',undefined,'brief');const summary=el('summary','任务简报 · 查看完整任务');summary.append(el('p',data.question,'brief-preview'));brief.append(summary);if(data.id)brief.append(el('p',data.id,'task-id'));brief.append(el('p',data.question,'text'));$('published-task').replaceChildren(brief);$('published-task').hidden=false;}}else $('notice').textContent='任务简报暂时无法读取，团队记录仍可浏览。';
profiles.forEach((p,i)=>{const b=el('button',p.data.display_name);b.dataset.profile=i;b.setAttribute('aria-pressed','false');b.onclick=()=>showProfile(i);$('profile-tabs').append(b);});$('profiles').disabled=!profiles.length;render();}catch(error){$('overview').textContent='加载失败';$('notice').textContent=location.protocol==='file:'?'请通过 HTTP 服务打开页面。':error.message;$('timeline').replaceChildren(el('p','记录加载失败，请刷新重试。','empty'));}}
document.querySelectorAll('[data-tab]').forEach(b=>b.onclick=()=>{activeTab=b.dataset.tab;$('kind').value='';render();});$('role').onchange=$('kind').onchange=render;$('search').oninput=()=>{clearTimeout(searchTimer);searchTimer=setTimeout(()=>{searchTimer=undefined;render();},140);};$('search').onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();if(searchTimer){clearTimeout(searchTimer);searchTimer=undefined;render();}navigateMatch(e.shiftKey?-1:1);}};$('previous').onclick=()=>navigateMatch(-1);$('next').onclick=()=>navigateMatch(1);$('reset').onclick=()=>{clearTimeout(searchTimer);$('role').value=$('kind').value=$('search').value='';activeTab='all';render();};$('filter-toggle').onclick=()=>{const open=$('advanced').hidden;$('advanced').hidden=!open;$('filter-toggle').setAttribute('aria-expanded',String(open));};$('profiles').onclick=()=>{showProfile(0);$('profile-dialog').showModal();};$('close-dialog').onclick=()=>$('profile-dialog').close();$('profile-dialog').onclick=e=>{if(e.target===$('profile-dialog')){const r=e.target.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)e.target.close();}};
start();
