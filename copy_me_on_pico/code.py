# # SOURCE OF THE CODE https://github.com/EloiStree/PicoS2W
# # PREVIOUS CODE SOURCE: https://github.com/EloiStree/2024_11_31_ReadHardwareToIndexInteger/tree/main/RaspberryPiPicoW/HelloDefaultInputDUART
# # /*
# #  * ----------------------------------------------------------------------------
# #  * "PIZZA LICENSE":
# #  * https://github.com/EloiStree wrote this file.
# #  * As long as you retain this notice you
# #  * can do whatever you want with this stuff.
# #  * If you think my code made you win a day of work,
# #  * send me a good 🍺 or a 🍕 at
# #  *  - https://buymeacoffee.com/apintio
# #  *
# #  * May the code be with you.
# #  *
# #  * Updated version: https://github.com/EloiStree/License
# #  * ----------------------------------------------------------------------------
# #  */



## What is the goal of this code ?
"""
I just want to provide a way to simulate keyboard, mouse and gamepad inputs programmatically.
Using a integer standard to represent different input actions in aim to be the same what ever the software or hardware.

Put this code in your Pico W or Pico 2W then send integer commands to simulate input actions using UDP.
They are not password protection on this code.
Be careful when using it on a network.

My goal is to provide educative hardware to play games with code to learn coding principle.
It is going to create cheat and bots.

That is not my aim, I am a white hat coder.

Have fun learning!
"""

import os
from collections import deque
import wifi
import socketpool
import mdns
import asyncio
import supervisor

m_bool_use_debug_print = False

print("I am here...")


from debug_print import DebugPrint
from macro_single_integer import MacroSingleInteger
from relay_uart_received_to_other_devices import RelayUartReceivedToOtherDevices
debug_print = DebugPrint(m_bool_use_debug_print)


import sys
import random
import time

#from integer_action_to_ssd1306 import IntegerActionToSSD1306

def is_it_still_working()->None:
    ## Check that the code is running by printing a hello world with basic information on the device.
    debug_print.print("Hello...")
    time.sleep(5)
    debug_print.print("...Pico World")
    debug_print.print(f"sys.implementation: {sys.implementation}")
    debug_print.print(f"sys.version: {sys.version}")
    debug_print.print(f"sys.platform: {sys.platform}")
    '''
    Should look like this:
    sys.implementation: (name='circuitpython', version=(11, 0, 0, ''), _machine='Raspberry Pi Pico W with rp2040', _mpy=4870, _build='raspberry_pi_pico_w')
    sys.version: 3.4.0; CircuitPython 11.0.0-alpha.2 on 2026-10-21
    sys.platform: RP2040
    '''
    while True:
        debug_print.print(f"Looping... {random.randint(0, 100)}")
        time.sleep(1)
        pass

## UNCOMMENT WHEN YOU NEED TO CHECK IF YOU PICO STILL WORKS
# is_it_still_working()


from check_code_integer_action_to_mouse import CheckCodeIntegerActionToMouse
from integer_delayer import IndexValueIntegerTimeMillisecondsDelayer, IndexValueIntegerToDelayValue
from integer_action_to_media_player import  IntegerActionToMediaPlayer
from integer_action_to_midi import IntegerActionToMidiNote
from integer_action_to_keyboard import IntegerActionToKeyboard
from integer_action_to_usb_hid_gamepad import IntegerActionToUsbHidGamepad
from integer_action_to_mouse import IntegerActionToMouse
from base62 import Base62





import board
import digitalio
import struct




# IMPORT FROM NEAR FILE
from hid_gamepad import Gamepad
from bluetooth_electronics_builder import BluetoothElectronicsBuilder

# IMPORT FROM LIB ADAFRUIT

#from keyboard_layout_fr import KeyboardLayoutFR  # Import the French layout
from adafruit_hid.mouse import Mouse



# Do you want to use the print log ?
USE_PRINT_LOG = True

debug_print.print("🐿️🐿️")


int_mouse = IntegerActionToMouse()
check_mouse = CheckCodeIntegerActionToMouse(int_mouse)
## CHECK MOUSE MOVEMENT
# check_mouse.check_move_of_the_mouse()
## CHECK MOUSE CLICK
# check_mouse.check_click_of_the_mouse()






