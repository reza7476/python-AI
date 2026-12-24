from colorama import Fore, Back, Style


def display_menu():
    print(
        "\n 1- invoice of resturant"
        + "\n 2- convert second to minutes and hour"
        + "\n 3- determine MBI index "
        + "\n 4- oreder my list"
        + "\n 5- extract index from list"
        + "\n 6- question of list introduce"
        + "\n 7- find three largest and smallest indexex in the list"
        + "\n 8- display color code"
        + "\n 9- sort lists"
        + "\n 10- counter the number repeat in the list"
        + "\n 11- concatenate_sub_lists"
        + "\n 12- swap list elements"
        + "\n 14- create new sentence"
        + "\n 15- remove character"
        + "\n 16- remove word"
        + "\n 17- find number of  the 'the' in the sentence"
        + "\n 18- replace ',' with '.' and reverse"
        + "\n 19- say hello"
        + "\n 20- display a warning if the sentence is too long"
    )


def invove_resturant():
    food_menu_and_price = {"pizza": 50, "sandwitch": 35, "FrenchFries": 30, "soda": 5}

    number_of_pizza = int(input("how many pizza do you want: "))
    number_of_sandwitch = int(input("how many sandwitch do you want: "))
    number_of_FrenchFries = int(input("how many FrenchFrise do you want: "))
    number_of_soda = int(input("how many soad do you want: "))

    pizaa_price = number_of_pizza * food_menu_and_price.get("pizza")
    sandwitch_price = number_of_sandwitch * food_menu_and_price.get("sandwitch")
    frenchFries_price = number_of_FrenchFries * food_menu_and_price.get("FrenchFries")
    soda_price = number_of_soda * food_menu_and_price.get("soda")
    sum_of_invoce = pizaa_price + sandwitch_price + frenchFries_price + soda_price
    print(f"\nPlease pay {sum_of_invoce*10000} Toman")


def convert_Second_to_time():

    number = int(input("enter seconds: "))
    h = 0
    m = 0
    s = 0
    if number > 3600:
        hours = int(number / 3600)
        remind_hour = number % 3600
        h = int(hours)
    else:
        remind_hour = number

    if remind_hour >= 60:
        m = int(remind_hour / 60)
        remind_min = remind_hour % 60
        s = remind_min
    else:
        s = remind_hour
    print(Fore.GREEN + f"{h} hours, {m} minutes, {s} seconds" + Style.RESET_ALL)


def determin_BMI_index():

    weight = int(input("enter your weight in kg: "))
    height = int(input("enter your height in centemeters: "))
    bmi = int(weight / (height / 100) ** 2)
    print(bmi)


def order_my_list():
    my_list = [[2], [0], [1, 3], [0, 7], [9, 11], [13, 15, 17]]
    print(my_list)
    a = my_list[-1]
    a.sort(reverse=True)
    print(my_list)
    last_two = my_list[-2:]
    sum = last_two[0] + last_two[1]
    my_list.insert(0, sum)
    print(my_list)


def extract_index_from_list():
    list1 = ["a", "b", ["c", ["d", "e", ["f", "g"], "k"], "l"], "m", "n"]
    a = list1[-2:]
    display_Result(a)


def question():
    listw = [1 + 2, 6 * 5, 3]
    print(type(listw))


def find_three_largest_and_smalest_in_list():
    myList = [1, 8, 4, 10, 54, 2, 3, 65, 11, 411, 0, 585, -8, -44, 60]
    print(f"my list: {myList}")
    sortByLargest = sorted(myList, reverse=True)[0:3]
    display_Result(f"the Largest: {sortByLargest}")
    sortedBySmallest = sorted(myList)[0:3]
    display_Result(f"the Smallest: {sortedBySmallest}")


def display_color_code():
    color_code = {
        "LIME": "#00FF00",
        "BLUE": "#0000FF",
        "YELLOW": "#FFFF00",
        "CYAN": "#00FFFF",
        "MAGENTA": "#FF00FF",
        "GRAY": "#808080",
        "MAROON": "#800000",
        "GREEN": "#008000",
        "PURPLE": "#800080",
        "NAVY": "#000080",
    }

    color_name = input("Enter color name: ")
    c_code = color_code.get(color_name.upper())
    display_Result(c_code)


