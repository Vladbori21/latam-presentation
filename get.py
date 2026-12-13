import json,subprocess,time,re,os
T={'rio':'Christ the Redeemer - Cristo Redentor - Rio.jpg','potosi':'Cerro Rico over Potosí, Bolivia.jpg','cusco':'Catedral, Plaza de Armas, Cusco, Perú, 2015-07-31, DD 77.JPG',
'salvador':'Largo do Pelourinho Salvador 2019-9754 (cropped).jpg','favela':'Comunidade da Favela Paraisópolis (3251266340).jpg','monterrey':'Skyline de Monterrey.jpg',
'maquila':'Industria maquiladora en Tlaxcala 01.jpg','border':'Mexico-US border at Tijuana.jpg','caravan':'Caravana migrante 13.jpg',
'maracaibo':'Oil tanker crossing the bridge over Lake Maracaibo 3.jpg','caracas':'Panoramic view of Caracas 3.jpg','lapaz':'Conflictos sociales de mayo, La Paz 07.jpg',
'santiago':'Gran Santiago Tower, Views from San Critóbal Hill - Santiago - Chile 01.jpg','baires':'Obelisco de Buenos Aires at sunset.jpg','soy':'Alto Taquari.jpg',
'santos':'At Santos, Brazil 2017 020.jpg','uyuni':'Salar de Uyuni, Bolivia, 2016-02-04, DD 16-18 HDR.JPG','atacama':'Salar de Atacama, Chile.jpg',
'chuqui':'Mina de Chuquicamata, Calama, Chile, 2016-02-01, DD 126.JPG','panama':'Miraflores Locks Panama canal.jpg','machu':'Machu Picchu, Perú, 2015-07-30, DD 47.JPG','amazon':'Aerial view of the Amazon Rainforest.jpg'}
import sys
T.update(json.loads(sys.argv[1]) if len(sys.argv)>1 else {})
UA='student-presentation/1.0'
cred=json.load(open('../../credits.json')) if os.path.exists('../../credits.json') else {}
todo={k:v for k,v in T.items() if not os.path.exists(k+'.jpg')}
ks=list(todo)
for i in range(0,len(ks),10):
    ch=ks[i:i+10]
    r=subprocess.run(['curl','-s','-m','60','-G','https://commons.wikimedia.org/w/api.php','--data-urlencode','action=query','--data-urlencode','titles='+'|'.join('File:'+todo[k] for k in ch),'--data-urlencode','prop=imageinfo','--data-urlencode','iiprop=url|extmetadata','--data-urlencode','iiurlwidth=1800','--data-urlencode','format=json','-A',UA],capture_output=True,text=True)
    d=json.loads(r.stdout)['query']
    norm={n['to']:n['from'] for n in d.get('normalized',[])}
    byt={p['title'][5:]:p for p in d['pages'].values()}
    for k in ch:
        p=byt.get(todo[k].replace('_',' '))
        if not p or 'imageinfo' not in p: print('MISSING',k);continue
        i0=p['imageinfo'][0];m=i0['extmetadata']
        cred[k]=[re.sub('<[^>]+>','',m.get('Artist',{}).get('value','?')),m.get('LicenseShortName',{}).get('value','?'),todo[k]]
        for a in range(4):
            time.sleep(5)
            subprocess.run(['curl','-s','-m','120','-L','-A',UA,'-o',k+'.jpg',i0['thumburl']])
            if os.path.getsize(k+'.jpg')>20000: break
        print(k,os.path.getsize(k+'.jpg'))
    json.dump(cred,open('../../credits.json','w'),ensure_ascii=False,indent=1)
