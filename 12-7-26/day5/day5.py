class car:
    def __init__(self, make, model, year, size):
        self.make = make
        self.model = model
        self.year = year
        self.size = size

    def __str__(self):
        return f"This is a {self.year} {self.make} {self.model}. It is a {self.size}"

if __name__ == "__main__":
    """
    print("today we will be talking about reading and writing files")
    # user_input = input("Some prompt")
    # my_file = open("day5\\starting questions.txt")
    # print(my_file.read())
    

    "r" # read the file, no writing allowed DEFAULT
    "w" # creates file if not exist and then places cursor at beginning and overwrites any data present in the file
    "a" # appends any writes to the end of the file, mainly used for logs
    "x" # tries to create the file, crashes if file already exists

    "t" # read file in text mode DEFAULT
    "b" # read file in byte mode
    """
    this_file = open("day5\\scratch.csv", "r")

    file_writer = ""
    for line in this_file:
        modified_line = line.strip()
        print(modified_line)
        modified_line = modified_line.replace(" ", ",")
        file_writer += modified_line + "\n"

    # file_writer = file_writer[:-1]
    this_file.close()

    with open("day5\\correct.csv", "w") as f:
        # f is the file while in this block
        f.write(file_writer)

    garage = []
    with open("day5\\correct.csv") as f:
        for index, line in enumerate(f):
            if index == 0:
                continue
            # garage.append(car(*line.strip().split(",")))
            proposed_car_parts = line.strip().split(",")
            print(proposed_car_parts)
            proposed_car = car(proposed_car_parts[0], proposed_car_parts[1], proposed_car_parts[2], proposed_car_parts[3])
            garage.append(proposed_car)
    print(garage)
    for this_car in garage:
        print(this_car)
    # at this point f is atuomatically closed