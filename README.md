# PicoZed 7030 캐리어 보드 Rev.C

**maduinos · 한국어 기술 자료실**　|　PicoZed 7030 Industrial Rev.E · 캐리어 Rev.C v16

PicoZed SOM을 장착하고 microSD로 부팅하면 UART부터 2.5 Gbps GTX까지 한 보드에서 시험할 수 있습니다. 단독 검사에는 Vivado와 JTAG가 필요하지 않습니다. FPGA 설계를 시작할 때는 AMD FPGA MCP와 함께 쓸 수 있는 보드 프로필을 제공합니다.

| 지금 하려는 일 | 먼저 열 자료 |
|---|---|
| 처음 전원을 넣고 싶습니다 | [준비물과 SD 부팅](start.md) |
| 커넥터와 부품 위치를 찾고 싶습니다 | [상면 안내도](assets/board.svg) · [사양과 핀 방향](hardware.md) · [핀 번호별 CSV](pinout.csv) |
| 신호가 어디로 연결되는지 알고 싶습니다 | [Rev.C 회로도 PDF](assets/picozed-carrier-revc.pdf) |
| 에이전트로 핀 제약을 검토하고 싶습니다 | [AMD FPGA MCP 실습](agent.md) · [보드 프로필](profiles/picozed_7030_revc.toml) |
| 외부 장치를 연결하고 싶습니다 | [UART·SPI·OLED·CAN·GTX 실습](labs.md) · [PC CAN 응답 프로그램](tools/pc_can.py) |
| 검사 화면에 CHECK가 표시됩니다 | [14개 항목 판독과 문제 해결](results.md) · [실제 통과 로그 발췌](examples/run-00008.txt) |

![상면 기준 안내도. 위쪽에 통신 단자와 microSD, 왼쪽에 GTX와 SOM, 오른쪽 아래에 5V 전원, 하단에 Pmod가 있습니다.](assets/board.svg)

*기판 위에서 본 위치 안내도입니다. 어두운 점은 표시된 헤더의 1번 핀입니다. 실제 연결 전에 기판의 핀 번호와 전압을 확인하세요.*

## 준비물에 따라 달라지는 검사 범위

| 준비물 | 할 수 있는 일 |
|---|---|
| PicoZed 7030 SOM, Rev.C 캐리어, 5 V 전원, 단독 검사 카드 | 부팅, 내부 전압과 온도 확인, 메모리와 주변장치 기본 점검 |
| 점퍼 캡 2개 | J7 UART와 J9 SPI 데이터가 핀을 거쳐 돌아오는지 확인 |
| 3.3 V SSD1306 OLED | J8로 128×64 화면에 검사 결과 표시 |
| WeAct USB2CANFD V1과 PC | J20에서 Classic CAN 500 kbit/s 요청·응답 확인 |
| GTX 실장 보드와 50 Ω SMA 케이블 2개 | GTX0 2.5 Gbps 외부 루프백과 오류 검출 |

**단독 검사 v1이 담긴 microSD 또는 해당 BOOT.BIN은 별도로 준비해야 합니다.** 주문 전 SOM, 검사 카드, 어댑터, 케이블의 포함 여부를 확인하세요. 이 자료실만으로도 보드 없이 [MCP 핀 제약 미리보기](agent.md)와 [로그 판독](results.md)을 실습할 수 있습니다.

## 실측 결과를 읽는 기준

검사 장비를 연결한 [실물 검사 00008](examples/run-00008.txt)에서 14개 항목이 통과했습니다. UART는 256바이트가 모두 일치했고, SMA 외부 루프백에서 PRBS-31 오류 0건, 정상 8B/10B 프레임 1,736,140개를 기록했습니다. 이 수치는 한 번의 시험 결과입니다.

- 이더넷은 PHY 관리 통신과 MAC 내부 루프백, USB는 PHY 제어 통신을 점검합니다. 실제 PC 전송 성능은 [별도 시험 결과와 제한](results.md)을 참고하세요.
- Pmod, 40핀 GPIO, LVDS는 확장용입니다. 14개 자동검사에 포함되지 않습니다.
- 다른 SOM이나 캐리어 리비전은 전원, 패키지 핀, 부팅 설정이 맞는지 먼저 확인하세요.

GitHub의 **Code → Download ZIP**으로 내려받고 압축을 풀어 `index.html`을 열면 인터넷 없이도 설명서와 핀맵을 볼 수 있습니다. 에이전트에는 저장소 최상위의 [AGENTS.md](AGENTS.md)를 먼저 읽어 달라고 요청하세요.
