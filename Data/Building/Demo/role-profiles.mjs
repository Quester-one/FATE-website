export const occupations = [
  { file: 'Architectural and Engineering Managers.json', roles: ['Architectural and Engineering Managers'], avatar: 'manager.png', color: '#fff4cf' },
  { file: 'Architects.json', roles: ['Architects'], avatar: 'architect.png', color: '#dff8f3' },
  { file: 'Interior Designers.json', roles: ['Interior Designers'], avatar: 'interior-designer.png', color: '#ffe9df' },
  { file: 'Surveyors.json', roles: ['Surveyors', 'Surveyors / Photogrammetry Specialists'], avatar: 'surveyor.png', color: '#e4f6e8' },
  { file: 'Validation Engineers.json', roles: ['Validation Engineers'], avatar: 'validation-engineer.png', color: '#efe9ff' },
  { file: 'Computer Vision and Image Analysis Specialists.json', roles: ['Computer Vision / Image Analysis Specialists', 'Computer Vision and Image Analysis Specialists'], avatar: 'vision-analyst.png', color: '#e7edff' },
  { file: 'IFC and BIM Modelers.json', roles: ['IFC/BIM Modelers', 'IFC and BIM Modelers'], avatar: 'bim-modeler.png', color: '#ffe4f3' },
];
export const logoURL = file => new URL(`../Logo/${file}`, import.meta.url).href;
export function createAvatar(role) {
  const node = document.createElement('div');
  node.className = 'avatar';
  node.setAttribute('aria-hidden', 'true');
  const profile = occupations.find(item => item.roles.includes(role));
  const isUser = ['我', 'User', 'user'].includes(role);
  node.textContent = isUser ? '我' : role.split(/\s+/).filter(word => !['and', '&'].includes(word)).slice(0, 2).map(word => word[0]).join('').toUpperCase();
  if (profile || isUser) {
    node.style.background = profile?.color || '#e4f0ff';
    const image = document.createElement('img');
    image.src = logoURL(isUser ? 'user.png' : profile.avatar);
    image.alt = '';
    image.addEventListener('load', () => node.classList.add('avatar-loaded'));
    image.addEventListener('error', () => image.remove());
    node.append(image);
  }
  return node;
}
