import glob,re,os,html,collections
T=[];D=[]
for f in sorted(glob.glob('site/*.html')):
    s=open(f).read()
    t=html.unescape(re.search('<title>(.*?)</title>',s)[1]); d=html.unescape(re.search('name="description" content="(.*?)"',s)[1]); T.append(t);D.append(d)
    print(f'{os.path.basename(f):28} T{len(t):3} D{len(d):4} og:{s.count("property=\"og:")} canon:{s.count("rel=\"canonical\"")} icon:{s.count("rel=\"icon\"")} noindex:{s.count("noindex")} | {t}')
print('duplicate titles',len(T)-len(set(T)),'duplicate descriptions',len(D)-len(set(D)))
