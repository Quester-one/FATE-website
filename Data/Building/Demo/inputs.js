const files = [
  ['view_01_isometric_ne.png', '01 · 东北等轴视图'],
  ['view_02_positive_x.png', '02 · X 正方向'],
  ['view_03_negative_x.png', '03 · X 负方向'],
  ['view_04_positive_y.png', '04 · Y 正方向'],
  ['view_05_negative_y.png', '05 · Y 负方向'],
  ['view_06_top.png', '06 · 顶视图'],
  ['view_07_isometric_sw.png', '07 · 西南等轴视图'],
  ['views.json', '相机参数 · views.json']
];
const select = document.getElementById('file');
const image = document.getElementById('image');
const json = document.getElementById('json');
const status = document.getElementById('status');
const thumbnails = document.getElementById('thumbnails');
let version = 0;
const urlFor = name => new URL('../Example_1/Inputs/' + encodeURIComponent(name), document.baseURI).href;
async function show(index) {
  const request = ++version;
  const [name, label] = files[index];
  const url = urlFor(name);
  select.value = String(index);
  document.getElementById('original').href = url;
  [...thumbnails.children].forEach((button, i) => button.setAttribute('aria-pressed', String(i === index)));
  image.hidden = true;
  json.hidden = true;
  status.textContent = '正在加载……';
  if (name.endsWith('.json')) {
    try {
      const response = await fetch(url);
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const data = await response.json();
      if (request !== version) return;
      json.textContent = JSON.stringify(data, null, 2);
      json.hidden = false;
      status.textContent = '';
    } catch (error) {
      if (request === version) status.textContent = `参数加载失败：${error.message}`;
    }
  } else {
    const loaded = new Image();
    loaded.onload = () => {
      if (request !== version) return;
      image.src = url;
      image.alt = label;
      image.hidden = false;
      status.textContent = '';
    };
    loaded.onerror = () => { if (request === version) status.textContent = `无法加载 ${name}`; };
    loaded.src = url;
  }
}
files.forEach(([name, label], index) => {
  select.append(new Option(label, String(index)));
  const button = document.createElement('button');
  button.type = 'button';
  button.title = label;
  button.setAttribute('aria-label', label);
  button.setAttribute('aria-pressed', 'false');
  if (name.endsWith('.png')) {
    const thumb = document.createElement('img');
    thumb.src = urlFor(name);
    thumb.alt = '';
    button.append(thumb);
  } else {
    const text = document.createElement('span');
    text.textContent = '{ JSON }';
    button.append(text);
  }
  button.addEventListener('click', () => show(index));
  thumbnails.append(button);
});
select.addEventListener('change', () => show(Number(select.value)));
show(0);
