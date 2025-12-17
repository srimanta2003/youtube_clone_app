from flask import Flask,jsonify
from flask_cors import CORS
import sqlite3
app=Flask(__name__)
CORS(app)
DB='../../backend/database.db'

@app.route('/recommend/<int:vid>')
def recommend(vid):
    conn=sqlite3.connect(DB)
    c=conn.cursor()
    c.execute('SELECT tags FROM videos WHERE id=?',(vid,))
    row=c.fetchone()
    if not row:
        conn.close()
        return jsonify([])
    tags=row[0].split(',')
    c.execute('SELECT id,tags FROM videos')
    candidates=[]
    for r in c.fetchall():
        other_id,other_tags=r
        if other_id==vid:continue
        score=len(set(tags)&set(other_tags.split(',')))
        if score>0: candidates.append((score,other_id))
    candidates.sort(reverse=True)
    res=[x[1] for x in candidates][:5]
    conn.close()
    return jsonify(res)

if __name__=='__main__':
    app.run(port=5001)