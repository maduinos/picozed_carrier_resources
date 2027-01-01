# 에이전트용 PC 작업 절차

[공통 지침](AGENTS.md) · [고객용 대화 예시](agent.md)

이 문서는 에이전트가 필요한 절차를 선택해 실행하기 위한 것이다. 고객에게 명령어 목록을 전달하지 않는다. 명령은 저장소 최상위 기준이다. 현재 클라이언트와 운영체제에 맞는 부분만 사용한다.

## 검사 결과 확인

- 사용자 제공 파일을 우선한다. 접근 가능한 검사 카드라면 해당 볼륨 루트의 PZ로 시작하는 5자리 번호 TXT만 확인한다. 실행 전후 파일 목록 차이 또는 화면 번호로 이번 로그를 식별한다. 빈 번호가 재사용될 수 있어 가장 큰 번호만으로 판단하지 않는다. 여러 카드나 보드가 섞이면 모호한 대상만 확인한다.
- RUN 번호, 14개 항목의 누락·중복, PASS와 FAIL·WARN·SKIP 수, DONE의 집계를 [판독 기준](results.md)과 대조한다. DONE이 없으면 미완료로 보고한다. START 다음에 결과가 없으면 해당 항목을 중단 후보로 표시한다.
- 이번 보드에서 연결한 장치와 실제 실패를 분리하되 원래 판정은 유지한다. CAN과 CANPC, GTX와 SMA는 각기 다른 경로다. USB와 ENET의 내부 결과만으로 PC 전송을 보증하지 않는다.
- 로그를 읽을 수 없으면 임의로 재부팅하지 않는다. 카드가 기판에 있을 경우 완료 신호 확인 후 전원을 끄고 리더기로 옮기는 물리 단계만 요청한다. 자료실에 없는 JTAG 스크립트나 임의의 메모리 주소를 사용하지 않는다.

## CANPC 시험

1. 별도 시험 버스와 대상 어댑터가 확정됐을 때 진행한다. [실습 배선](labs.md)에 따라 전원 분리 상태에서 J20 H/L/GND와 종단을 안내한다. PC에 WeAct USB2CANFD V1 가상 시리얼 장치가 하나인지 확인한다. 다른 장치의 포트를 열지 않는다.
2. 동작 중인 응답기가 있으면 재사용한다. Python 3에서 serial과 serial.tools.list_ports를 불러올 수 있는지 확인한다. 필요한 경우에만 해당 작업 폴더에 격리 환경을 만들고 pyserial을 설치한다. 기존 환경을 덮어쓰지 않는다.
3. 아래 예시는 Linux에서 의존성이 없을 때만 쓰는 절차다. 준비된 환경이라면 해당 인터프리터로 응답기만 실행한다.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install pyserial
.venv/bin/python -u tools/pc_can.py
```

4. 관리할 수 있는 세션에서 프로세스를 유지한다. READY 500 kbit/s를 확인한 뒤 보드 전원을 넣도록 안내한다. PC의 321 수신과 322 송신을 해당 실행의 CANPC PASS와 대조한다. PC 로그만 있으면 보드 수신은 미확인이다.
5. 보드 교체 중에는 응답기를 유지하고 매번 상태를 확인한다. 시험 종료 시 직접 시작한 프로세스만 정상 종료한다. 어댑터 연결 해제나 세션 종료로 응답기가 중단된 경우 다음 검사 전에 복구한다. 앱이 PC에 접근할 수 없으면 해당 제한을 밝힌다.

## AMD FPGA MCP 준비

핀 제약 및 프로젝트 분석에 사용한다. 단순 SD 판독과 CAN 시험에는 필요 없다.

1. 먼저 현재 세션 도구에서 get_server_info를 확인한다. 연결돼 있으면 버전과 doctor 결과를 확인하고 기존 구성을 유지한다. 도구가 보이지 않으면 실행 파일, 해당 클라이언트 등록 상태, Linux 또는 WSL 환경을 확인한다. 설정 전체나 비밀값을 출력하지 않는다.
2. 환경 구성이 요청 범위이고 설치가 필요하면 [공개 배포본](https://github.com/maduinos/amd-fpga-mcp-releases/releases/tag/v0.7.1)과 [설치 문서](https://github.com/maduinos/amd-fpga-mcp-releases#install)를 사용한다. Linux x86_64는 Python 3.12와 venv, Windows는 WSL2를 확인한다. 배포 파일과 SHA256SUMS를 받아 해당 파일의 체크섬이 일치할 때만 설치한다. AMD 도구, 버전, 라이선스는 임의로 바꾸지 않는다.
3. 설치기가 반환한 절대 경로를 MCP_BIN에 넣고 현재 클라이언트의 로컬 도움말과 등록 범위를 확인한다. 같은 이름이 있으면 기존 구성을 보존한다. 설정 변경이 허용된 경우에만 아래의 해당 명령 하나를 사용한다. Linux에서 실행하는 클라이언트 기준이다.

| 클라이언트 | 설치된 버전의 도움말 | stdio 서버 등록 예시 |
|---|---|---|
| Codex | `codex mcp add --help` | `codex mcp add amd-fpga -- "$MCP_BIN"` |
| Claude Code | `claude mcp add --help` | `claude mcp add --transport stdio --scope local amd-fpga -- "$MCP_BIN"` |
| AGY | `agy mcp add --help` | `agy mcp add --type stdio amd-fpga "$MCP_BIN"` |

Windows 호스트 클라이언트는 [WSL 실행 형식](https://github.com/maduinos/amd-fpga-mcp-releases#connect-your-mcp-client)에 맞게 wsl.exe로 서버를 호출한다. MCP 경로 인자는 서버에서 읽을 수 있는 Linux 경로여야 한다. 설정 등록과 현재 세션의 연결 성공을 구분한다. 재시작이 필요한 경우에만 해당 동작을 요청한다. MCP가 없어도 CSV와 프로필의 정적 비교는 진행한다.

## 보드 프로필과 핀 제약 검토

- profiles 폴더의 절대 경로를 extra_directory로 지정해 get_board_profiles를 호출한다. board_id는 picozed_7030_revc, family는 zynq7000, device_part는 xc7z030sbg485-1이다.
- get_board_design_inputs와 plan_board_constraints에도 같은 board_id와 extra_directory를 전달한다. output_file은 별도 작업 경로의 새 revc_preview.xdc로 지정한다. planned 상태와 content를 확인한다. 이 단계에서 파일을 쓰지 않는다.
- 사용자 프로젝트가 있으면 대상 폴더에만 find_projects와 get_project를 사용한다. HDL 최상위 이름, 방향, 중복 핀, VCCO 및 기존 제약을 먼저 비교한다. 아래는 LVCMOS33 기준 예제다.

| 스칼라 포트 | 패키지 핀 | 방향 | 참조 위치 |
|---|---|---|---|
| user_led0 | AA19 | out | D6 |
| spi0_sclk | AB21 | out | J9.2 |
| spi0_mosi | AB22 | out | J9.3 |
| spi0_miso | AB18 | in, PULLUP | J9.4 |
| spi0_ss | AB19 | out, PULLUP | J9.5 |
| can0_tx | T16 | out | U17.1 |
| can0_rx | AA20 | in | U17.4 |

필요한 포트만 사용한다. 이 프로필은 PS, DDR, 클럭, 타이밍, RPi HAT, GTX를 설정하지 않는다. PS MIO와 GTX에 GPIO 제약을 적용하지 않는다. 설계 검토, 파일 생성, 빌드, 하드웨어 검증을 각각 구분해 보고한다.
