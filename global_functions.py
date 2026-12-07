
from time import sleep

# region TYPEWRITER EFFECT

typewrite = True  # Variable to control the typewriter effect
type_delay = 0.05  # Time to sleep between each character
wait_time = 0.5  # Delay after the entire string is printed

def typewriter_print(string): # this function prints the string with a typewriter effect, with time between each character and a delay after the entire string is printed

    if not typewrite: # Print normally if the effect is turned off
        print(string)
        return
    else:
        for char in string: # Loop through each character in the string
            print(char, end="", flush=True) # Print the character without a newline and flush the output buffer to ensure immediate display
            sleep(type_delay) # the time to sleep between each character is controlled by the type_delay variable

    sleep(wait_time) # the time to sleep after the entire string is printed is controlled by the wait_time variable
    print()

# endregion

# region INPUT VALIDATION

def get_valid_str(prompt): # Keep asking until the user enters something other than spaces
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print("Please enter a value.")

def get_valid_int(prompt, min_value= 1, max_value= 100): # Check if the input is a valid integer within the specified range, default range is 1 to 100, but can be changed through arguments
    while True:
        try:
            value = int(input(prompt))
            if min_value <= value <= max_value:
                return value
            else:
                print(f"Please enter a number between {min_value} and {max_value}.\n")
        except ValueError:
            print("Invalid input. Please enter a valid integer.\n")

def get_valid_float(prompt, min_value= 0.01, max_value= 2.0): # check if the input is a valid float within the specified range, default range is 0.01 to 2.0, but can be changed through arguments
    while True:
        try:
            value = float(input(prompt))
            if min_value <= value <= max_value:
                return value
            else:
                print(f"Please enter a number between {min_value} and {max_value}.\n")
        except ValueError:
            print("Invalid input. Please enter a valid number.\n")

# endregion

# region TYPEWRITER SETTINGS

def set_typewriter_delay(delay):
    global type_delay
    type_delay = delay

def set_typewriter_wait(wait):
    global wait_time
    wait_time = wait

def set_typewriter_effect(enabled):
    global typewrite
    typewrite = enabled
    



# endregion
