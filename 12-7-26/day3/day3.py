if __name__ == "__main__":
    """
    print("Today we will be talking about if statements and how to use them.")
    bool("") # this is a falsey value
    bool(" ") # this is a truthy value
    check_0 = "False"
    check_1 = None
    check_2 = ""
    check_3 = 0
    check_4 = []
    check_5 = False
    if bool(check_0):
        print("check_0 is true")
    if bool(check_1):
        print("check_1 is true")
    elif bool(check_2):
        print("check_1 is false, check_2 is true")
    elif bool(check_3):
        print("check_1 is false, check_2 is false, check_3 is true")
    elif bool(check_4):
        print("check_1 is false, check_2 is false, check_3 is false, check_4 is true")
    else:
        print("checks 1 through 4 were false")
    if bool(check_5):
        print("check_5 is true")
    else:
        print("check_5 is false")
    value0 = 10
    value1 = 20
    value2 = 0
    value3 = 30
    value4 = True
    value5 = None
    value6 = " hello"
    value7 = "World"
    if value0 > value1:
        print(f"value0 ({value0}) is greater than value1 ({value1})")
    if value0 < value4:
        print(f"value0 ({value0}) is less than value4 ({value4})")
    if value4 <= value0:
        print(f"value4 ({value4}) is less than or equal to value0 ({value0})")
    if value5 == None:
        print(f"value5 ({value5}) is equal to None")
    if value6 != "Hello":
        print(f"value6 ({value6}) is not equal to 'Hello'")
    if value7 < value6:
        print(f"value7 ({value7}) is less than value6 ({value6})")
    elif value7 > value6:
        print(f"value7 ({value7}) is greater than value6 ({value6})")
    elif value7 == value6:
        print(f"value7 ({value7}) is equal to value6 ({value6})")
    elif value7 != value6:
        print(f"value7 ({value7}) is not equal to value6 ({value6})")
    else:
        print(f"value7 ({value7}) is not comparable to value6 ({value6})")
    if value0 == value6:
        print(f"value0 ({value0}) is equal to value6 ({value6})")
    # weird ways to write if statements that are equivalent to the above if statements
    if value7 < value6:
        pass
    else:
        if value7 > value6:
            print(f"value7 ({value7}) is greater than value6 ({value6})")
    # on a single line
    if not value7 < value6 and value7 > value6:
        print(f"value7 ({value7}) is greater than value6 ({value6})")
    car_tires = 4
    accidents = 0
    miles_driven = 0
    proposed_speed = int(input("What speed do you want to drive at? "))
    while proposed_speed > 0:
        if proposed_speed > 100:
            accidents += 1
            car_tires -= 1 if car_tires else 0
            print(f"You lost a tire and are now at {car_tires} tire{"s" if car_tires != 1 else ""}")
        elif proposed_speed < 20 and car_tires < 4:
            print("You repaired a tire") if car_tires < 4 else ""
            car_tires += 1 if car_tires < 4 else 0
        miles_driven += proposed_speed
        print(f"You have driven {miles_driven} miles.")
        proposed_speed -= 10
    print_statement = "You drove " + str(miles_driven) if miles_driven else "You never drove any miles"
    print_statement += " at the end of your journey you had "
    print_statement += str(car_tires) + " tires," if car_tires else "how did you manage to have 0 tires?"
    print_statement += " and you got into "
    print_statement += str(accidents) + " accidents" if accidents else "no accidents, congratulations!"
    print(print_statement)
    """
    this = False
    that = False
    if this or that:
        print("Either this or that are true")
    else:
        print("Neither this or that are true")
    x = True
    y = False
    print(x or y and not x)
    print(((not x) and y) or x)