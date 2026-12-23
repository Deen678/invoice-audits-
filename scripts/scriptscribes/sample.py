import json, ss as bnw
D=json.load(open('details.json')); S={}
for i,d in D.items():
    W=d['default_wc']; i=int(i)
    c={'base':(W,1,1,0,0),'w+25':(W+25,1,1,0,0),'w+250':(W+250,1,1,0,0),'w+1000':(W+1000,1,1,0,0),'img2':(W,2,1,0,0),'img5':(W,5,1,0,0),
       'exp':(W,1,1,1,0),'prem':(W,1,1,0,1),'expert':(W,1,1,0,2),'mix':(W+250,3,2,1,2),'mix2':(W+100,2,3,1,1)}
    S[i]={k:[v,bnw.price(i,wc=v[0],img=v[1],qty=v[2],ta=v[3],q=v[4])] for k,v in c.items()}
    print(i,d['name'].strip(),{k:x[1] for k,x in S[i].items()})
json.dump(S,open('samples.json','w'),indent=1)
