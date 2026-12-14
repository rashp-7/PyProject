def main():
    #global Roman
    num = input("Enter a roman number which needs to be converted into number ").strip().upper()
    r_num = str(num)
    roman_char = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}

    total = 0
    prev_num = 0
    for x in reversed(r_num):
        value = roman_char[x]
        if value < prev_num:
            total = total - value
        else:
            total = total + value
        prev_num = value
    print("Number is ", total)


if __name__ == '__main__':
    main()
