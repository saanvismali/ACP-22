def reverseBits(num):
    bitsize = num.bit_length()
    reversed_num = 0
    for i in range(bitsize):
        last_bit = num & 1
        reversed_num = (reversed_num << 1) | last_bit
        num >>= 1
    return reversed_num

number = int(input("Enter a number: "))

new_number = reverseBits(number)