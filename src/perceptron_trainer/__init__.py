from __future__ import annotations

def solve(X,y,epochs=10,rate=1):
    if not X or len(X)!=len(y) or any(v not in (-1,1) for v in y): raise ValueError("invalid labeled data")
    w=[0.0]*len(X[0]); b=0.0
    for _ in range(epochs):
        for row,label in zip(X,y):
            if len(row)!=len(w): raise ValueError("dimension mismatch")
            if label*(sum(a*c for a,c in zip(w,row))+b)<=0: w=[a+rate*label*c for a,c in zip(w,row)]; b+=rate*label
    return w,b