# 🐿️ If gamepad is not found in usb_hid.devices
# Just reboot the device in boot mode and comeback.
# mouse  = Mouse(usb_hid.devices)             # Start behaving as mouse
# gamepad =  Gamepad(usb_hid.devices)           # Start behaving as gamepad
# consumer = ConsumerControl(usb_hid.devices) # Start behaving as media control
# keyboard = Keyboard(usb_hid.devices)
# midi = adafruit_midi.MIDI(midi_in=usb_midi.ports[0], midi_out=usb_midi.ports[1], in_channel=0, out_channel=0)
# hcttl= HCTTL() # Start behaving as  HC05 (4 5) listener and TTL(0 1) sender

#be = BluetoothElectronicsBuilder()
int_uart_push = RelayUartReceivedToOtherDevices(debug_print,[board.GP6], 9600)
int_midi = IntegerActionToMidiNote() # Start behaving as Integer to MIDI converter
int_keyboard = IntegerActionToKeyboard()
int_media_player = IntegerActionToMediaPlayer(debug_print)
int_gamepad = IntegerActionToUsbHidGamepad(debug_print)
int_delayer = IndexValueIntegerTimeMillisecondsDelayer(debug_print)

try:
    from integer_action_to_ssd1306 import IntegerActionToSSD1306
    int_display = IntegerActionToSSD1306()
except Exception as error:
    print("SSD1306 display unavailable:", error)
    int_display = None

from display_at_start_and_wifi_connected import DisplayAtStartAndWifiConnected
display_status = DisplayAtStartAndWifiConnected(int_display)
display_status.show_start_image()



from macro_two_char import MacroTwoChar
from macro_one_char import MacroOneChar
from macro_single_integer import MacroSingleInteger

macro_one_char = MacroOneChar(debug_print)
macro_two_char = MacroTwoChar(debug_print)
macro_integer = MacroSingleInteger(debug_print) 

    
def relay_to_uart_or_interpret_value(int_index:int,int_value:int):

        # If tag is 17 or 18 then it is a gamepad xinput controller and need to be level shifted to a Arduino Leonardo
        # If tag is between 1300 and 1398 then it is a on off gamepad xinput controller
        # if it is not a xinput then deal with it.
        int_tag = int(int_value / 100000000 % 100)
        #if m_bool_use_debug_print:
        #    print(f"Tag:{int_tag} Index:{int_index} Value:{int_value} Timestamp:{ulong_date_timestamp_ntp}")    
        int_media_player.int_to_control(int_value)
        int_keyboard.int_to_keypress(int_value)
        int_mouse.int_to_mouse(int_value)
        int_gamepad.int_to_gamepad(int_value)
        int_midi.int_to_midi(int_value)


def process_ready_actions():
    for item in int_delayer.check_for_integer_to_execute():
        debug_print.print(f"Ready to execute: Index:{item.m_index} Value:{item.m_integer} ScheduledTime:{item.m_when_to_execute}")
        relay_to_uart_or_interpret_value(item.m_index, item.m_integer)
        macro_integer.process_value(item.m_integer)
        
        



