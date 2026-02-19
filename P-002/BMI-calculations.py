# User input
def get_user_input():
    weight = float(input("Enter your weight(KG): "))
    height = float(input("Enter your height(M): "))
    return weight, height

# Calculate bmi
def calculate_bmi(whight, height):
    return whight // (height**2)

def get_bmi_result(bmi):
    if bmi < 18.5:
        print("Under weight")
    elif 18.5 <= bmi < 25:
        print("Normal")
    elif 25 <= bmi < 30:
        print("Over weight")
    elif 30 <= bmi < 35:
        print("Obese")
    else:
        print("extremely Obese")

# Main
def main():
    weight, height = get_user_input()
    bmi = calculate_bmi(weight, height)
    get_bmi_result(bmi)
if __name__ == "__main__":
    main()