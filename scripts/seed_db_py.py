import sqlite3,os
p=os.path.join(os.path.dirname(__file__),'..','backend','database.db')
if os.path.exists(p): os.remove(p)
conn=sqlite3.connect(p)
c=conn.cursor()
c.execute('CREATE TABLE videos(id INTEGER PRIMARY KEY,title TEXT,description TEXT,url TEXT,thumbnail TEXT,views INTEGER,tags TEXT)')
videos=[
 (1,'Flowers','Sample flower video','https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4','https://picsum.photos/320/180?random=1',1200,'nature,flowers'),
 (2,'Seaside','Sample seaside clip','https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4','https://picsum.photos/320/180?random=2',800,'sea,water,nature'),
 (3,'Time-lapse','Time lapse sample','https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4','https://picsum.photos/320/180?random=3',500,'timelapse,city')
]
c.executemany('INSERT INTO videos VALUES(?,?,?,?,?,?,?)',videos)
conn.commit()
conn.close()
print('seeded',p)