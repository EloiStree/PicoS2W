

import random

from debug_print import DebugPrint
from hid_gamepad import Gamepad
import usb_hid


class IntegerActionToUsbHidGamepad:
    """
    A class to convert integer values to corresponding gamepad actions.
    """
    def __init__(self,p_debug_print:DebugPrint):
        self.debug_print = p_debug_print
        self.gamepad = Gamepad(usb_hid.devices)
        pass

    def int_to_gamepad(self, int_value: int):
        """
        Convert integer value to gamepad action.
        """


# 1800 | 2800 |  Button 0
# 1831 | 2831 |  Button 31
# 1840 | 2840 |  Axis 0 0
# 1841 | 2841 |  Axis 0 -1
# 1849 | 2849 |  Axis 0 1
# 1850 | 2850 |  Axis 1
# 1860 | 2860 |  Axis 2
# 1870 | 2870 |  Axis 3
# 1880 | 2880 |  Axis 4



        if int_value >= 1800 and int_value <= 1899 or int_value >= 2800 and int_value <= 2899:
            set_as_pressed = int_value>=1800 and int_value<=1899
            press_value = int_value % 100
            print(f"Press value: {press_value}, Set as pressed: {set_as_pressed}")
            if press_value < 32:
                if set_as_pressed:
                    self.gamepad.press_buttons(press_value+1)
                    #print(f"Pressed button {press_value}")
                else:
                    self.gamepad.release_buttons(press_value+1)
                    #print(f"Released button {press_value}")
            else:
                left_digit_axis_index = round(press_value / 10 % 10)-4
                right_digit_int = press_value % 10
                right_digit_value_percent = 0
                if right_digit_int == 0:
                    right_digit_value_percent = 0
                elif right_digit_int == 1:
                    right_digit_value_percent = -1
                elif right_digit_int == 2:
                    right_digit_value_percent = -0.75
                elif right_digit_int == 3:
                    right_digit_value_percent = -0.5
                elif right_digit_int == 4:
                    right_digit_value_percent = -0.25
                elif right_digit_int == 5:
                    right_digit_value_percent = 0
                elif right_digit_int == 6:
                    right_digit_value_percent = 0.25
                elif right_digit_int == 7:
                    right_digit_value_percent = 0.5
                elif right_digit_int == 8:
                    right_digit_value_percent = 0.75
                elif right_digit_int == 9:
                    right_digit_value_percent = 1
                    
                print(f"Axis index: {left_digit_axis_index}, Value percent: {right_digit_value_percent}")
                if left_digit_axis_index == 0:
                    self.gamepad.set_joystick_left_x_percent(right_digit_value_percent)
                elif left_digit_axis_index == 1:
                    self.gamepad.set_joystick_left_y_percent(right_digit_value_percent)
                elif left_digit_axis_index == 2:
                    self.gamepad.set_joystick_right_x_percent(right_digit_value_percent)
                elif left_digit_axis_index == 3:
                    self.gamepad.set_joystick_right_y_percent(right_digit_value_percent)
                elif left_digit_axis_index == 4:
                    self.gamepad.set_trigger_left_percent((right_digit_value_percent+1.0)/2.0)
                elif left_digit_axis_index == 5:
                    self.gamepad.set_trigger_right_percent((right_digit_value_percent+1.0)/2.0)
                
                




        # # NEED TO BE TESTED
        # # PRESS A BUTTON
        #         if int_value == 1300:
        #             self.press_button_a()
        #             self.gamepad._send()
        #             print("Pressed A button")
        #         elif int_value == 2300:
        #             self.release_button_a() 
        #             self.gamepad._send()
        #             print("Released A button")

        # # PRESS X BUTTON
        #         elif int_value == 1301:
        #             self.press_button_x()
        #             self.gamepad._send()
        #             print("Pressed X button")
        #         elif int_value == 2301:
        #             self.release_button_x()
        #             self.gamepad._send()
        #             print("Released X button")

        # # PRESS B BUTTON    
        #         elif int_value == 1302:
        #             self.press_button_b()
        #             self.gamepad._send()
        #         elif int_value == 2302:
        #             self.release_button_b() 
        #             self.gamepad._send()

        # # PRESS Y BUTTON
        #         elif int_value == 1303:
        #             self.press_button_y()
        #             self.gamepad._send()
        #         elif int_value == 2303:
        #             self.release_button_y()
        #             self.gamepad._send()

        # # SIDE BUTTONS LEFT
        #         elif int_value == 1304:
        #             self.press_side_button_left()
        #             self.gamepad._send()
        #         elif int_value == 2304:
        #             self.release_side_button_left()
        #             self.gamepad._send()

        # # SIDE BUTTONS RIGHT
        #         elif int_value == 1305:
        #             self.press_side_button_right()
        #             self.gamepad._send()
        #         elif int_value == 2305:
        #             self.release_side_button_right()
        #             self.gamepad._send()

        # # PRESS LEFT STICK
        #         elif int_value == 1306:
        #             self.press_left_stick()
        #             self.gamepad._send()
        #         elif int_value == 2306:
        #             self.release_left_stick()
        #             self.gamepad._send()

        # # PRESS RIGHT STICK
        #         elif int_value == 1307:
        #             self.press_right_stick()
        #             self.gamepad._send()
        #         elif int_value == 2307:
        #             self.release_right_stick()
        #             self.gamepad._send()
        # # MENU BUTTONS RIGHT
        #         elif int_value == 1308:
        #             self.press_menu_right()
        #             self.gamepad._send()
        #         elif int_value == 2308:
        #             self.release_menu_right()
        #             self.gamepad._send()
        # # MENU BUTTONS LEFT
        #         elif int_value == 1309:
        #             self.press_menu_left()
        #             self.gamepad._send()
        #         elif int_value == 2309:
        #             self.release_menu_left()
        #             self.gamepad._send()

        # # Random axis	1320	2320
        #         elif int_value == 1320:
        #             self.set_all_axis_to_random()
        #             self.gamepad._send()
        #         elif int_value == 2320:
        #             self.set_all_axis_to_neutral()
        #             self.gamepad._send()

