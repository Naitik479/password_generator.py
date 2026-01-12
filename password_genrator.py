import random
import string


def gen_pass( numbers = True , special_character = True):

    len_pass = int(input("enter min length of password: "))
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation

    required_str = letters # since the password will alwways contain letters

    if numbers:
        required_str += digits

    if special_character:
        required_str += special
    

    demo_pass = random.sample(required_str , len_pass)
    random.shuffle(demo_pass)
    final_pass = ''.join(demo_pass)
    print(final_pass)



gen_pass(False,True)