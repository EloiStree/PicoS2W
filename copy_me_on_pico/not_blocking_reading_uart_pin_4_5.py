
import board
import busio



""" Allow to listen from on UART and write to another UART """    
class NotBlockingReadingUartPin45:

    def __init__( self, debug_print):
        self.debug_print = debug_print
        ################ UART DEFINITION ################
        # UART0 is used for TTL communication with your computer as Serial Port        
        self.uart0_ttl = busio.UART(board.GP4, board.GP5, baudrate=9600, bits=8, parity=None, stop=1)
        self.char_fixed_array_buffer = bytearray(2048)
        self.char_fixed_array_buffer_index = 0
        self.queue_of_lines_buffer = []

    def has_line_in_queue(self)->bool:
        return len(self.queue_of_lines_buffer) > 0

    def pop_line_from_queue(self)->str|None:
        if self.queue_of_lines_buffer:
            return self.queue_of_lines_buffer.pop(0)   
        return None


    def pop_waiting_bytes_of_uart_and_look_for_lines(self)->tuple[bool,bool]:
        self.pop_uart_waiting_bytes_to_array()
        found_bytes = len(self.char_fixed_array_buffer)>0
        self.bytes_array_to_lines_buffer()
        is_there_waiting_line = len(self.queue_of_lines_buffer) > 0
        return found_bytes, is_there_waiting_line

    def pop_uart_waiting_bytes_to_array(self):
        while self.uart0_ttl.in_waiting > 0:
            if self.char_fixed_array_buffer_index < len(self.char_fixed_array_buffer):
                self.char_fixed_array_buffer[self.char_fixed_array_buffer_index] = self.uart0_ttl.read(1)[0]
                self.char_fixed_array_buffer_index += 1

    def bytes_array_to_lines_buffer(self):
        line_start = 0  # Start of the next line in the buffer.
        last_newline = -1  # Position of the most recently found newline.

        # Find each complete line (a line ends with a newline byte).
        for position in range(self.char_fixed_array_buffer_index):  # Scan received bytes.
            if self.char_fixed_array_buffer[position] == ord('\n'):
                line = self.char_fixed_array_buffer[line_start:position]  # Extract a complete line.
                if line.endswith(b'\r'):
                    line = line[:-1]
                self.queue_of_lines_buffer.append(line.decode('utf-8').strip())  # Queue the line for later reading.
                line_start = position + 1
                last_newline = position

        # Keep any bytes after the last newline. They may be part of a line
        # that has not arrived completely yet.
        if last_newline >= 0:
            remaining_bytes = self.char_fixed_array_buffer_index - line_start
            # Move the incomplete trailing data to the start of the buffer.
            self.char_fixed_array_buffer[:remaining_bytes] = self.char_fixed_array_buffer[
                line_start:self.char_fixed_array_buffer_index
            ]
            self.char_fixed_array_buffer_index = remaining_bytes



        
    def push_text_to_uart(self, text:str, end_line=True):
        if end_line:
            self.uart0_ttl.write(bytes(text + "\n", "utf-8"))
        else:
            self.uart0_ttl.write(bytes(text, "utf-8"))


    def write(self, data):
        self.uart0_ttl.write(data)
            
    