## TO ADD LATER IF XBOX WORK
# Random input for all gamepads, no menu	1399	2399


# Release D-pad	1310	2310
# Press arrow north	1311	2311
# Press arrow northeast	1312	2312
# Press arrow east	1313	2313
# Press arrow southeast	1314	2314
# Press arrow south	1315	2315
# Press arrow southwest	1316	2316
# Press arrow west	1317	2317
# Press arrow northwest	1318	2318
# Press Xbox home button	1319	2319
# Start recording	1321	2321
# Set left stick to neutral (clockwise)	1330	2330
# Move left stick up	1331	2331
# Move left stick up-right	1332	2332
# Move left stick right	1333	2333
# Move left stick down-right	1334	2334
# Move left stick down	1335	2335
# Move left stick down-left	1336	2336
# Move left stick left	1337	2337
# Move left stick up-left	1338	2338
# Set right stick to neutral (clockwise)	1340	2340
# Move right stick up	1341	2341
# Move right stick up-right	1342	2342
# Move right stick right	1343	2343
# Move right stick down-right	1344	2344
# Move right stick down	1345	2345
# Move right stick down-left	1346	2346
# Move right stick left	1347	2347
# Move right stick up-left	1348	2348
# Set left stick horizontal to 1.0	1350	2350
# Set left stick horizontal to -1.0	1351	2351
# Set left stick vertical to 1.0	1352	2352
# Set left stick vertical to -1.0	1353	2353
# Set right stick horizontal to 1.0	1354	2354
# Set right stick horizontal to -1.0	1355	2355
# Set right stick vertical to 1.0	1356	2356
# Set right stick vertical to -1.0	1357	2357
# Set left trigger to 100%	1358	2358
# Set right trigger to 100%	1359	2359
# Set left stick horizontal to 0.75	1360	2360
# Set left stick horizontal to -0.75	1361	2361
# Set left stick vertical to 0.75	1362	2362
# Set left stick vertical to -0.75	1363	2363
# Set right stick horizontal to 0.75	1364	2364
# Set right stick horizontal to -0.75	1365	2365
# Set right stick vertical to 0.75	1366	2366
# Set right stick vertical to -0.75	1367	2367
# Set left trigger to 75%	1368	2368
# Set right trigger to 75%	1369	2369
# Set left stick horizontal to 0.5	1370	2370
# Set left stick horizontal to -0.5	1371	2371
# Set left stick vertical to 0.5	1372	2372
# Set left stick vertical to -0.5	1373	2373
# Set right stick horizontal to 0.5	1374	2374
# Set right stick horizontal to -0.5	1375	2375
# Set right stick vertical to 0.5	1376	2376
# Set right stick vertical to -0.5	1377	2377
# Set left trigger to 50%	1378	2378
# Set right trigger to 50%	1379	2379
# Set left stick horizontal to 0.25	1380	2380
# Set left stick horizontal to -0.25	1381	2381
# Set left stick vertical to 0.25	1382	2382
# Set left stick vertical to -0.25	1383	2383
# Set right stick horizontal to 0.25	1384	2384
# Set right stick horizontal to -0.25	1385	2385
# Set right stick vertical to 0.25	1386	2386
# Set right stick vertical to -0.25	1387	2387
# Set left trigger to 25%	1388	2388
# Set right trigger to 25%	1389	2389
# Release ALL Touch	1390	2390
# Release ALL Touch but menu	1391	2391
# Clear Timed Command	1398	2398
        # Add more mappings as needed


    # def set_all_axis_to_random(self):
    #     # Code to set all axes to random values
    #     self.gamepad.set_joystick_left_x_percent(random.randrange(-100,100)/100.0)
    #     self.gamepad.set_joystick_left_y_percent(random.randrange(-100,100)/100.0)
    #     self.gamepad.set_joystick_right_x_percent(random.randrange(-100,100)/100.0)
    #     self.gamepad.set_joystick_right_y_percent(random.randrange(-100,100)/100.0)
    #     self.gamepad.set_trigger_left_percent(random.randrange(0,100)/100.0)
    #     self.gamepad.set_trigger_right_percent(random.randrange(0,100)/100.0)

    # def set_all_axis_to_neutral(self):
    #     # Code to set all axes to neutral values
    #     self.gamepad.set_joystick_left_x_percent(0.0)
    #     self.gamepad.set_joystick_left_y_percent(0.0)
    #     self.gamepad.set_joystick_right_x_percent(0.0)
    #     self.gamepad.set_joystick_right_y_percent(0.0)
    #     self.gamepad.set_trigger_left_percent(0.0)
    #     self.gamepad.set_trigger_right_percent(0.0)





    # def press_menu_right(self):
    #     # Code to press the right menu button on the gamepad
    #     self.gamepad.press_buttons(7)

    # def release_menu_right(self):
    #     # Code to release the right menu button on the gamepad
    #     self.gamepad.release_buttons(7)

    # def press_menu_left(self):
    #     # Code to press the left menu button on the gamepad
    #     self.gamepad.press_buttons(8)

    # def release_menu_left(self):
    #     # Code to release the left menu button on the gamepad
    #     self.gamepad.release_buttons(8)




    # def press_left_stick(self):
    #     # Code to press the left stick button on the gamepad
    #     self.gamepad.press_buttons(9)

    # def release_left_stick(self):
    #     # Code to release the left stick button on the gamepad
    #     self.gamepad.release_buttons(9)

    # def press_right_stick(self):
    #     # Code to press the right stick button on the gamepad
    #     self.gamepad.press_buttons(10)

    # def release_right_stick(self):
    #     # Code to release the right stick button on the gamepad
    #     self.gamepad.release_buttons(10)




    # def press_button_a(self):
    #     # Code to press button A on the gamepad
    #     self.gamepad.press_buttons(1)

    # def release_button_a(self):
    #     # Code to release button A on the gamepad
    #     self.gamepad.release_buttons(1)


    # def press_button_b(self):
    #     # Code to press button B on the gamepad
    #     self.gamepad.press_buttons(2)

    # def release_button_b(self):
    #     # Code to release button B on the gamepad
    #     self.gamepad.release_buttons(2)

    # def press_button_x(self):
    #     # Code to press button X on the gamepad
    #     self.gamepad.press_buttons(3)

    # def release_button_x(self):
    #     # Code to release button X on the gamepad
    #     self.gamepad.release_buttons(3)

    # def press_button_y(self):
    #     # Code to press button Y on the gamepad
    #     self.gamepad.press_buttons(4)

    # def release_button_y(self):
    #     # Code to release button Y on the gamepad
    #     self.gamepad.release_buttons(4)

    # def press_side_button_left(self):
    #     # Code to press the left side button on the gamepad
    #     self.gamepad.press_buttons(5)

    # def release_side_button_left(self):
    #     # Code to release the left side button on the gamepad
    #     self.gamepad.release_buttons(5)

    # def press_side_button_right(self):
    #     # Code to press the right side button on the gamepad
    #     self.gamepad.press_buttons(6)

    # def release_side_button_right(self):
    #     # Code to release the right side button on the gamepad
    #     self.gamepad.release_buttons(6)


    #   gamepad.set_joystick_left_x_percent(random.randrange(-100,100)/100.0)
    #     gamepad.set_joystick_left_y_percent(random.randrange(-100,100)/100.0)
    #     gamepad.set_joystick_right_x_percent(random.randrange(-100,100)/100.0)
    #     gamepad.set_joystick_right_y_percent(random.randrange(-100,100)/100.0)
    #     gamepad.set_trigger_left_percent(random.randrange(0,100)/100.0)
    #     gamepad.set_trigger_right_percent(random.randrange(0,100)/100.0)
    #     button_index= random.randint(1,15)
    #     gamepad.press_buttons(button_index)
    #     time.sleep(1)
    #     gamepad.release_buttons(button_index)
    #     time.sleep(1)
  
    


