class MacroTwoChar:
    def __init__(self, debug_print):
        self.debug_print = debug_print

    def process_value(self, char_value: str):
               
                if len(char_value) != 2:
                    print(f"Invalid two-character macro: {char_value}")
                    return
                char_left = char_value[0]
                char_right = char_value[1]

                # Use nested match statements to keep dispatch efficient and clear
                # on a resource-constrained microcontroller. This section is
                # customizable; suggest a better approach if you have one.
                # Dictionary seem fast but are slow in macro timing point of view.

                if char_left == "a":
                    print("Processing 'a' macro")
                    if char_right == "a":
                        print("Processing 'a' macro with left 'a'")
                    elif char_right == "b":
                        print("Processing 'b' macro with left 'a'")
                    else:
                        print(f"Unknown right character: {char_right}")
                elif char_left == "b":
                    print("Processing 'b' macro with left 'b'")
                elif char_left == "c":
                    print("Processing 'c' macro")
                elif char_left == "d":
                    print("Processing 'd' macro")
                elif char_left == "e":
                    print("Processing 'e' macro")
                elif char_left == "f":
                    print("Processing 'f' macro")
                elif char_left == "g":
                    print("Processing 'g' macro")
                elif char_left == "h":
                    print("Processing 'h' macro")
                elif char_left == "i":
                    print("Processing 'i' macro")
                elif char_left == "j":
                    print("Processing 'j' macro")
                elif char_left == "k":
                    print("Processing 'k' macro")
                elif char_left == "l":
                    print("Processing 'l' macro")
                elif char_left == "m":
                    print("Processing 'm' macro")
                elif char_left == "n":
                    print("Processing 'n' macro")
                elif char_left == "o":
                    print("Processing 'o' macro")
                elif char_left == "p":
                    print("Processing 'p' macro")
                elif char_left == "q":
                    print("Processing 'q' macro")
                elif char_left == "r":
                    print("Processing 'r' macro")
                elif char_left == "s":
                    print("Processing 's' macro")
                elif char_left == "t":
                    print("Processing 't' macro")
                elif char_left == "u":
                    print("Processing 'u' macro")
                elif char_left == "v":
                    print("Processing 'v' macro")
                elif char_left == "w":
                    print("Processing 'w' macro")
                elif char_left == "x":
                    print("Processing 'x' macro")
                elif char_left == "y":
                    print("Processing 'y' macro")
                elif char_left == "z":
                    print("Processing 'z' macro")
                else:
                    print(f"Unknown macro: {char_value}")
        
