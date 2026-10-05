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
