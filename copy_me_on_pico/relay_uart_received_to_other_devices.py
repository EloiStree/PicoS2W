

import busio  # type: ignore  # noqa: F401  (CircuitPython module)
import board  # type: ignore  # noqa: F401  (CircuitPython module)


class RelayUartReceivedToOtherDevices:
    def __init__(self, p_debug_print, gpio_list, p_baudrate=9600):
        self.debug_print = p_debug_print
        self.pins_array = gpio_list
        self.uart_outputs = []
        for pin in self.pins_array:
            try:
                uart = busio.UART(tx=pin, rx=None, baudrate=p_baudrate)
            except Exception as e:
                self.debug_print.print("Error creating UART output for pin {}: {}".format(pin, e))
                uart = None
            self.uart_outputs.append(uart)

    def push_uart_data(self, data):
        """Push received UART data to all configured output pins without reading from the device."""
        for pin, uart in zip(self.pins_array, self.uart_outputs):
            if uart is None:
                continue
            try:
                uart.write(data)
            except Exception as e:
                self.debug_print.print("Error pushing UART data to pin {}: {}".format(pin, e))


    