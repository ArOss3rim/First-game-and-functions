converter_start = input("Geben Sie NUR 'km' ein, um Kilometer in Meilen umzurechnen. "
                        "Ansonsten werden Meilen in Kilometer umgerechnet: ")

if converter_start == "km":

    kilometers = float(input("Kilometer: "))
    miles = 0.621371 * kilometers

    kilometers_str_conv = str(kilometers)
    miles_str_conv = str(miles)

    print(kilometers_str_conv + " Kilometer sind " + miles_str_conv + " Meilen.")

else:
    converter_start_float_conv = float(converter_start)
    miles2 = converter_start_float_conv
    kilometers2 = 1.60934 * miles2

    miles_str_conv2 = str(miles2)
    kilometers_str_conv2 = str(kilometers2)

    print(miles_str_conv2 + " Meilen sind " + kilometers_str_conv2 + " Kilometer.")
