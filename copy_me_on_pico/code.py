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





m_bool_use_debug_print = False

print("I am here...")


from debug_print import DebugPrint
from macro_single_integer import MacroSingleInteger
from not_blocking_reading_uart_pin_4_5 import NotBlockingReadingUartPin45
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
from int_delayer import IndexValueIntegerTimeMillisecondsDelayer, IndexValueIntegerToDelayValue
from int_to_media_player import  IntegerActionToMediaPlayer
from integer_action_to_midi import IntegerActionToMidiNote
from integer_action_to_keyboard import IntegerActionToKeyboard
from integer_action_to_usb_hid_gamepad import IntegerActionToUsbHidGamepad
from integer_action_to_mouse import IntegerActionToMouse

from base62 import Base62





import time
import board
import busio
import pulseio
import analogio
import random
import struct
import digitalio
import usb_hid
import usb_midi
import adafruit_midi
import time
import ssl
import socketpool
import wifi
import adafruit_requests
import os
import ipaddress
import time
import board
import busio
from digitalio import DigitalInOut
from adafruit_esp32spi import adafruit_esp32spi
import displayio
import adafruit_displayio_ssd1306




# IMPORT FROM NEAR FILE
from hid_gamepad import Gamepad
from bluetooth_electronics_builder import BluetoothElectronicsBuilder
from push_byte_to_pin_for_uart import PushByteToPinForUART

# IMPORT FROM LIB ADAFRUIT

#from keyboard_layout_fr import KeyboardLayoutFR  # Import the French layout
from adafruit_hid.mouse import Mouse
from get_ntp_time import GetNtpUtcTimestampTimeAndDifference
from s2w_lib_connect_to_wifi import S2WLibConnectToWifi

from text_images_store_128x64 import TextImagesStore128x64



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
#int_xbox = PushByteToPinForUART(board.GP0, board.GP1) # TX0 RX1 to level shifter to Arduino Leonardo
int_midi = IntegerActionToMidiNote() # Start behaving as Integer to MIDI converter
int_keyboard = IntegerActionToKeyboard()
int_media_player = IntegerActionToMediaPlayer(debug_print)
int_gamepad = IntegerActionToUsbHidGamepad(debug_print)
int_delayer = IndexValueIntegerTimeMillisecondsDelayer(debug_print)
read_uart = NotBlockingReadingUartPin45(debug_print)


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
        
        



def process_bytes_received(data: bytes):
            # if m_bool_use_debug_print:
            #print("Received from", addr, "length:", len(data), ":", data)

            lenght_package = len(data)
            # if m_bool_use_ssd_1306_display and lenght_package == 1024:
            #     int_display.set_screen_to_pixels_with_1024_bytes(data)

            if lenght_package ==1:
                debug_print.print("Byte Macro.")
                macro_one_char.process_value(data.decode('utf-8'))
                
            elif lenght_package ==2:
                debug_print.print("Two Byte Macro.")
                macro_two_char.process_value(data.decode('utf-8'))
                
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


            ready_to_execute = int_delayer.check_for_integer_to_execute() 
            for item in ready_to_execute:
                debug_print.print(f"Ready to execute: Index:{item.m_index} Value:{item.m_integer} ScheduledTime:{item.m_when_to_execute}")
                relay_to_uart_or_interpret_value(item.m_index, item.m_integer)
                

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



leds_pin_found_bytes_pin = board.GP16
leds_pin_found_line_pin = board.GP18
leds_found_bytes_output = digitalio.DigitalInOut(leds_pin_found_bytes_pin)
leds_found_bytes_output.direction = digitalio.Direction.OUTPUT
leds_found_bytes_output.value = True

leds_found_line_output = digitalio.DigitalInOut(leds_pin_found_line_pin)
leds_found_line_output.direction = digitalio.Direction.OUTPUT
leds_found_line_output.value = True


led_pins = [board.GP8, board.GP9, board.GP10, board.GP11, board.GP12, board.GP13, board.GP14, board.GP15]
led_outputs = []
for led_pin in led_pins:
    led_output = digitalio.DigitalInOut(led_pin)
    led_output.direction = digitalio.Direction.OUTPUT
    led_output.value = True
    led_outputs.append(led_output)

