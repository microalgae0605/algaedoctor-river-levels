"""재난안전데이터 공유플랫폼 연결 시험. 서비스키와 운영 사이트 연결은 사용하지 않습니다."""
import csv
import io
import json
from urllib.request import Request, urlopen

host = 'https://www.safetydata.go.kr'
api = host + '/V2/api/DSSP-IF-00007?pageNo=1&numOfRows=1&returnType=json'
sample = Request(host+'/disaster-data/downloadData', data=b'{"dataSn":7}',
                 headers={'Content-Type': 'application/json'})


def test_gateway():
    with urlopen(api, timeout=25) as response:
        data = json.loads(response.read(8192))
    code = str(data['header']['resultCode'])
    if code not in ('30', '33'):
        raise ValueError('Unexpected response')
    print('Gateway reached, authentication required. Code', code, flush=True)


def test_sample():
    with urlopen(sample, timeout=25) as response:
        text = response.read(200000).decode('utf-8-sig')
    rows = list(csv.reader(io.StringIO(text)))
    if not {'WALE_OBSVTR_CD', 'WALE_DATA'}.issubset(rows[0]):
        raise ValueError('Unexpected sample')
    count = sum(1 for row in rows[1:] if row and row[0].isdigit())
    if not count:
        raise ValueError('No station codes')
    print('Historical sample rows', count, flush=True)


errors = 0
for test in (test_gateway, test_sample):
    try:
        test()
    except Exception as e:
        errors += 1
        print(test.__name__, type(e).__name__, getattr(e, 'code', ''), flush=True)
if errors:
    raise SystemExit('Connectivity check failed')