def process_bytes_received(data: bytes):
            # if m_bool_use_debug_print:
            #print("Received from" "length:", len(data), ":", data)

            lenght_package = len(data)
            # if m_bool_use_ssd_1306_display and lenght_package == 1024:
            #     int_display.set_screen_to_pixels_with_1024_bytes(data)

            if lenght_package ==1:
                debug_print.print("Byte Macro.")
                macro_one_char.process_value(data.decode('utf-8'))
                
            elif lenght_package ==2:
                debug_print.print("Two Byte Macro.")
                macro_two_char.process_value(data.decode('utf-8'))

            elif lenght_package ==1024:
                #print("Received 1024-byte package for SSD1306 display")
                #debug_print.print("Send to SSD1306 screen on pin 4/5")
                if int_display is not None:
                    int_display.set_screen_to_pixels_with_1024_bytes(data)

            elif lenght_package ==4:
                # process a single integer value
                int_value = struct.unpack('<i', data)[0]
                if m_bool_use_debug_print:
                    debug_print.print(f"Unpacked Integer: {int_value}")
                int_delayer.append_integer_to_delay_as_milliseconds(0, int_value, 0)
                
            elif lenght_package ==8:
                # process a index value pair
                int_index, int_value = struct.unpack('<ii', data)
                if m_bool_use_debug_print:
                    debug_print.print(f"Unpacked Two Integers: {int_index}, {int_value}")
                int_delayer.append_integer_to_delay_as_milliseconds(int_index, int_value, 0)
                
            elif lenght_package ==12:
                # process and id 
                int_value, uint64 = struct.unpack('<iQ', data)
                if m_bool_use_debug_print:
                    debug_print.print(f"Unpacked Integer and Unsigned Long: {int_value}, {uint64}")
                int_delayer.append_integer_to_delay_as_milliseconds(0, int_value, uint64)
                
            elif lenght_package ==16:
                # process a iid (index, value, date)
                int_index, int_value, uint64 = struct.unpack('<iiQ', data)
                #print("Unpacked Two Integers and One Unsigned Long:", int_index, int_value, uint64)
                int_delayer.append_integer_to_delay_as_milliseconds(int_index, int_value, uint64)

                
            elif lenght_package %16==0:
                # Process a block of command as iid
                # This is a macro package with several IID
                #splite the array in several package of 16 bytes
                number_of_package = int(lenght_package / 16)
                if m_bool_use_debug_print:
                    debug_print.print(f"Macro package with number of package: {number_of_package}")
                time_now = int_delayer.get_local_timestamp_in_milliseconds()
                for i in range(number_of_package):
                    data_part = data[i*16:(i+1)*16]
                    int_index, int_value, ulong_date = struct.unpack('<iiQ', data_part)
                    int_delayer.append_integer_to_delay_as_milliseconds_from_time(int_index, int_value, time_now, ulong_date)

            else:
                debug_print.print(f"Invalid package length: {lenght_package}")


            if lenght_package<=16:
                int_uart_push.push_uart_data(data)

            process_ready_actions()
                

def process_line_as_integer(integer_value:int):
    int_delayer.append_integer_to_delay_as_milliseconds(0, integer_value, 0)

    pass

def process_line_as_one_char_macro(char_value:str):
    # Implement the processing of the one character macro here
    macro_one_char.process_value(char_value)
    pass

def process_line_as_double_char_macro(macro_value:str):
    macro_two_char.process_value(macro_value)



def process_line_as_base_62(line:str):
    try:
        decoded_bytes = Base62.base62_to_bytes(line)
        process_bytes_received(decoded_bytes)
    except ValueError as e:
        print(f"Invalid base 62 line: {line} Error: {e}")
    pass

def process_line_received(line:str):
    line = line.strip()
    line_size = len(line)
    print(f"Processing line of size {line_size}: {line}")
    try:
        integer_value = int(line.strip())
        process_line_as_integer(integer_value)
        return
    except ValueError:
        pass 

    if line_size == 0:
        return
    if line_size == 1:
        process_line_as_one_char_macro(line)
        return
    if line_size == 2:
        process_line_as_double_char_macro(line)
        return

    if line[0]=='b' and line[1]==':':
        process_line_as_base_62(line[2:])
        pass    

    if line_size < 16:
        int_uart_push.push_uart_data(line.encode('utf-8'))
        

leds_pin_found_bytes_pin = board.GP16
leds_pin_found_line_pin = board.GP18
leds_found_bytes_output = digitalio.DigitalInOut(leds_pin_found_bytes_pin)
leds_found_bytes_output.direction = digitalio.Direction.OUTPUT
leds_found_bytes_output.value = True

leds_found_line_output = digitalio.DigitalInOut(leds_pin_found_line_pin)
leds_found_line_output.direction = digitalio.Direction.OUTPUT
leds_found_line_output.value = True


led_pins = [ board.GP10, board.GP11, board.GP12, board.GP13, board.GP14, board.GP15]
led_outputs = []
for led_pin in led_pins:
    led_output = digitalio.DigitalInOut(led_pin)
    led_output.direction = digitalio.Direction.OUTPUT
    led_output.value = True
    led_outputs.append(led_output)

