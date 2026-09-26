#derived from the following sample
# gamepad16_boot.py -- this must be named "boot.py" on CIRCUITPY drive
# 19 Jul 2022 - @todbot / Tod Kurt
# Copies heavily from: https://github.com/adafruit/Adafruit_CircuitPython_HID/blob/main/examples/hid_gamepad.py
# and https://learn.adafruit.com/customizing-usb-devices-in-circuitpython/hid-devices#custom-hid-devices-3096614
# Use https://gamepadtest.com/ to see it work
#
# Note all '##' comments: the values in the GAMEPAD_REPORT_DESCRIPTOR must match the "gamepad" object

import usb_hid
import supervisor


# This is only one example of a gamepad descriptor, and may not suit your needs.
GAMEPAD_REPORT_DESCRIPTOR = bytes((
    0x05, 0x01,  # Usage Page (Generic Desktop Ctrls)
    0x09, 0x05,  # Usage (Game Pad)
    0xA1, 0x01,  # Collection (Application)
    0x85, 0x04,  #   Report ID (4)
    0x05, 0x09,  #   Usage Page (Button)
    0x19, 0x01,  #   Usage Minimum (Button 1)
    0x29, 0x20,  #   Usage Maximum (Button 16) ##WH changed to 32 buttons
    0x15, 0x00,  #   Logical Minimum (0)
    0x25, 0x01,  #   Logical Maximum (1)
    0x75, 0x01,  #   Report Size (1)
    0x95, 0x20,  #   Report Count (16)  ## 2 bytes  ##WH changed to 4 bytes
    0x81, 0x02,  #   Input (Data,Var,Abs,No Wrap,Linear,Preferred State,No Null Position)
    0xC0,        # End Collection      ## total 2 bytes
))

gamepad = usb_hid.Device(
    report_descriptor=GAMEPAD_REPORT_DESCRIPTOR,
    usage_page=0x01,           # Generic Desktop Control       ## Must match Usage Page above!
    usage=0x05,                # Gamepad                       ## Must match Usage above!
    report_ids=(4,),           # Descriptor uses report ID 4.  ## Must match Report ID above!
    in_report_lengths=(4,),    # This gamepad sends 2 bytes in its report. ## Must match number of bytes above! ##WH changed to 4 bytes
    out_report_lengths=(0,),   # It does not receive any reports.
)
usb_hid.set_interface_name('BuzzBox')
usb_hid.enable(
    (usb_hid.Device.KEYBOARD,
     usb_hid.Device.MOUSE,
     usb_hid.Device.CONSUMER_CONTROL,
     gamepad)
)


