
from collections import Counter

def run(data):
    rows=data["rows"]
    if not isinstance(rows,list) or len(rows)>100000:
        raise ValueError("rows")
    seen=set()
    slices={}
    for row in rows:
        key,bucket,label,guess=row["id"],row["slice"],row["label"],row["prediction"]
        if any(not isinstance(x,str) or not x for x in (key,bucket,guess)) or key in seen or label is not None and (not isinstance(label,str) or not label):
            raise ValueError("record")
        seen.add(key)
        counts=slices.setdefault(bucket,Counter())
        counts["total"]+=1
        if label is not None:
            counts["labeled"]+=1
            counts["correct"]+=guess==label
    return {"slices":[dict(slice=b,total=c["total"],labeled=c["labeled"],correct=c["correct"],
                           accuracy=c["correct"]/c["labeled"] if c["labeled"] else None)
                      for b,c in sorted(slices.items())]}
