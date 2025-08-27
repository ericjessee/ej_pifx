#! /usr/bin/python3
#credit goes to brummer10 for RPC socket and control code
#https://gist.github.com/brummer10/1f18e2a4c3a51d9cda28736da3d44bb9

from time import sleep
from guitarix_presets import *
from guitarix_presets import _Getch
from lib_1_8tft import *
from jack_client import *
import binascii

def display_current_preset(sock, text_display):
    bank, preset = sock.get_current_preset()
    print(f'{bank}, {preset}')
    print_text(text_display, f"Bank: {bank}\nPreset:\n{preset}", 0, 0)

def process_midi(client, port):
    for offset, data in port.incoming_midi_events():
        print('{}: 0x{}'.format(client.last_frame_time + offset,
                                  binascii.hexlify(data).decode()))

def preset_loop(text_display):
    #start guitarix with rpc port at 7000
    gx = Guitarix()
    # open a socket at 7000
    sock = RpcSocket()
    # get pid of guitarix instance
    pid = int(check_output(["pidof","-s","guitarix"]))
    # get available banks
    sock.get_banks()
    next_bank = 0
    # load first available bank/preset
    sock.notify("setpreset", [sock.banks[next_bank], sock.presets[next_bank][0]])
    next_bank = next_bank + 1
    # print current bank/preset
    display_current_preset(sock, text_display)
    midi_client, midi_port = init_client()
    while sock:
        #sleep(1)
        #display_current_preset(sock, text_display)
        process_midi(midi_client, midi_port)
    #     # wait for input
    #     getch = _Getch()
    #     x = getch()
    #     if x == '\x1b[B':
    #         # load next preset from current bank
    #         sock.notify("set", ['engine.next_preset',1])
    #         display_current_preset(sock, text_display)
    #     elif x == '\x1b[A':
    #         # load previus preset from current bank
    #         sock.notify("set", ['engine.previus_preset',1])
    #         display_current_preset(sock, text_display)
    #     elif x == '\x1b[C':
    #         # load next bank with first preset
    #         if next_bank > len(sock.banks)-1:
    #             next_bank = 0
    #         sock.notify("setpreset", [sock.banks[next_bank], sock.presets[next_bank][0]])
    #         next_bank = next_bank + 1
    #         if next_bank > len(sock.banks)-1:
    #             next_bank = 0
    #         display_current_preset(sock, text_display)
    #     elif x == '\x1b[D':
    #         # load previus bank with first preset
    #         next_bank = next_bank - 2
    #         if next_bank < 0:
    #             next_bank = len(sock.banks)-1
    #         sock.notify("setpreset", [sock.banks[next_bank], sock.presets[next_bank][0]])
    #         next_bank = next_bank + 1
    #         if next_bank > len(sock.banks):
    #             next_bank = 0
    #         display_current_preset(sock, text_display)
    #     elif x == 'q' or x == '\x03':
    #         try:
    #             # quit guitarix
    #             os.kill(pid, signal.SIGINT)
    #             time.sleep(1)
    #         except OSError:
    #             print("guitarix died!")
    #         raise SystemExit

def init_viewport(text_display):
    print_text(text_display, "Preset: ", 0, 0)

def main():
    text_display = init_text_display()
    print_text(text_display, "ej guitarix box v0.0", 0, 60)
    preset_loop(text_display)

if __name__ == "__main__":
    main()