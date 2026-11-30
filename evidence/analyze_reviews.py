import sys,json,glob,os,csv,re,collections
sys.stdout.reconfigure(encoding="utf-8")
d,out=sys.argv[1],sys.argv[2]
rows=[]
for f in sorted(glob.glob(d+'/*.json')):
    cc=os.path.basename(f)[:2]
    for e in json.load(open(f,encoding='utf-8')).get('feed',{}).get('entry',[]):
        if 'im:rating' not in e: continue
        rows.append([cc.upper(),e.get('updated',{}).get('label','')[:10],int(e['im:rating']['label']),e['im:version']['label'],e['title']['label'],e['content']['label'].replace('\n',' ')])
with open(out,'w',newline='',encoding='utf-8-sig') as fh:
    w=csv.writer(fh); w.writerow(['store','date','rating','app_version','title','content']); w.writerows(rows)
themes={'Tiền: paywall/gói Super/tự gia hạn/trừ tiền':r'pay|subscri|super|price|money|charge|trả phí|tiền|gói|gia hạn|trừ|860k|refund',
'Năng lượng (energy)':r'energy|năng lượng|năng lương|hết pin',
'Quảng cáo':r'\bads?\b|advert|quảng cáo|\bqc\b',
'Chất lượng nội dung/chấm bài':r'sai|wrong|y hệt|skip|jumped|basics|entertainment|bổ ích|shallow|AI slop|recognition',
'AI (Video Call, giọng, AI slop)':r'\bAI\b|video call|lily|voice',
'Streak':r'streak|chuỗi'}
low=[r for r in rows if r[2]<=2]
for cc in ['US','VN']:
    rs=[r for r in rows if r[0]==cc]; c=collections.Counter(r[2] for r in rs)
    print(cc,len(rs),'dates',min(r[1] for r in rs),max(r[1] for r in rs),'ratings',dict(sorted(c.items())),'low',sum(1 for r in rs if r[2]<=2))
print('low total',len(low))
for k,p in themes.items(): print(k, sum(1 for r in low if re.search(p,r[4]+' '+r[5],re.I)))
