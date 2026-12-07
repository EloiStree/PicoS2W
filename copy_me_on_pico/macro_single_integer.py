class MacroSingleInteger:
    def __init__(self, debug_print):
        self.debug_print = debug_print

    def process_value(self,integer_value: int):

                ## if micro controller receives a single integer as text or as byte format.
                ## It means that you want to do a simple macro.
                ## Some are use by my standard the S2W on GitHub repository.
                ## https://github.com/EloiStree/S2W/
                ## But use your own here.

                ## The advantage to send a Base58 integer on the uart is that it always take 6 bytes.
                ## b: for the tag of base58 then the char. or just 564 1856
                ## Not that I use the concept of 1000 means press/on and 2000 means release/off.
                ## When using text with float and integer can quickly get out of hand.


                if integer_value == 0:
                    print("Processing integer 0")
                elif integer_value == 1:
                    print("Processing integer 1")
                elif integer_value == 2:
                    print("Processing integer 2")
                elif integer_value == 3:
                    print("Processing integer 3")
                elif integer_value == 4:
                    print("Processing integer 4")
                elif integer_value == 5:
                    print("Processing integer 5")
                elif integer_value == 6:
                    print("Processing integer 6")
                elif integer_value == 7:
                    print("Processing integer 7")
                elif integer_value == 8:
                    print("Processing integer 8")
                elif integer_value == 9:
                    print("Processing integer 9")
                else:
                    print(f"Unknown integer: {integer_value}")
        
