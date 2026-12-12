# Created and owned by Shoukhin.
import json,re
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit:raise ValueError("invalid text")
    return x
import sqlite3
def run(d,db=":memory:"):
    c=sqlite3.connect(db,timeout=5);c.row_factory=sqlite3.Row
    try:
        c.execute("CREATE TABLE IF NOT EXISTS resource(id TEXT PRIMARY KEY,owner TEXT NOT NULL,epoch INTEGER NOT NULL,value TEXT)");c.commit();out=[]
        with c:
            c.execute("BEGIN IMMEDIATE")
            for x in rows(d["operations"],1000):
                a=x["action"]
                if a=="list":
                    r=c.execute("SELECT * FROM resource ORDER BY id LIMIT 1001").fetchall()
                    if len(r)>1000:raise ValueError("resource limit")
                    out.append({"resources":[dict(v) for v in r]});continue
                i=ident(x["resource"]);o=ident(x["owner"]);e=num(x["epoch"],1)
                old=c.execute("SELECT * FROM resource WHERE id=?",(i,)).fetchone()
                if a=="grant":
                    ok=old is None or e>old["epoch"]
                    if ok:c.execute("INSERT INTO resource(id,owner,epoch) VALUES(?,?,?) ON CONFLICT(id) DO UPDATE SET owner=excluded.owner,epoch=excluded.epoch",(i,o,e))
                    reason="granted" if ok else "non_increasing_epoch"
                elif a=="put":
                    v=text(x["value"],2000)
                    ok=old is not None and old["owner"]==o and old["epoch"]==e
                    if ok:c.execute("UPDATE resource SET value=? WHERE id=?",(v,i))
                    reason="accepted" if ok else "owner_or_epoch_mismatch"
                else:raise ValueError("unknown action")
                out.append({"resource":i,"accepted":ok,"reason":reason})
            if len(json.dumps(out))>1000000:raise ValueError("output limit")
        return {"results":out}
    finally:c.close()
