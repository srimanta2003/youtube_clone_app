const fs=require('fs')
const sqlite3=require('sqlite3').verbose()
const dbFile='database.db'
if(fs.existsSync(dbFile)) fs.unlinkSync(dbFile)
const db=new sqlite3.Database(dbFile)
const videos=[
  {id:1,title:'Flowers',description:'Sample flower video',url:'https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4',thumbnail:'https://picsum.photos/320/180?random=1',views:1200,tags:'nature,flowers'},
  {id:2,title:'Seaside',description:'Sample seaside clip',url:'https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4',thumbnail:'https://picsum.photos/320/180?random=2',views:800,tags:'sea,water,nature'},
  {id:3,title:'Time-lapse',description:'Time lapse sample',url:'https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4',thumbnail:'https://picsum.photos/320/180?random=3',views:500,tags:'timelapse,city'}
]
db.serialize(()=>{
  db.run('CREATE TABLE videos(id INTEGER PRIMARY KEY,title TEXT,description TEXT,url TEXT,thumbnail TEXT,views INTEGER,tags TEXT)')
  const stmt=db.prepare('INSERT INTO videos VALUES(?,?,?,?,?,?,?)')
  for(const v of videos) stmt.run(v.id,v.title,v.description,v.url,v.thumbnail,v.views,v.tags)
  stmt.finalize()
  db.each('SELECT id,title FROM videos',(err,row)=>{})
})
setTimeout(()=>db.close(),500)