if True: # Listen to incoming udp package on port 3615


    
    import asyncio

    async def listen_to_uart_blocking():
        print("Starting Uart listener...")
        while True:
            
            bytes_found, line_found = read_uart.pop_waiting_bytes_of_uart_and_look_for_lines()
            while read_uart.has_line_in_queue():
                line = read_uart.pop_line_from_queue()
                # print(f"L>|{line}")
                process_line_received(line)

            if bytes_found:
                leds_found_bytes_output.value = not leds_found_bytes_output.value 
            leds_found_line_output.value = line_found
            
            await asyncio.sleep(0.0001)
                        
 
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
        asyncio.create_task(listen_to_uart_blocking())
        while True:
            await asyncio.sleep(1) 

    asyncio.run(main())
 
is_it_still_working()


# # if False: # EXPERIMENT WITH BLUETOOTH ELECTRONICS 🏳️
# #     while True:
# #         #LABEL
# #         date = str(time.monotonic())
# #         text = be.create_text('p',"Hello"+date)
# #         hcttl.push_text_to_hc05(text)
# #         text = be.create_light_random_color('L')
# #         # SOUND
# #         hcttl.push_text_to_hc05(text)
# #         text =be.create_sound('S',random.randint(0,100))
# #         hcttl.push_text_to_hc05(text)
# #         text =be.create_gauge('D',random.randint(0,100))
# #         hcttl.push_text_to_hc05(text)
# #         # GAUGE
# #         text = be.create_gauge_orange(value=random.randint(0,100))
# #         hcttl.push_text_to_hc05(text)
# #         text = be.create_temperature(value=random.randint(0,100))
# #         hcttl.push_text_to_hc05(text)
# #         text = be.create_gauge_blue(value=random.randint(0,100))
# #         hcttl.push_text_to_hc05(text)

# #         # GRAPH
# #         time.sleep(1)
# #         text = be.create_graph_clear('H')
# #         hcttl.push_text_to_hc05(text)
# #         for i in range(10):
# #             text = be.create_graph_add('H',i,random.randint(0,100),i+1,random.randint(0,100))
# #             time.sleep(0.1)
# #             hcttl.push_text_to_hc05(text)
# #         time.sleep(1)


# # # Example of how to use midi in adafruit_midi.py
# # if False: # EXPERIMENT WITH MIDI 🏳️
# #     while True:
# #         value127= random.randint(30,100)
# #         velocity127= random.randint(40,127)
# #         midi.send(NoteOn(value127, velocity127))
# #         time.sleep(1)
# #         midi.send(NoteOff(value127, 0))
# #         time.sleep(1)

# # # Example of how to use the keyboard in adafruit_hid.keyboard.py
# # if False: # EXPERIMENT WITH KEYBOARD 🏳️
# #     time.sleep(3)
# #     for _ in range(2):
# #         keyboard.press(Keycode.LEFT_ARROW)
# #         keyboard.release(Keycode.LEFT_ARROW)
# #         time.sleep(1)
# #     time.sleep(3)
# #     keyboard.press(Keycode.A)
# #     keyboard.release(Keycode.A)
# #     keyboard.send(Keycode.B)  # Press and release 'A'
# #     keyboard.send(Keycode.SHIFT, Keycode.C)  # Press and release 'A' with SHIFT
# #     keyboard.send(Keycode.D, Keycode.E)  # Press and release 'A' then 'B'

# # Example of how to use the gamepad in hid_gamepad.py
# # if False: # EXPERIMENT WITH GAMEPAD 🏳️
# #     while True:
# #         gamepad.set_joystick_left_x_percent(random.randrange(-100,100)/100.0)
# #         gamepad.set_joystick_left_y_percent(random.randrange(-100,100)/100.0)
# #         gamepad.set_joystick_right_x_percent(random.randrange(-100,100)/100.0)
# #         gamepad.set_joystick_right_y_percent(random.randrange(-100,100)/100.0)
# #         gamepad.set_trigger_left_percent(random.randrange(0,100)/100.0)
# #         gamepad.set_trigger_right_percent(random.randrange(0,100)/100.0)
# #         button_index= random.randint(1,15)
# #         gamepad.press_buttons(button_index)
# #         time.sleep(1)
# #         gamepad.release_buttons(button_index)
# #         time.sleep(1)

