import binascii

class EndianConverter:

    @staticmethod
    def hex_to_little_endian(hex_string):
        bytes_data = bytes.fromhex(hex_string)
        return int.from_bytes(bytes_data, byteorder='little')

    @staticmethod
    def hex_to_big_endian(hex_string):
        bytes_data = bytes.fromhex(hex_string)
        return int.from_bytes(bytes_data, byteorder='big')

    @staticmethod
    def little_endian_to_hex(number, length):
        bytes_data = number.to_bytes(length, byteorder='little')
        return bytes_data.hex()

    @staticmethod
    def big_endian_to_hex(number, length):
        bytes_data = number.to_bytes(length, byteorder='big')
        return bytes_data.hex()

if __name__ == "__main__":
    val_1 = "ff00000000000000000000000000000000000000000000000000000000000000"
    len_1 = 32
    le_1 = EndianConverter.hex_to_little_endian(val_1)
    be_1 = EndianConverter.hex_to_big_endian(val_1)
    print(f"Vector 1 LE: {le_1}")
    print(f"Vector 1 BE: {be_1}")

    val_2 = "aaaa000000000000000000000000000000000000000000000000000000000000"
    len_2 = 32
    le_2 = EndianConverter.hex_to_little_endian(val_2)
    be_2 = EndianConverter.hex_to_big_endian(val_2)
    print(f"Vector 2 LE: {le_2}")
    print(f"Vector 2 BE: {be_2}")

    val_3 = "FFFFFFFF"
    len_3 = 4
    le_3 = EndianConverter.hex_to_little_endian(val_3)
    be_3 = EndianConverter.hex_to_big_endian(val_3)
    print(f"Vector 3 LE: {le_3}")
    print(f"Vector 3 BE: {be_3}")

    val_4 = "F0" + "00" * 511
    len_4 = 512
    le_4 = EndianConverter.hex_to_little_endian(val_4)
    be_4 = EndianConverter.hex_to_big_endian(val_4)
    print(f"Vector 4 LE: {le_4}")