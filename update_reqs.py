from pathlib import Path
p = Path('requirements.txt')
s = p.read_text(encoding='utf-8')
if s.rstrip().endswith('```'):
    s = s.rstrip()
    s = s[:-3].rstrip() + '\n' + 'greenlet\n\n```'
    p.write_text(s, encoding='utf-8')
    print('UPDATED')
else:
    # append if file doesn't end with backticks
    if 'greenlet' not in s.splitlines():
        p.write_text(s + '\n' + 'greenlet\n', encoding='utf-8')
        print('APPENDED')
    else:
        print('ALREADY_PRESENT')
print('---FILE CONTENT---')
print(p.read_text(encoding='utf-8'))
