"""WeAct USB2CANFD V1 responder for the RevC single-board SD test."""
import argparse
import time
import serial
from serial.tools.list_ports import comports

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--seconds',type=int,default=0,help='0 waits across board changes')
    args=ap.parse_args()
    ports=[p.device for p in comports() if (p.vid,p.pid)==(0x0483,0x5740) and 'USB2CAN' in (p.product or '')]
    if len(ports)!=1:
        raise SystemExit('Expected one WeAct USB2CAN serial port')
    with serial.Serial(ports[0],115200,timeout=.3,write_timeout=1,exclusive=True) as s:
        try:
            s.reset_input_buffer()
            for cmd in (b'C',b'S6',b'M0',b'A0',b'O'):
                s.write(cmd+b'\r')
                if s.read(1)!=b'\r': raise SystemExit('CAN setup failed')
            print('READY 500 kbit/s',flush=True)
            end=time.monotonic()+args.seconds
            while not args.seconds or time.monotonic()<end:
                if s.read_until(b'\r',64).strip().upper()==b'T3218FF005AA578563412':
                    s.write(b't322800FFA55A21436587\r')
                    print('321 received, 322 sent',flush=True)
        except KeyboardInterrupt:
            pass
        finally:
            s.write(b'C\r')
if __name__=='__main__':
    main()