# # Example of how to use the mouse in adafruit_hid.mouse.py
# # if False: # EXPERIMENT WITH MOUSE 🏳️
# #     for _ in range(10):
# #         mouse.move(x=10, y=10, wheel=0)
# #         mouse.press(Mouse.LEFT_BUTTON)
# #         mouse.release(Mouse.LEFT_BUTTON)

# # Example of how to use the consumer in adafruit_hid.consumer_control.py
# # if False: # EXPERIMENT WITH MEDIA 🏳️
# #     consumer.send(ConsumerControlCode.PLAY_PAUSE)  # Play/Pause media
# #     for _ in range(100):
# #         consumer.send(ConsumerControlCode.VOLUME_INCREMENT)
# #     consumer.send(ConsumerControlCode.VOLUME_INCREMENT)  # Increase volume
# #     consumer.send(ConsumerControlCode.VOLUME_DECREMENT)  # Decrease volume

# ############## PINS REMINDER ##############
# ## DIGITAL PIN ARE 0 OR 1
# ## Those are the pin that you can use for IO (Input/Output) communication
# # pins_id_digital = [
# #     board.GP2, board.GP3,  board.GP6,
# #     board.GP7, board.GP8, board.GP9, board.GP10, board.GP11,
# #     board.GP12, board.GP13, board.GP14, board.GP15, board.GP16,
# #     board.GP17, board.GP18, board.GP19, board.GP20, board.GP21,
# #     board.GP22
# # ]
# # ## ANALOG PIN ARE 0 TO 65535
# # ## Those are the pin that you can use for analog communication
# # pins_id_analog = [
# #    board.GP26, board.GP27, board.GP28
# # ]
# # ## UART PIN ARE RESERVED TO MAKE SERIAL COMMUNICATION
# # pins_id_UART=[
# #     board.GP0, board.GP1, # UART0
# #     board.GP4, board.GP5  # UART1
# # ]





# # ################# PIN DEFINITION #################
# # # To ease the learning curved, I prepared a joystick and trigger (potentiometer) with a button
# # pin_A27_XJoystick = analogio.AnalogIn(board.GP27)
# # pin_A26_YJoystick = analogio.AnalogIn(board.GP26)
# # pin_A28_ZJoystick = analogio.AnalogIn(board.GP28)
# # pin_D22_Button = digitalio.DigitalInOut(board.GP22)
# # pin_D22_Button.direction = digitalio.Direction.INPUT
# # pin_D22_Button.pull = digitalio.Pull.UP
# # pin_D21_3v3 = digitalio.DigitalInOut(board.GP21)
# # pin_D21_3v3.direction = digitalio.Direction.OUTPUT
# # pin_D21_3v3.value = True


# # if False:
# #     ## Read a pin in PULL UP
# #     ## Some button are better with a pull up, some with a pull down
# #     pin_GP17 = digitalio.DigitalInOut(board.GP17)
# #     pin_GP17.direction = digitalio.Direction.INPUT
# #     pin_GP17.pull = digitalio.Pull.UP
# #     bool_value = not pin_GP17.value
# #     print(f"Pin 17 PULL UP: {pin_GP17.value}")

# #     ## Read a pin in PULL DOWN
# #     pin_GP16 = digitalio.DigitalInOut(board.GP16)
# #     pin_GP16.direction = digitalio.Direction.INPUT
# #     pin_GP16.pull = digitalio.Pull.DOWN
# #     bool_value = pin_GP17.value
# #     print(f"Pin 16 PULL DOWN: {pin_GP17.value}")

# #     ## Write a pin as OUTPUT
# #     pin_GP15 = digitalio.DigitalInOut(board.GP15)
# #     pin_GP15.direction = digitalio.Direction.OUPUT
# #     pin_GP15.value = True
# #     print(f"Pin 15 OUTPUT: {pin_GP15.value}")




