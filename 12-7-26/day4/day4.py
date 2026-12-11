if __name__ == "__main__":
    print("Today we will be talking about lists dicts and loops")
    a_list = [
        1,
        2,
        3,
        4,
        5,
        "apple",
        [1, "apple", 3],
        True,
        None,
        4.7
        ]
    a_list.append(7)
    print(a_list)
    for value in a_list:
        print(value)
    if "y" in "yes".upper():
        print("yes contains a 'y'")
    print(a_list[6][1][3])
    my_long_string = "What's a really long phrase that just comes up?"
    print(len(my_long_string))
    print(my_long_string[-10:40])
    my_zero_list = []
    for num0 in range(10):
        my_zero_list.append([])
        for num1 in range(10):
            my_zero_list[num0].append(0)
        # my_zero_list.append([0] * 10)
    my_zero_list[0][7] = 50
    popped_list = my_zero_list.pop()
    print(popped_list)
    print(len(my_zero_list))
    print(my_zero_list)
    my_tuple = ("apple", 7, [4, 5, 6], (4, 5, 6), True, None, 4.7)
    print(len(my_tuple))
    print(my_tuple)
    my_tuple[2][0] = 6
    print(my_tuple)
    my_set = {"something", "something", "apple", "banana", "orange"}
    print(my_set)
    my_set.add("apple")
    different_set = {"purple", "killer", "hungry"}
    my_set.update(different_set)
    my_set.remove("apple")
    print(my_set)
    if "apple" in my_set:
        print("my_set has apple")
    my_dict = {"key": "value", "key1": "value1", 7: 8, True: False, 7.4: 9}
    print(my_dict)
    # print(my_dict["key"])
    for key, value in my_dict.items():
        print(f"The key {key} has the value {value}")
        # print(my_dict[variable])
    my_dict["key7"] = "You found me!"
    # my_dict["key8"] = 22
    if my_dict.get("key8"):
        print(f"key8 has a value {my_dict["key8"]}")
    else:
        print("key8 has no value")
    print(my_dict["key7"])
    print(my_dict)
    # my_popped_value = my_dict.pop("key7")
    # print(my_popped_value)
    my_dict["key7"] = None
    print(my_dict)
    some_new_list = [10, 40, 22, 53, 26, 74, 83, 5, "apple", "banana", "orange"]
    for value in some_new_list:
        if value == 5:
            continue
        elif value == "banana":
            break
        print(value)
    print("We broke out of jail")