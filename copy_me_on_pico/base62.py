import struct


class Base62:

    BASE62_ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    
    @staticmethod
    def bytes_to_base62(value: bytes) -> str:
        """Convert bytes to a Base62 string."""
        integer_value = int.from_bytes(value, "big")
        if integer_value == 0:
            return Base62.BASE62_ALPHABET[0]

        result = ""
        while integer_value:
            integer_value, remainder = divmod(integer_value, len(Base62.BASE62_ALPHABET))
            result = Base62.BASE62_ALPHABET[remainder] + result
        return result

    @staticmethod
    def base62_to_bytes(value: str) -> bytes:
        """Convert a Base62 string to bytes."""
        if not value:
            raise ValueError("Base62 value cannot be empty")

        integer_value = 0
        for character in value:
            digit = Base62.BASE62_ALPHABET.find(character)
            if digit < 0:
                raise ValueError("Invalid Base62 character: " + character)
            integer_value = integer_value * len(Base62.BASE62_ALPHABET) + digit
        return integer_value.to_bytes((integer_value.bit_length() + 7) // 8, "big")


    @staticmethod
    def test_base62_conversion():
        iid_value = struct.pack("<iiQ", 1, 2, 3)
        base62_value = Base62.bytes_to_base62(iid_value)
        decoded_bytes = Base62.base62_to_bytes(base62_value)
        print(f"Original bytes: {iid_value}")
        print(f"Base62 value: {base62_value}")
        print(f"Decoded bytes: {decoded_bytes}")