import re,sys,esprima
for f in ['index.html','kadin/index.html','erkek/index.html']:
    s=open(f).read()
    for i,js in enumerate(re.findall(r'<script>(.*?)</script>',s,re.S)):
        try: esprima.parseScript(js); print(f,i,'ES2017 OK')
        except Exception as e: print(f,i,'HATA:',e)
