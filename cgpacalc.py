print('Hello, welcome to my GPA calculator.')

def cgpa_calc():
    try:
        number_of_courses = int(input('\nHow many courses do you offer?\nReply here with a number: '))
    except ValueError:
        return '\nPlease follow set instructions and enter a number.'

    if number_of_courses <= 0 or number_of_courses > 25:
        return f'You are only allowed to input between 1 and 25 as your total courses offered.'

    try:
        number_of_units = int(input('\nWhat is the total credit of the courses you offer? Please confirm that. \nReply here with an integer: '))
    except ValueError:
        return '\nPlease follow set instructions and enter a number.'

    if number_of_units <= 0 or number_of_units > 50:
        return f'Your total credit must be between 1 and 50'

    wgpa, score, gpa, degree = 0, 0, 0, 0
    total_credit = 0

    for item in range(number_of_courses):
        print(f'\n{item+1}) In the following input boxes, please enter your course title, it\'s respective unit, and then your score in the course out of 100:')

        course_code = input('What course do you offer? {e.g. CS50}\n')
        if not course_code.strip():
            return "Course code cannot be empty."
        if not course_code[0].isalpha():
            return "Your course code is invalid, it must start with a letter."

        try:
            course_credit = int(input('What is the course credit? \n'))
        except ValueError:
            return f'\nThis is not a number!\n'

        try:
            course_score = float(input('What was your score in this course? \n'))
        except ValueError:
            return f'\nThis is not a number!\n'

        print(f'{course_code}, {course_credit}, {course_score}\n')

        if course_credit > 50 or course_credit < 0:
            return f"\nYour total course credit cannot be negative and must be less than 50\n"

        if course_score > 100:
            return 'Your score should be within the scope of 0 and 100'
        elif course_score >= 70:
            score = 5
        elif course_score >= 60:
            score = 4
        elif course_score >= 55:
            score = 3
        elif course_score >= 50:
            score = 2
        elif course_score >= 45:
            score = 1
        else:
            score = 0

        total_credit += course_credit
        wgpa += course_credit * score

    if number_of_units != total_credit:
        return f"Your inputted credits don't add up to your initial total credit"

    gpa = round(wgpa/number_of_units, 2)

    if gpa >= 5.0:
        degree = 'First Class'
    elif gpa >= 4.49:
        degree = 'Second Class Upper'
    elif gpa >= 3.49:
        degree = 'Second Class Lower'
    elif gpa >= 2.39:
        degree = 'Third Class'
    elif gpa >= 1.49:
        degree = 'Pass'
    else:
        degree = 'Failed'

    return f'Your Grade Point Average for this semester is {gpa}, that is {degree} degree!'

print(cgpa_calc())