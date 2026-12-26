import json
S='/home/claude/colours/src/'
def go(l):
    x=lambda a,b:a if l=='fr' else b
    V=lambda n,d,t='',dim=.12:dict(kind='edito' if t else 'plain',src=f'{S}w{n}.mp4',dur=d,z=[1,1.02],dim=dim,**({'text':t} if t else {}))
    P=[dict(kind='map',dur=3.2,top='THE SOUL OF MARRAKECH',text=x('Les couleurs','The colours'),list=x('MÉDINA · DÉSERT · SOUKS','MEDINA · DESERT · SOUKS')),
     dict(kind='title',src=S+'couleurs-epices.jpg',dur=3.8,big='Colours of Marrakech',text=x('Les couleurs de Marrakech','Where colour meets history'),z=[1.04,1.1],dim=.42),
     V(1,3.9,x("Marrakech,|où les couleurs vibrantes|rencontrent l'histoire ancienne.","Marrakech,|where vibrant colours|meet ancient history."),.28),
     V(2,3.5),V(3,2.5),
     V(4,3.9,x("Sensations fortes|et magie des dunes.","Pure thrills|and the magic of the dunes."),.24),
     V(5,2.6),V(6,3.4,dim=.2),V(7,3.0),
     V(8,3.7,x("Et chaque coin|vous invite","And every corner|invites you"),.38),
     V(9,3.7,x("à découvrir|l'inattendu.","to discover|the unexpected."),.2),
     dict(kind='edito',src=S+'riad-bananier-bassin.jpg',dur=5.0,cx=.5,dim=.34,z=[1,1.06],text=x('On vient pour les couleurs.|On reste pour y vivre.','Come for the colours.|Stay for life.')),
     dict(kind='endcard',dur=5.2,text=x('Habiter et investir à Marrakech','Living and investing in Marrakech'))]
    json.dump(dict(series='Colours of Marrakech',header='THE SOUL OF MARRAKECH',header_sub='COLOURS OF MARRAKECH',end_title='Colours of Marrakech',sign=x('MARRAKECH, DEPUIS 2001','MARRAKECH, SINCE 2001'),music='/home/claude/colours/music60.wav',music_vol=1.24,scale=1.32,plans=P),open(l+'4.json','w'),ensure_ascii=False)
go('fr');go('en')