if True: # Listen to incoming udp package on port 3615


    UDP_PORT_BYTES = 3615
    UDP_PORT_TEXT = 3614

    print("Connecting to Wi-Fi:", os.getenv("WIFI_SSID"))
    while True:
        try:
            wifi.radio.connect(os.getenv("WIFI_SSID"), os.getenv("WIFI_PASSWORD"))
            break
        except ConnectionError as error:
            print("Wi-Fi connection failed, retrying in 5 seconds:", error)
            display_status.show_wifi_retry()
            time.sleep(5)
            if supervisor.runtime.run_reason == supervisor.RunReason.STARTUP:
                supervisor.reload()
    mdns_hostname = os.getenv("MDNS_HOSTNAME", "")
    if mdns_hostname:
        mdns_server = mdns.Server(wifi.radio)
        mdns_server.hostname = mdns_hostname
        print(f"mDNS: {mdns_hostname}.local")
    socket_pool = socketpool.SocketPool(wifi.radio)
    print(f"UDP bytes:{UDP_PORT_BYTES} text:{UDP_PORT_TEXT} on {wifi.radio.ipv4_address}")
    display_status.show_wifi_connected(
        os.getenv("WIFI_SSID"), wifi.radio.ipv4_address, mdns_hostname, UDP_PORT_BYTES, UDP_PORT_TEXT
    )

    def open_udp_socket(port):
        sock = socket_pool.socket(socket_pool.AF_INET, socket_pool.SOCK_DGRAM)
        sock.bind(("0.0.0.0", port))
        sock.setblocking(False)
        return sock

    udp_bytes_socket = open_udp_socket(UDP_PORT_BYTES)
    udp_text_socket = open_udp_socket(UDP_PORT_TEXT)
    udp_buffer = bytearray(1024)
    incoming_queue = deque((), 128)  # (is_text, data) in arrival order
    latest_screen_frame = None  # only the newest 1024-byte frame is worth drawing

    def read_udp(sock):
        # Returns the received datagram, or None when nothing is waiting.
        try:
            size, _addr = sock.recvfrom_into(udp_buffer)
        except OSError:
            return None
        return bytes(udp_buffer[:size])

    async def receive_udp():
        # Only drains sockets: the socket queue is tiny, so slow work must never run here.
        global latest_screen_frame
        print("Starting UDP receiver...")
        while True:
            while True:
                data = read_udp(udp_bytes_socket)
                if data is None:
                    break
                leds_found_bytes_output.value = not leds_found_bytes_output.value
                if len(data) == 1024:
                    latest_screen_frame = data
                else:
                    try:
                        incoming_queue.append((False, data))
                    except IndexError:
                        print("Incoming queue full, dropped bytes")
            while True:
                data = read_udp(udp_text_socket)
                if data is None:
                    break
                try:
                    incoming_queue.append((True, data))
                except IndexError:
                    print("Incoming queue full, dropped text")
            await asyncio.sleep(0)

    async def process_incoming():
        global latest_screen_frame
        print("Starting incoming processor...")
        while True:
            if incoming_queue:
                is_text, data = incoming_queue.popleft()
                try:
                    if is_text:
                        process_line_received(data.decode("utf-8"))
                    else:
                        process_bytes_received(data)
                except Exception as error:
                    print("Processing error:", error)
                await asyncio.sleep(0)
            elif latest_screen_frame is not None:
                frame = latest_screen_frame
                latest_screen_frame = None
                try:
                    process_bytes_received(frame)
                except Exception as error:
                    print("Screen error:", error)
                await asyncio.sleep(0)
            else:
                await asyncio.sleep(0.001)
                        
 
    async def check_for_executable():
        frame_count = 0
        print("Starting check_for_executable task...")
        while True:
            await asyncio.sleep(0.01)            
            to_execute = int_delayer.check_for_integer_to_execute()
            for item in to_execute:
                debug_print.print(f"Ready to execute: Index:{item.m_index} Value:{item.m_integer} ScheduledTime:{item.m_when_to_execute}")
                relay_to_uart_or_interpret_value(item.m_index, item.m_integer)
                macro_integer.process_value(item.m_integer)
                
            
            for led_index, led_output in enumerate(led_outputs):
                led_output.value = (frame_count % len(led_outputs)) == led_index
                #print(f"Frame count: {frame_count}")
            frame_count += 1        

                

    async def main():
        asyncio.create_task(check_for_executable())
        asyncio.create_task(receive_udp())
        asyncio.create_task(process_incoming())
        while True:
            await asyncio.sleep(1) 

    asyncio.run(main())
 
is_it_still_working()