def sort_list():
    list1 = [9, 7, 5, 11, 3, 1]
    list2 = [2, 4, 0, 8, 6, 10]
    print(list1)
    print(list2)
    list1.sort()
    list2.sort()
    sorted_list = list1 + list2
    sorted_list.sort()
    display_Result(sorted_list)


def find_count_of_a_number_in_list():
    ref = [0, 1, 3, 5, 0, 3, 4, 5, 0, 8, 0, 3, 6, 0, 3, 1, 1, 0]

    b = int(input("enter a number"))
    counter = 0
    numbers = {}

    for i in range(len(b)):
        if b[i] in numbers:
            counter = numbers[b[i]]
        else:
            counter = 0

        for j in range(len(ref)):
            if int(b[i]) == ref[j]:
                counter = counter + 1
        numbers[b[i]] = counter
    display_Result(numbers)


def concatenate_sub_lists():
    list1 = [["a", "b"], ["b", "c", "d"], ["e", "f"]]
    list2 = [["p", "q"], ["p", "s", "t"], ["u", "v", "w"]]
    result = []
    for i in range(len(list1)):
        sub = list1[i] + list2[i]
        result.append(sub)
    display_Result(result)


def swap_list_elements():
    words = ["b", "c", "d", "p", "s", "t"]
    print(words)
    i = words.index("p")
    j = words.index("s")
    words[i], words[j] = words[j], words[i]
    display_Result(words)


def create_new_sentence():
    my_string = "the quick brown fox jumps over the lazy dog"
    first_three_characters = my_string[:3]
    last_three_characters = my_string[-3:]
    print(first_three_characters)
    print(last_three_characters)
    display_Result(f"{first_three_characters} {last_three_characters} is lazy")


def remove_characters_from_sentence():
    my_string = "the quick brown fox jumps over the lazy dog"
    input_value = int(input("\n enter the number of character want to remove\t"))
    print(my_string)
    result = my_string[:input_value] + my_string[input_value + 1 :]
    display_Result(result)


def exit_menu():
    print(Fore.GREEN + "Good By" + Style.RESET_ALL)
    quit


def display_Result(valus):
    print(Fore.GREEN + f"{valus}" + Style.RESET_ALL)


def Remove_word():
    input_value = int(input("enter index of word want to remove: "))

    my_string = "the quick brown fox jumps over the lazy dog"
    split = my_string.split()
    result = split[0:input_value] + split[input_value + 1 :]
    result = " ".join(result)
    print(f"strip {my_string.strip()}")
    display_Result(result)


def find_number_of_the_in_sentence():
    my_string = "the quick brown fox jumps over the lazy dog"
    value = my_string.split()
    counter = 0
    for i in range(len(value)):
        if value[i] == "the":
            counter = counter + 1
    display_Result(counter)


def replce_coma_with_dot():
    value = "32.056,23"
    print(value)
    b = list(value)
    i = b.index(",")
    j = b.index(".")
    b[i], b[j] = b[j], b[i]
    b = "".join(b)
    display_Result(b)


def say_hello():
    user=input("enter your name ")
    display_Result(f"hello {user}")


def check_sentence_lenth():
    sentence="the quick fox jumps over the lazy dog"
    print(sentence)
    if len(sentence)>6:
        display_Result("this sentence is too long")

a = True
while a:
    display_menu()
    input_menu = int(input("\nenter number of menu: "))

    match input_menu:
        case 0:
            exit_menu()
            break
        case 1:
            invove_resturant()
        case 2:
            convert_Second_to_time()
        case 3:
            determin_BMI_index()
        case 4:
            order_my_list()
        case 5:
            extract_index_from_list()
        case 6:
            question()
        case 7:
            find_three_largest_and_smalest_in_list()
        case 8:
            display_color_code()
        case 9:
            sort_list()
        case 10:
            find_count_of_a_number_in_list()
        case 11:
            concatenate_sub_lists()
        case 12:
            swap_list_elements()
        case 14:
            create_new_sentence()
        case 15:
            remove_characters_from_sentence()
        case 16:
            Remove_word()
        case 17:
            find_number_of_the_in_sentence()
        case 18:
            replce_coma_with_dot()
        case 19:
            say_hello()
        case 20:
            check_sentence_lenth()
        case _:

            a = False
