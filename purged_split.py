"""Walk-forward splits for labeled intervals using integer timestamps in one common unit."""
from __future__ import annotations
import argparse
import json
from pathlib import Path


def integer(x, name):
    if isinstance(x,bool) or not isinstance(x,int): raise ValueError(f'{name} must be integer')
    return x


def split(samples: list[dict], windows: list[dict], gap: int = 0) -> list[dict]:
    integer(gap,'gap')
    if gap < 0: raise ValueError('gap cannot be negative')
    if not isinstance(samples,list) or not isinstance(windows,list): raise ValueError('samples and windows must be lists')
    seen=set()
    for s in samples:
        key=s['id']
        if not isinstance(key,str) or not key or key in seen: raise ValueError('sample IDs must be unique nonempty strings')
        seen.add(key)
        start=integer(s['start'],'start'); end=integer(s['label_end'],'label_end')
        if end < start: raise ValueError('label_end precedes start')
    previous_end=None
    out=[]
    for w in windows:
        start=integer(w['start'],'window start'); end=integer(w['end'],'window end')
        if start >= end: raise ValueError('window must be nonempty')
        if previous_end is not None and start < previous_end: raise ValueError('test windows overlap or are out of order')
        previous_end=end
        # The cutoff is exclusive: labels ending exactly at the gap boundary are purged.
        cutoff=start-gap
        train=sorted(s['id'] for s in samples if s['start'] < start and s['label_end'] < cutoff)
        purged=sorted(s['id'] for s in samples if s['start'] < start and s['label_end'] >= cutoff)
        test=sorted(s['id'] for s in samples if start <= s['start'] < end)
        out.append({'window':{'start':start,'end':end}, 'train':train,'test':test,'purged':purged})
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('file',type=Path); a=p.parse_args()
    data=json.loads(a.file.read_text(encoding='utf-8'))
    print(json.dumps(split(data['samples'],data['windows'],data.get('gap',0)),indent=2))

if __name__ == '__main__': main()
