# This file is derived from from ladyada
# SPDX-FileCopyrightText: 2021 ladyada for Adafruit Industries
# SPDX-License-Identifier: MIT

# You must add a gamepad HID device inside your boot.py file
# in order to use this example.
# See this Learn Guide for details:
# https://learn.adafruit.com/customizing-usb-devices-in-circuitpython/hid-devices#custom-hid-devices-3096614-9

import board

# import analogio
import usb_hid
import adafruit_hid
import struct
import time
from switches import Switch

gp = adafruit_hid.find_device(usb_hid.devices, usage_page=0x1, usage=0x05)
button_state = 0x00
# a switch takes a list of tuples
# format is (directx input number (-1), board gpio, and optionally a dx input number for an off position)
test_switches = [
    Switch([(0, board.GP2), (2, board.GP3)], 1),        #Gear
    Switch([(3, board.GP4), (5, board.GP5)], 4),        #Land Lights
    Switch([(6, board.GP6)]),                           #Gear Horn Silence
    Switch([(7, board.GP7), (9, board.GP8)], 8),        #Flaps
    Switch([(10, board.GP9)]),                          #Emergency Jettison
    Switch([(11, board.GP10), (13, board.GP11)], 12),   #Master Arm
    Switch([(14, board.GP12), (16, board.GP13)], 15),   #T1
    Switch([(17, board.GP14), (19, board.GP15)], 18),   #T2
    Switch([(20, board.GP16), (22, board.GP17)], 21),   #T3
]

# Equivalent of Arduino's map() function.
def range_map(x, in_min, in_max, out_min, out_max):
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def send_report():
    report = bytearray(4)  # must be same size as specified in HID Report Descriptor in boot.py
    # report_id = 4  ## must match what's in HID Report Descriptor in boot.py
    struct.pack_into("<I", report, 0, button_state)  # little endian, one 2-byte value
    print(["%02x" % x for x in report])
    gp.send_report(report)


def set_button(button, value):
    global button_state
    if value:
        button_state |= 1 << button
    else:
        button_state &= ~(1 << button)


def poll_switches(force=False):
    update = force
    for test_switch in test_switches:
        test_state = test_switch.scan(force)
        if test_state:
            update = True
            print(test_state)
            for state in test_state:
                print(state[0], state[1])
                set_button(state[0], state[1])
    if update:
        send_report()

#Since we only send deltas, for the first run we force a full report
poll_switches(True)

while True:
    poll_switches()
    time.sleep(0.025)
