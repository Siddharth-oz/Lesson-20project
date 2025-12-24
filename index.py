def first_set_bit_position(number):
    position = 1

    while number > 0:
        if number & 1:
            return position
        number >>= 1
        position += 1

    return -1 


number = int(input("Enter number: "))
pos = first_set_bit_position(number)
print("Position of the first set bit:", pos)
