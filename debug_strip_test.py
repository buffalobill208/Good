from pathlib import Path
p = Path('/Users/papa/Documents/Recipes/Good/Pappardelle Bolognese - How To Feed A Loon.md')
text = p.read_text(encoding='utf-8')
lines = text.splitlines()
non_fence = [ln for ln in lines if ln.strip() not in ('```markdown','```')]
new_text = '\n'.join(non_fence)
print('Has fence lines?', any(ln.strip() in ('```markdown','```') for ln in lines))
print('First 5 lines:', lines[:5])
print('New text starts with:', new_text[:40].replace('\n','\\n'))
print('Change?', new_text != text)
PY