# # def uartToAction(c0, c1):
# #     """C0 is the first left character and C1 is the second right character"""
# #     timestamp_ms = int(time.monotonic() * 1000)
# #     if USE_PRINT_LOG:
# #         print("Timestamp in milliseconds:", timestamp_ms)
# #         print(f"C0:{c0} C1:{c1}")
# #     if c1 == '1':
# #         if c0 == 'A':
# #             print("Add Code")
# #         elif c0 == 'B':
# #             print("Add Code")
# #         elif c0 == 'C':
# #             print("Add Code")
# #         elif c0 == 'D':
# #             print("Add Code")
# #     elif c1== '2':
# #         if c0=='L':
# #             wow.push(1037)
# #         elif c0=='l':
# #             wow.push(2037)

# #         elif c0=='D':
# #             wow.push(1040)
# #         elif c0=='d':
# #             wow.push(2040)
# #         elif c0=='R':
# #             wow.push(1039)
# #         elif c0=='r':
# #             wow.push(2039)
# #         elif c0=='U':
# #             wow.push(1038)
# #         elif c0=='u':
# #             wow.push(2038)
# #         elif c0=='T':
# #             wow.push(1009)
# #         elif c0=='t':
# #             wow.push(2009)
# #         elif c0=='E':
# #             wow.push(1013)
# #         elif c0=='e':
# #             wow.push(2013)
# #         elif c0=='S':
# #             wow.push(1032)
# #         elif c0=='s':
# #             wow.push(2032)
# #         elif c0=='I':
# #             wow.push(1087)
# #         elif c0=='i':
# #             wow.push(2087)
# #         elif c0=='O':
# #             wow.push(1088)
# #         elif c0=='o':
# #             wow.push(2088)




# # ## Example of how to use the joystick and trigger in loop
# # use_learning_loop = False
# # if use_learning_loop:

# #     # Store the current and previous value to detect change
# #     # Joystick
# #     bool_is_joystick_left = False
# #     bool_is_joystick_right = False
# #     bool_is_joystick_up = False
# #     bool_is_joystick_down = False
# #     bool_is_joystick_left_previous = False
# #     bool_is_joystick_right_previous = False
# #     bool_is_joystick_up_previous = False
# #     bool_is_joystick_down_previous = False
# #     # Trigger
# #     bool_is_trigger_down = False
# #     bool_is_trigger_up = False
# #     bool_is_trigger_down_previous = False
# #     bool_is_trigger_up_previous = False
# #     # Button
# #     bool_is_button_down_previous = False
# #     bool_is_button_down= False

# #     # Joystick death zoner to detect left, right up, down are active
# #     int_joystick_death_zone = 0.8
# #     while True:

# #         # CHECK IF A UART HAVE SOME COMMAND FOR USE STORE ON TWO CHARS FROM HC05 OR TTL
# #         if hcttl.read_and_return_if_right_is_digit():
# #             # If the right char is a digit, it means that we received a command
# #             charOne, charTwo = hcttl.get_double_char()
# #             uartToAction(charOne, charTwo)

# #         # read and convert the value from the analog pin.
# #         bool_print_joystick=False
# #         joystick_x = pin_A27_XJoystick.value
# #         joystick_y = pin_A26_YJoystick.value
# #         joystick_x_127 = max(-127, min(127, int((joystick_x / 65535) * 254 - 127)))
# #         joystick_y_127 = max(-127, min(127, int((joystick_y / 65535) * 254 - 127)))
# #         joystick_y_percent = joystick_y_127 / 127.0
# #         joystick_x_percent = joystick_x_127 / 127.0
# #         trigger = pin_A28_ZJoystick.value
# #         trigger_min=0
# #         trigger_max=65535
# #         trigger_255 = max(0, min(255, int((trigger - trigger_min) / (trigger_max - trigger_min) * 255)))
# #         trigger_percent = trigger_255 / 255.0


# #         # Set the value of the joystick and trigger for debugging purpose
# #         gamepad.set_joystick_left_x_127(joystick_x_127)
# #         gamepad.set_joystick_left_y_127(joystick_y_127)
# #         gamepad.set_trigger_left_255(trigger_255)


