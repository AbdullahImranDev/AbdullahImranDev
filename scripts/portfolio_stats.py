import json,os,urllib.request
from PIL import Image,ImageDraw,ImageFont
user='AbdullahImranDev'
data=None
if os.getenv('GH_TOKEN'):
    query='''{user(login:"AbdullahImranDev"){followers{totalCount} repositories(first:100,privacy:PUBLIC,ownerAffiliations:OWNER,orderBy:{field:UPDATED_AT,direction:DESC}){totalCount nodes{isFork primaryLanguage{name}}} contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{weekday contributionCount}}}}}}'''
    req=urllib.request.Request('https://api.github.com/graphql',json.dumps(dict(query=query)).encode(),{'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
    data=json.load(urllib.request.urlopen(req,timeout=30))['data']['user']
    assert data
font='/usr/share/fonts/truetype/dejavu/DejaVuSansMono'
red='#ff4149'
for mode,bg,fg,mut,dim in [('dark','#0d1117','#f0f5fa','#a2acba','#282d35'),('light','#ffffff','#181d24','#536071','#e8ebef')]:
    def label(x,y,s,n=21,c=fg,b=False):
        d.text((x,y),s,font=ImageFont.truetype(font+('-Bold' if b else '')+'.ttf',n),fill=c,anchor='lm')
    def box(x,y,w,h,c): d.rectangle((x,y,x+w-1,y+h-1),fill=c)
    def heading(y,title,cmd):
        box(26,y-6,12,12,red);label(54,y,title,24,fg,True);label(200,y,cmd,18,mut)
    panel=Image.new('RGB',(1000,450 if data else 195),bg);d=ImageDraw.Draw(panel)
    heading(36,'stack','ls ~/focus')
    for i,(icon,name) in enumerate([('Py','Python'),('C#','C Sharp'),('{}','OOP'),('GH','GitHub')]):
        x=28+i*242;box(x,90,54,54,dim);label(x+6,117,icon,22,red,True);label(x+65,117,name,19)
    if data:
        cal=data['contributionsCollection']['contributionCalendar'];repos=data['repositories']
        heading(193,'activity','past year')
        label(26,242,f"{cal['totalContributions']} contributions     {repos['totalCount']} public repos     {data['followers']['totalCount']} followers",21)
        for i,w in enumerate(cal['weeks'][-53:]):
            for day in w['contributionDays']:
                n=day['contributionCount'];box(26+i*18,277+day['weekday']*16,15,13,[dim,'#79212e','#bc2436','#ff4149','#ff9494'][min(n,4)])
        langs=list(dict.fromkeys(r['primaryLanguage']['name'] for r in repos['nodes'] if r['primaryLanguage'] and not r['isFork']))
        label(26,422,'Primary languages   '+(' / '.join(langs[:5]) or '—')[:59],19,mut)
    panel.save(mode+'.png')
