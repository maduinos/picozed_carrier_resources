# PicoZed 7030 캐리어 보드 Rev.C

**maduinos 한국어 자료실**　·　PicoZed 7030 Industrial Rev.E　·　Carrier Rev.C v16

[![PicoZed 7030 SOM을 장착한 Rev.C 앞면과 주요 커넥터 위치](assets/board-front.png)](assets/board-front.png)

[앞면 확대](assets/board-front.png) · [뒷면 확대](assets/board-back.png) · [핀맵과 연결 방향](hardware.md)

## Codex · Claude Code · AGY로 시작하기

평소 사용하는 에이전트에 아래 한 문장을 보내면 됩니다.

> https://github.com/maduinos/picozed_carrier_resources 자료실을 작업 폴더에 준비하고 AGENTS.md를 따라 내 PicoZed 보드를 처음부터 검사해 줘. PC 쪽 준비와 결과 분석은 네가 맡고, 내가 손으로 할 일만 그때 알려 줘.

에이전트는 이미 준비된 환경과 장치를 먼저 확인합니다. 검사 카드로 처음 부팅할 때는 Vivado와 JTAG가 필요 없습니다. 핀 제약을 검토할 때는 **maduinos AMD FPGA MCP**를 사용합니다.

| 이런 상황이라면 | 에이전트에 이렇게 말하세요 |
|---|---|
| 보드가 아직 없어요 | “예시 로그와 핀맵으로 내가 이 보드에서 시험할 수 있는 기능을 보여 줘.” |
| SD 검사 카드가 있어요 | “점퍼 두 개로 UART와 SPI부터 확인해 줘.” |
| OLED에 CHECK가 떠요 | “이번 검사에서 뭘 확인해야 하는지 로그로 찾아 줘.” |
| USB2CANFD를 연결했어요 | “PC 응답기를 준비하고 CAN 왕복까지 확인해 줘.” |
| 고속 링크를 시험하고 싶어요 | “GTX 외부 루프백 배선을 알려 주고 내부 검사와 결과를 비교해 줘.” |
| FPGA 설계를 시작해요 | “AMD FPGA MCP로 내 프로젝트의 D6 LED 핀부터 검토해 줘.” |

[에이전트 대화 예시](agent.md) · [첫 부팅](start.md) · [외부 연결 실습](labs.md) · [검사 결과](results.md)

## 보드 한눈에 보기

![Rev.C 상면 안내도. 왼쪽 위에 GTX0 SMA 네 개, 오른쪽 중앙에 RPi HAT 40핀, 오른쪽 아래에 5V 전원이 있습니다.](assets/board.svg)

[상면 안내도 확대](assets/board.svg) · [보드 사양과 핀 방향](hardware.md) · [핀맵 CSV](pinout.csv) · [회로도 PDF](assets/picozed-carrier-revc.pdf)

| 기능 | 연결 위치와 검사 범위 |
|---|---|
| 전원과 부팅 | J1 DC 5 V 센터 양극, J6 microSD |
| UART · SPI | J7, J9 점퍼로 외부 데이터 경로 확인 |
| I2C | J8 SSD1306 128×64 OLED에 검사 결과 표시 |
| CAN | J20, J21과 WeAct USB2CANFD V1으로 Classic CAN 500 kbit/s 왕복 |
| GTX0 | J11–J14 SMA 1레인 · **MAX 6.6 Gbps**는 SOM GTX 정격 · SD 외부 루프백 실측 **2.5 Gbps** |
| 이더넷 · USB | J5 PHY 관리 통신과 MAC 내부 루프백, J4 USB PHY 제어 통신 |
| 확장 | J3 RPi HAT 40핀 GPIO, J15–J18 Pmod, J19 LVDS 12쌍. 별도 설계와 검증 필요 |

[실물 검사 00008](examples/run-00008.txt)에서는 14개 항목이 통과했습니다. UART는 256바이트가 모두 일치했고, GTX 외부 경로에서 PRBS-31 오류 0건과 8B/10B 정상 프레임 1,736,140개를 기록했습니다. [PC 전송 시험의 범위와 제한](results.md)도 확인할 수 있습니다.

**필요한 준비물**　실물 부팅에는 단독 검사 v1이 담긴 카드 또는 별도로 제공된 BOOT.BIN이 필요합니다. 이 자료실에는 부팅 이미지와 완성된 Vivado 프로젝트가 없습니다. 카드가 없어도 핀 검토와 예시 로그 분석은 가능합니다.

오프라인 설명서는 저장소의 `index.html`입니다. 에이전트용 자료는 [공통 작업 지침](AGENTS.md), [MCP 보드 프로필](profiles/picozed_7030_revc.toml), [CAN 응답기](tools/pc_can.py)에 있습니다.