# #         # Check from the analog value if the zone are reached
# #         bool_is_button_down = not pin_D22_Button.value
# #         if joystick_x_percent < -int_joystick_death_zone:
# #             bool_is_joystick_left = True
# #             bool_is_joystick_right = False
# #         elif joystick_x_percent > int_joystick_death_zone:
# #             bool_is_joystick_left = False
# #             bool_is_joystick_right = True
# #         else:
# #             bool_is_joystick_left = False
# #             bool_is_joystick_right = False

# #         if joystick_y_percent < -int_joystick_death_zone:
# #             bool_is_joystick_up = True
# #             bool_is_joystick_down = False
# #         elif joystick_y_percent > int_joystick_death_zone:
# #             bool_is_joystick_up = False
# #             bool_is_joystick_down = True
# #         else:
# #             bool_is_joystick_up = False
# #             bool_is_joystick_down = False


# #         if trigger_percent > 0.8:
# #             bool_is_trigger_up = True
# #         else:
# #             bool_is_trigger_up = False


# #         if trigger_percent <0.2:
# #             bool_is_trigger_down = True
# #         else:
# #             bool_is_trigger_down = False

# #         # Check for any changed of zone
# #         if bool_is_button_down != bool_is_button_down_previous:
# #             bool_is_button_down_previous = bool_is_button_down
# #             if bool_is_button_down:
# #                 print("Button Down Start")
# #                 wow.push(1032)
# #             else:
# #                 print("Button Down End")
# #                 wow.push(2032)
# #             bool_print_joystick=True

# #         if bool_is_joystick_left != bool_is_joystick_left_previous:
# #             bool_is_joystick_left_previous = bool_is_joystick_left
# #             if bool_is_joystick_left:
# #                 print("Joystick Left Start")
# #                 wow.push(1037)
# #             else:
# #                 print("Joystick Left End")
# #                 wow.push(2037)
# #             bool_print_joystick=True

# #         if bool_is_joystick_right != bool_is_joystick_right_previous:
# #             bool_is_joystick_right_previous = bool_is_joystick_right
# #             if bool_is_joystick_right:
# #                 print("Joystick Right Start")
# #                 wow.push(1039)
# #             else:
# #                 print("Joystick Right End")
# #                 wow.push(2039)
# #             bool_print_joystick=True

# #         if bool_is_joystick_up != bool_is_joystick_up_previous:
# #             bool_is_joystick_up_previous = bool_is_joystick_up
# #             if bool_is_joystick_up:
# #                 print("Joystick Up Start")
# #                 wow.push(1038)
# #             else:
# #                 print("Joystick Up End")
# #                 wow.push(2038)
# #             bool_print_joystick=True

# #         if bool_is_joystick_down != bool_is_joystick_down_previous:
# #             bool_is_joystick_down_previous = bool_is_joystick_down
# #             if bool_is_joystick_down:
# #                 print("Joystick Down Start")
# #                 wow.push(1040)
# #             else:
# #                 print("Joystick Down End")
# #                 wow.push(2040)
# #             bool_print_joystick=True


# #         if bool_is_trigger_down != bool_is_trigger_down_previous:
# #             bool_is_trigger_down_previous = bool_is_trigger_down
# #             if bool_is_trigger_down:
# #                 print("Trigger Down Start")
# #                 wow.push(1009)
# #             else:
# #                 print("Trigger Down End")
# #                 wow.push(2009)
# #             bool_print_joystick=True

# #         if bool_is_trigger_up != bool_is_trigger_up_previous:
# #             bool_is_trigger_up_previous = bool_is_trigger_up
# #             if bool_is_trigger_up:
# #                 print("Trigger Up Start")
# #                 wow.push(1032)
# #             else:
# #                 print("Trigger Up End")
# #                 wow.push(2032)
# #             bool_print_joystick=True


# #         if bool_print_joystick:
# #             print(f"Joystick x{joystick_x_127} y{joystick_y_127} / x{joystick_x} y{joystick_y}")
# #             print(f"Trigger {trigger_255}  / {trigger}")


# #         # Avoid excessive looping
# #         time.sleep(0.00001)







