def will_crash(a_num):
    """This function crashes when given 0 as input"""
    return 1/a_num

def calls_crash(this_num):
    return will_crash(this_num)
"""
divided_num = calls_crash(5)
print(divided_num)
"""