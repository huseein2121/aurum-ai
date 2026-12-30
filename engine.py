import os, json, urllib.request, urllib.parse, math

def analyze(rows):
    if len(rows)<60: raise ValueError('Insufficient candles')
    c=[float(r['close']) for r in rows]; h=[float(r['high']) for r in rows]; l=[float(r['low']) for r in rows]
    if not all(math.isfinite(x) and x>0 for x in c+h+l): raise ValueError('Invalid prices')
    fast=sum(c[-20:])/20; slow=sum(c[-50:])/50
    atr=sum(max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1])) for i in range(len(c)-14,len(c)))/14
    bull=c[-1]>max(h[-21:-1]); bear=c[-1]<min(l[-21:-1]); gap_up=l[-1]>h[-3]; gap_down=h[-1]<l[-3]
    side='BUY' if fast>slow and bull and gap_up else 'SELL' if fast<slow and bear and gap_down else 'WAIT'
    if atr<=0 or side=='WAIT': return {'side':'WAIT'}
    d=1 if side=='BUY' else -1; entry=c[-1]; risk=1.5*atr
    return {'side':side,'entry':entry,'stop':entry-d*risk,'targets':[entry+d*risk*i for i in (1,2,4)]}

def main():
    sample=[{'close':100+i*.1,'high':100+i*.1+.2,'low':100+i*.1-.2} for i in range(80)]
    assert analyze(sample)['side']=='WAIT'
    print('Synthetic analysis self-test passed')
    key=os.environ.get('API_KEY'); assert key, 'Missing API secret'
    for interval in ('1min','5min','15min','30min','1h'):
        try:
            query=urllib.parse.urlencode({'symbol':'XAU/USD','interval':interval,'outputsize':100,'apikey':key,'timezone':'UTC'})
            with urllib.request.urlopen('https://api.twelvedata.com/time_series?'+query,timeout=30) as r: data=json.load(r)
            rows=data.get('values',[])
            if len(rows)<61: raise ValueError('Insufficient data')
            result=analyze(sorted(rows,key=lambda x:x['datetime'])[:-1])
            # Public repository logs must not expose licensed data or derived signals.
            print(interval, ': analysis executed; output withheld pending license')
        except Exception:
            print(interval, ': unavailable or invalid data'); raise SystemExit(1) from None
if __name__=='__main__': main()
