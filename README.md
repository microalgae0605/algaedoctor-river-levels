# 우리 동네 환경 · 전국 하천 수위 연결 시험

[홍수알리미](https://m.flood.go.kr:9987/waterLevelList.do)에서 한강·낙동강·금강·영산강 관할의 수위를 한 번에 조회할 수 있는지 확인합니다. 한국 시각으로 최소 6분이 지난 가장 최근 10분 경계의 수위(m)를 요청합니다. 시각이 다르거나 지점과 위치가 빠진 자료는 제외하고 실제 0과 음수는 유지합니다.

## 실행 방법

저장소의 Actions에서 ‘전국 수위 연결 시험’을 선택한 다음 Run workflow에서 표준 실행기를 고릅니다. Python 3.10 이상에서 `python3 -X utf8 probe.py`로도 시험할 수 있습니다. 전국 조회만 시험하려면 `python3 -X utf8 collect.py`를 실행합니다.

- 전국 조회에서 4개 관할마다 50곳 이상 확인되면 연결 시험을 통과합니다. 서비스 전체 수신 범위는 관측소별 추가 대조가 필요합니다.
- 각 홍수통제소와 물정보포털의 별도 응답 건수는 진단용입니다. 금강은 관리 기관 한 곳, 물정보포털은 강천보만 조회합니다.
- 결과는 실행 기록에서 확인합니다. 원문과 방문 세션은 저장하지 않습니다. 예약 실행과 운영 사이트 전송은 꺼져 있습니다.

## 시험 기록

2026년 12월 28일 한국 시각 기준 [Linux](https://github.com/microalgae0605/algaedoctor-river-levels/actions/runs/52159457259)와 [Windows](https://github.com/microalgae0605/algaedoctor-river-levels/actions/runs/52159757942)에서 전국·한강·낙동강 조회가 시간 초과로 끝났습니다. [macOS](https://github.com/microalgae0605/algaedoctor-river-levels/actions/runs/52160194196)도 같은 결과였습니다. 세 환경 모두 금강과 영산강의 개별 조회는 응답했습니다. 한 번의 실행 결과만으로 기관의 접속 정책을 단정할 수 없습니다.

## 재난안전데이터 공유플랫폼 연결 확인

수동 실행 시 `safetydata`를 선택하면 [행정안전부 홍수통제소수위10분](https://www.data.go.kr/data/15153508/openapi.do)의 [제공기관](https://www.safetydata.go.kr/disaster-data/view?dataSn=7)에 연결합니다. 서비스키를 보내지 않고 인증이 필요하다는 응답과 과거 공개 샘플을 확인합니다. 이 시험의 성공은 실시간 자료 수신이나 전국 관측소 수를 보장하지 않습니다. 실행 입력에 인증키를 쓰지 마세요. 기존 홍수알리미와 관할별 조회 시험은 `river`를 선택합니다.
