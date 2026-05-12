#Basic Rome Numbers
rome_numbers_dic = {
    "I":1,
    "V":5,
    "X":10,
    "L":50,
    "C":100,
    "D":500,
    "M":1000
    }

rome_numbers_list = [i for i in rome_numbers_dic]

#Take the number from user by input
def input_number():
    q = input("Please enter a Roman numeral: ")
    length = len(q)
    print (f"Lenght of the number: {length} digit.")
    list_q = [i for i in q]
    print(list_q)
    return list_q, length

#Validation of the the number
def validation(q):
    rome_numbers_list = [i for i in rome_numbers_dic]
    def check_character():
        for i in q:
            if i not in rome_numbers_list:
                print ("!!! - Not valid Roman numeral - !!!")
                print ("!!! - character test not passed - !!!")
                message = "!!! - Not valid Roman numeral - !!!\n!!! - character test not passed - !!!"
                return False, message
        message = "Entered Number is valid"
        return True,message
    def check_repeat():
        for i in range(1,len(q)-1):
            current_element = rome_numbers_dic[q[i]]
            previous_element = rome_numbers_dic[q[i-1]]
            next_element = rome_numbers_dic[q[i+1]]
            if current_element == previous_element and next_element>current_element:
                print ("!!! - Two same numbers can not be minus a positive Numner - !!!")
                print ("!!! - repeat test not passed - !!!")
                message = "!!! - Two same numbers can not be minus a positive Numner - !!!\n!!! - repeat test not passed - !!!"
                return False, message
        if len(q) >= 4:
            for i in range(len(q)-3):
                first_element = q[i]
                second_element = q[i+1]
                third_element = q[i+2]
                fourth_element = q[i+3]
                if first_element == second_element == third_element == fourth_element:
                    print ("!!! - Four numbers can not repeat - !!!")
                    print ("!!! - repeat test not passed - !!!")
                    message = "!!! - Four numbers can not repeat - !!!\n!!! - repeat test not passed - !!!"
                    return False, message
        special_numbers = ["V","L","D"]
        for i in range(len(q)-1):
            first_element = q[i]
            second_element = q[i+1]
            if first_element in special_numbers and first_element == second_element:
                print ("!!! - Special numbers can not be repeat - !!!")
                print ("!!! - repeat test not passed - !!!")
                message = "!!! - Special numbers can not be repeat - !!!\n!!! - repeat test not passed - !!!"
                return False,message
        message = "Entered Number is valid"
        return True, message
    def check_level():
        for i in range(len(q)-1):
            current_element = rome_numbers_dic[q[i]]
            next_element = rome_numbers_dic[q[i+1]]
            current_element_sym = q[i]
            next_element_sym = q[i+1]
            if current_element >= next_element:
                pass
            else:
                if current_element_sym == "I" and next_element_sym not in ["V","X"]:
                    print ("!!! - Two high leveled can not minus - !!!")
                    print ("!!! - level check not passed - !!!")
                    message = "!!! - Two high leveled can not minus - !!!\n!!! - level check not passed - !!!"
                    return False,message
                elif current_element_sym == "X" and next_element_sym not in ["L","C"]:
                    print ("!!! - Two high leveled can not minus - !!!")
                    print ("!!! - level check not passed - !!!")
                    message = "!!! - Two high leveled can not minus - !!!\n!!! - level check not passed - !!!"
                    return False,message
                elif current_element_sym == "C" and next_element_sym not in ["D","M"]:
                    print ("!!! - Two high leveled can not minus - !!!")
                    print ("!!! - level check not passed - !!!")
                    message = "!!! - Two high leveled can not minus - !!!\n!!! - level check not passed - !!!"
                    return False,message
                elif current_element_sym in ["V","L","D"]:
                    print ("!!! - Two high leveled can not minus - !!!")
                    print ("!!! - level check not passed - !!!")
                    message = "!!! - Two high leveled can not minus - !!!\n!!! - level check not passed - !!!"
                    return False,message
                
        return True,"Entered Number is valid"

    result = check_character()
    if result[0]==False:
        message = result[1]
        return False,message
    result = check_repeat()
    if result[0]== False:
        message = result[1]
        return False,message
    result = check_level()
    if result[0]== False:
        message = result[1]
        return False,message
    if result[0] == True:
        return True,"Entered Number is valid"

# Value of the Rome Numbers
def value_number(q):
    try:
        value_number_list = []
        for i in q:
            value_number_list.append(rome_numbers_dic[i])
        return value_number_list
    except:
        print("Lütfen Gecerli bir Roma Rakami girin !!!")

def calculate(rome_number):
    result_list=[]
    for i in rome_number:
        result_list.append(rome_numbers_dic[i])
    for i in range(len(result_list)-1):
       current_element = result_list[i]
       next_element = result_list[i+1]
       if current_element > next_element:
           result_list[i] = current_element
       elif current_element == next_element:
            result_list[i] = current_element
       else:
           result_list[i] = -current_element
    return sum(result_list)