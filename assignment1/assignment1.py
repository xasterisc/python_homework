# -------
# Task 1: Hello
# -------

def hello():
    message = 'Hello!'
    return message

print(hello())

# -------
# Task 2: Greet with a Formatted String
# -------

def greet(name):
    return f"Hello, {name}!"

print(greet('Drew'))

# -------
# Task 3: Calculator
# -------

def calc(x, y, op='multiply'):
    try:
        match op :
            case 'multiply':
                return x * y
            case 'add':
                return x + y
            case 'subtract':
                return x - y
            case 'divide':
                return x / y
            case 'modulo':
                return x % y
            case 'int_divide':
                return x // y
            case 'power':
                return x ** y
            case _:
                return 'You need a valid operator'
    except TypeError:
        return "You can't multiply those values!"
    except ZeroDivisionError:
        return "You can't divide by 0!"

# -------
# Task 4: Data Type Conversion
# -------

def data_type_conversion(value, name):
    try:
        match name:
            case 'int':
                return int(value)
            case 'str':
                return str(value)
            case 'float':
                return float(value)
    except ValueError:
        return f"You can't convert {value} into a {name}."

    # map_types = {
    #     "int": int,
    #     "float": float,
    #     "str": str
    # }
    # type_conversion = map_types.get(name)

    # if type_conversion is None:
    #     return f"Unknown data type: {name}."

    # try:
    #     conversion = type_conversion(value)
    # except (ValueError):
    #     return f"You can't convert {value} into a {name}."
    # else:
    #     return conversion

# -------
# Task 5: Grading System, Using *args
# -------

def grade(*args):
    try:
        note = sum(args) / len(args)
    except (TypeError, ValueError):
        return "Invalid data was provided."
    else:
        if note >= 90:
            return "A"
        elif note >= 80:
            return "B"
        elif note >= 70:
            return "C"
        elif note >= 60:
            return "D"
        else:
            return "F"

# -------
# Task 6: Use a For Loop with a Range
# -------

def repeat(string, count):
    new_string = ""
    for i in range(count):
        new_string += string
    return new_string

# -------
# Task 7: Student Scores, Using **kwargs
# -------

def student_scores(position, **kwargs):
    student = {"name": '', "score": 0}
    for name, score in kwargs.items():
        if score > student["score"]:
            student["score"] = score
            student["name"] = name

    match position:
        case "best":
            return student["name"]
        case "mean":
            return sum(kwargs.values())/len(kwargs.keys())

# -------
# Task 8: Titleize, with String and List Operations
# -------

def titleize(string):
    little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]
    new_string = string.split()
    new_string[0] = new_string[0].capitalize()
    new_string[-1] = new_string[-1].capitalize()

    for i, word in enumerate(new_string):
        if any(little_word == word for little_word in little_words):
            continue
        new_string[i] = word.capitalize()

    return " ".join(new_string)

# -------
# Task 9: Hangman, with more String Operations
# -------

def hangman(secret, guess):
    secret_list = list(secret)
    for i, letter in enumerate(secret_list):
        if letter in guess:
            continue
        secret_list[i] = "_"
    return "".join(secret_list)

# -------
# Task 10: Pig Latin, Another String Manipulation Exercise
# -------

def pig_latin(sentence):
    sentence_array = sentence.split()
    for i, item in enumerate(sentence_array):
        for index, letter in enumerate(item):
            if letter in "aeiou":
                if letter == "u" and item[index-1] == "q":
                    sentence_array[i] = item[index+1:] + item[:index+1] + "ay"
                    break
                sentence_array[i] = item[index:] + item[:index] + "ay"
                break
    return " ".join(sentence_array)
