

class DebugPrint:
    def __init__(self, use_debug_print: bool):
        self.use_debug_print = use_debug_print

    def print(self, message: str):
        if self.use_debug_print:
            print(message)