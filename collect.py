"""홍수알리미 공개 수위표의 관측 시각과 수신 지점 수를 확인합니다."""
import json
import math
import re
from datetime import datetime, timedelta, timezone
from http.cookiejar import CookieJar
from urllib.request import build_opener, HTTPCookieProcessor, HTTPRedirectHandler, Request
from urllib.parse import urlencode

KST = timezone(timedelta(hours=9))
FLOOD = 'https://m.flood.go.kr:9987'

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None

def fetch():
    client = build_opener(NoRedirect(),HTTPCookieProcessor(CookieJar()))
    with client.open(FLOOD+'/waterLevelList.do',timeout=35) as r:
        page = r.read(140000).decode()
    token = re.search(r'name="_csrf"\s+content="([a-z0-9-]{16,80})"',page,re.I)[1]
    now = datetime.now(KST)-timedelta(minutes=6)
    at = now.replace(minute=now.minute//10*10).strftime('%Y%m%d%H%M')
    params = dict(fcodvcd='ALL',bbsncd='ALL',sdnm='',obsnm='',ymdhm=at,choDiv=2)
    req = Request(FLOOD+'/data/getWaterLevelList.do',data=urlencode(params).encode(),headers={'X-CSRF-TOKEN':token})
    with client.open(req,timeout=24) as r:
        data = json.loads(r.read(2200000))
    if not isinstance(data,list) or len(data)>4000:
        raise ValueError('unexpected response')
    return at,data

def station(p):
    code, name, area = p['wlobscd'],p['obsnm'],p['fcodvcd']
    x,y = round(float(p['lon']),6),round(float(p['lat']),6)
    if not (re.fullmatch(r'[0-9]{7}',code) and 122<x<134 and 31<y<40 and name and area in ('01','02','03','04')):
        raise ValueError('station')
    return code,[area,x,y,name,p.get('rvnm') or '']

def validated(data):
    for p in data:
        try:
            code,info = station(p)
        except (KeyError,TypeError,ValueError):
            continue
        yield code,info,p


def collect():
    at,data=fetch()
    levels={}
    basins={}
    for code,info,row in validated(data):
        if row.get('ymdhm')!=at or code in levels:
            continue
        try:
            value=float(row.get('wl'))
        except (TypeError,ValueError):
            continue
        if math.isfinite(value) and -99<value<2000:
            levels[code]=value
            basins[info[0]]=basins.get(info[0],0)+1
    if len(basins)!=4 or min(basins.values())<50:
        raise ValueError('수위 자료가 충분하지 않습니다.')
    print('KST',at,'stations',len(levels),'basins',len(basins))
    return {'at':at,'levels':levels}


if __name__=='__main__':
    collect()
