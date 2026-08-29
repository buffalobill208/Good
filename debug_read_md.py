text = open('/Users/papa/Documents/Recipes/Good/Pappardelle Bolognese - How To Feed A Loon.md','r',encoding='utf-8').read()
print('FIRST-LINE:', text.splitlines()[0] if text.splitlines() else 'EMPTY')
print('LAST-LINE:', text.splitlines()[-1] if text.splitlines() else 'EMPTY')
print('FIRST-LINE-STRIP:', text.splitlines()[0].strip() if text.splitlines() else '')
print('LAST-LINE-STRIP:', text.splitlines()[-1].strip() if text.splitlines() else '')
print('STARTS WITH FENCE?', text.startswith('```markdown'))
PY