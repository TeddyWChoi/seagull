# index.html + img/ -> ../갈매기가돌아오는밤_발표홈페이지_한파일.html (이미지 내장)
import base64,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s=open('index.html',encoding='utf-8').read()
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
names=sorted(set(re.findall(r'url\(img/([a-z0-9_]+)\.jpg\)',s)))
s=re.sub(r'url\(img/([a-z0-9_]+)\.jpg\)',lambda m:f'var(--im-{m.group(1)})',s)
s=s.replace('<style>\n','<style>\n:root{'+''.join(f'--im-{n}:url(data:image/jpeg;base64,{b(f"img/{n}.jpg")});' for n in names)+'}\n',1)
s=re.sub(r'src="(img/[^"]+\.(jpg|png))"',lambda m:f'src="data:image/{"png" if m.group(2)=="png" else "jpeg"};base64,{b(m.group(1))}"',s)
s=re.sub(r"'(audio/[a-z0-9_]+)\.m4a'",lambda m:"'data:audio/mp4;base64,"+b(m.group(1)+'.m4a')+"'",s)
s=re.sub(r'"(audio/[a-z0-9_]+)\.m4a"',lambda m:'"data:audio/mp4;base64,'+b(m.group(1)+'.m4a')+'"',s)
assert 'img/' not in s and 'audio/nina' not in s
open('../갈매기가돌아오는밤_발표홈페이지_한파일.html','w',encoding='utf-8').write(s)
print(len(s)//1024,'KB')
