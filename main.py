from js import document

def check_intramurals_eligibility(registered: bool, medical: bool, grade: int) -> str:
    if not registered:
        return "Not eligible: Please register online first."

    if not medical:
        return "Not eligible: Please secure a medical clearance."

    if grade < 7 or grade > 10:
        return "Not eligible: Only students in grades 7 to 10 can join."

    teams = {
        7: "Blue Bears",
        8: "Red Bulldogs",
        9: "Yellow Tigers",
        10: "Green Hornets"
    }

    return "🎉 Congratulations! You are eligible to join the Intramurals.\nYour team is: " + teams[grade]

def check_eligibility(event=None):
    registered_option = document.querySelector('input[name="registered"]:checked')

    if registered_option is None:
        document.getElementById("result").innerText = "Please select your online registration status."
        return

    registered = registered_option.value == "yes"

    medical_option = document.querySelector('input[name="medical"]:checked')
    if medical_option is None:
        document.getElementById("result").innerText = "Please select your medical clearance status."
        return

    medical = medical_option.value == "yes"

    grade_value = document.getElementById("grade").value
    if grade_value == "":
        document.getElementById("result").innerText = "Please select your grade level."
        return

    grade = int(grade_value)

    result = check_intramurals_eligibility(registered, medical, grade)

    document.getElementById("result").innerText = result