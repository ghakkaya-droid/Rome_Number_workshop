import functions_Main_Data

print("="*60)
print("PROGRAM BASLADI")
print("="*60)


input_data = functions_Main_Data.input_number()

check_number=functions_Main_Data.validation(input_data[0])
if check_number[0] == False:
    exit()
else:
    print ("Entered Number is valid")

result = functions_Main_Data.calculate(input_data[0])
print (f"Sonuc =  {result}")
