# -*- coding: utf-8 -*-\nimport os 
for root, dirs, files in os.walk('.'): 
    for f in files: 
        if f.endswith('.py'): 
            p = os.path.join(root, f) 
            c = open(p, 'r', encoding='utf-8', errors='ignore').read() 
            c = '# -*- coding: utf-8 -*-\\n' + c.replace('from ', 'from ') 
            open(p, 'w', encoding='utf-8').write(c) 
            print('OK', p) 
