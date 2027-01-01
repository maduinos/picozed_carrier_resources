# 에이전트로 PicoZed 실습하기

[자료실](README.md) · [핀맵](hardware.md) · [에이전트 작업 안내](AGENTS.md)

처음에는 **보드를 연결하지 않아도 됩니다.** 이 안내서는 첫 실습에서 에이전트가 LED와 SPI, CAN 핀을 찾아 XDC 제약을 미리 보여주고, 두 번째 실습에서 실제 SD 로그를 읽는 과정까지 다룹니다.

## 1. AMD FPGA MCP 연결하기

1. GitHub의 Code → Download ZIP으로 이 자료실을 내려받아 압축을 풀고 에이전트에서 해당 폴더를 엽니다.
2. [maduinos AMD FPGA MCP 배포 페이지](https://github.com/maduinos/amd-fpga-mcp-releases/releases/tag/v0.7.1)에서 운영체제에 맞는 0.7.1 패키지와 SHA256SUMS를 받습니다. [설치 설명서](https://github.com/maduinos/amd-fpga-mcp-releases#install)에 따라 체크섬을 확인하고 설치합니다.
3. Linux에서는 Python 3.12와 venv를 사용합니다. Windows에서는 WSL2 안에 Linux 서버를 설치합니다. Windows의 USB/JTAG 전달은 별도 설정이 필요합니다.
4. 설치 마지막에 출력된 실행 파일의 **절대 경로**를 MCP 클라이언트에 등록하고 재시작합니다. stdio 방식이며 서버 이름은 `amd-fpga`로 두면 됩니다.

예를 들어 Linux에서 JSON 형식의 MCP 클라이언트는 아래처럼 등록합니다. 꺾쇠 부분을 설치 결과의 실제 경로로 바꾸세요. Windows는 [WSL 실행 예시](https://github.com/maduinos/amd-fpga-mcp-releases#connect-your-mcp-client)를 따르세요.

```json
{
  "mcpServers": {
    "amd-fpga": {
      "command": "<설치된 amd-fpga-mcp의 절대 경로>",
      "args": []
    }
  }
}
```

AMD FPGA MCP는 maduinos가 개발한 독립 도구입니다. Vivado와 Vitis, 라이선스는 별도로 준비합니다. 이 자료실에서 사용하는 프로필 조회와 XDC 미리보기는 실물 보드에 접근하지 않습니다.

## 2. 에이전트에게 환경과 보드 확인 요청하기

아래 문장을 그대로 입력하세요.

> 이 폴더의 AGENTS.md와 hardware.md를 읽어 줘. AMD FPGA MCP의 get_server_info와 doctor를 호출해서 서버 버전과 개발 도구 준비 상태를 구분해 알려 줘. profiles 폴더의 절대 경로를 extra_directory에 넣고 get_board_profiles를 호출해 picozed_7030_revc를 찾아 줘. 파일을 바꾸거나 하드웨어를 조작하지 마.

정상적으로 읽으면 보드 ID는 `picozed_7030_revc`, 제품군은 `zynq7000`, 대상 부품은 `xc7z030sbg485-1`입니다. 기본 제공 목록에 없다면 [프로필 파일](profiles/picozed_7030_revc.toml)이 있는 폴더를 지정했는지 확인하세요. WSL 서버에는 WSL에서 읽을 수 있는 경로를 전달합니다.

## 3. 핀 제약을 만들기 전에 검토하기

> get_board_design_inputs와 plan_board_constraints에 같은 board_id와 extra_directory를 사용해 줘. output_file은 작업 폴더 아래 새 파일 revc_preview.xdc의 절대 경로로 지정해. 생성 계획의 content를 pinout.csv와 비교하고, 일치하지 않는 핀이 있으면 알려 줘. 파일 쓰기와 빌드는 하지 마.

| 예제 포트 | FPGA 핀 | FPGA 기준 방향 | 보드에서 찾기 |
|---|---|---|---|
| user_led0 | AA19 | 출력 | D6, High에서 켜짐 |
| spi0_sclk | AB21 | 출력 | J9.2 |
| spi0_mosi | AB22 | 출력 | J9.3 |
| spi0_miso | AB18 | 입력 | J9.4 |
| spi0_ss | AB19 | 출력 | J9.5 |
| can0_tx | T16 | 출력 | U17.1 |
| can0_rx | AA20 | 입력 | U17.4 |

예상 결과는 `planned`와 7개 포트의 LVCMOS33 제약입니다. SPI MISO와 CS에는 풀업이 포함됩니다. 프로필의 user_led0은 단일 비트 포트입니다. 실제 설계가 벡터이거나 포트 이름이 다르면 먼저 대응표를 만드세요. 사용하지 않는 포트의 제약은 프로젝트에 적용하지 않습니다.

이 프로필에는 PS 초기화, DDR 설정, 클럭, GTX 또는 전체 타이밍 제약이 없습니다. J7과 J8의 MIO는 PS 설정에서 다룹니다. 이 단계로 비트스트림 생성이나 실물 검증이 완료되지는 않습니다.

## 4. 내 프로젝트와 비교하기

> 내가 지정한 Vivado 프로젝트 폴더만 find_projects로 검색하고 대상 프로젝트를 get_project로 읽어 줘. HDL 최상위 포트와 기존 XDC를 확인한 뒤 D6 LED 하나를 연결하려면 무엇을 바꿔야 하는지 표로 보여 줘. AA19 중복, 핀 방향, 뱅크 전압, 클럭 유무를 확인하고 변경 전에 멈춰 줘.

이 자료실에는 완성된 Vivado 프로젝트가 없습니다. 이 단계는 사용자가 프로젝트를 준비한 경우에 진행합니다. 실제 보드에 쓰기 전에는 대상 부품과 리비전, Vivado의 핀 및 타이밍 검사 결과를 확인하세요.

## 5. SD 카드의 검사 결과 읽기

[첫 부팅](start.md)을 마친 뒤 카드에서 원하는 TXT 하나를 PC로 복사해 에이전트에 첨부합니다. 카드가 없으면 [예시 로그](examples/run-00008.txt)로 연습합니다. 파일 읽기와 해석은 에이전트가 수행하며 MCP 장비 연결은 필요 없습니다.

> 첨부한 로그에서 실행 번호와 DONE을 확인하고 results.md의 14개 항목과 대조해 줘. 누락, FAIL, WARN, SKIP을 구분해 줘. UART 수신량, OLED 응답, CAN과 CANPC의 차이, SMA의 err와 inject를 설명해 줘. 먼저 배선으로 확인할 항목을 순서대로 제시하고 검사하지 않은 범위도 알려 줘.

예시 00008은 14개 통과입니다. SMA의 err=0은 정상 구간의 오류가 없다는 뜻이고 inject=4는 의도한 오류를 검출한 결과입니다. 이더넷과 USB의 PC 전송 속도는 이 로그에서 알 수 없습니다.

**검증 환경**　Linux에서 AMD FPGA MCP 0.7.1 공개 배포본의 stdio 연결, 서버 정보, 환경 진단, 사용자 프로필 조회, 보드 입력 조회, 7개 핀의 XDC 미리보기를 확인했습니다. SD 실측 로그는 PicoZed 단독 검사 펌웨어로 얻었습니다.
