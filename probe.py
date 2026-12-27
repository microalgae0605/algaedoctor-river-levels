"""기관별 공개 수위 조회의 응답 여부를 확인합니다. 원문은 기록하지 않습니다."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from urllib.request import urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError
import json
from collect import collect, KST

now = datetime.now(KST)-timedelta(minutes=6)
at = now.replace(minute=now.minute//10*10).strftime('%Y%m%d%H%M')
day = now.strftime('%Y-%m-%d')
requests = {
    '한강':('https://www.hrfco.go.kr/servlet/sumun/wlList.do?Type=basin&obscd=all&obsnm=&ymdhm='+at,None),
    '낙동강':('https://www.nakdongriver.go.kr/sumun/servlet/rthdlatLonList.do?check=wl&ymdhm='+at,None),
    '영산강':('https://www.yeongsanriver.go.kr/sumun/wlMapJson.do',None),
    '금강':('https://www.geumriver.go.kr/servlet/sumun.SumunServlet',
        dict(dataType='wlMainList',agccd='01',type='ALL',fbscd='',bbscd='',mbscd='',sdcd='',sggcd='',obsnm='',ymdhm=at)),
    'K-water':('https://www.water.or.kr/kor/realtime/sumun/ajaxProc.do',
        dict(mode='getRain',damCd='1007601',param1='C',rainJobGb='M',rainStartDate=day,rainEndDate=day))
}

def read(name):
    try:
        if name=='전국':
            collect()
            return True
        url,form=requests[name]
        with urlopen(url,data=urlencode(form).encode() if form else None,timeout=25) as r:
            data=json.loads(r.read(2500000))
        if isinstance(data,dict):
            data=data.get('list',[])
        print(name,'rows',len(data),flush=True)
        return bool(data)
    except HTTPError as e:
        print(name,'HTTP',e.code,flush=True)
    except Exception as e:
        print(name,type(e).__name__,type(getattr(e,'reason',None)).__name__,flush=True)
    return False

with ThreadPoolExecutor(6) as pool:
    ok=list(pool.map(read,['전국',*requests]))
if not ok[0]:
    raise SystemExit('전국 조회에 실패했습니다.')
