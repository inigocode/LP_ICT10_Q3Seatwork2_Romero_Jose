from js import document

# 1️⃣ The eligibility function
def check_intramurals_eligibility(registered: bool, medical_clearance: bool, grade: int) -> str:
    """
    Determines if a student is eligible for the Intramurals.
    """
    if not registered:
        return "Not eligible: Please register online first."
    if not medical_clearance:
        return "Not eligible: Please secure a medical clearance from the clinic."
    if grade not in [7, 8, 9, 10]:
        return "Not eligible: Only students in grades 7-10 can join."

    teams = {7: "Blue Bears", 8: "Red Bulldogs", 9: "Yellow Tigers", 10: "Green Hornets"}
    team = teams[grade]

    return f"🎉 Congratulations! You are eligible to join the Intramurals.\nYour team is: {team}"

# 2️⃣ Function connected to the button
def check_eligibility(event=None):
    # Get online registration
    online_registration = document.querySelector('input[name="online_registration"]:checked')
    if online_registration is None:
        document.getElementById("result").innerText = "Please select if you registered online."
        return
    registered = online_registration.value == "yes"

    # Get medical clearance
    medical_clearance_input = document.querySelector('input[name="medical_clearance"]:checked')
    if medical_clearance_input is None:
        document.getElementById("result").innerText = "Please select if you have medical clearance."
        return
    medical_clearance = medical_clearance_input.value == "yes"

    # Get grade
    grade_str = document.getElementById("Grade").value
    if not grade_str:
        document.getElementById("result").innerText = "Please select your grade."
        return
    grade = int(grade_str)

    # Call eligibility function
    result = check_intramurals_eligibility(registered, medical_clearance, grade)

    # Display result
    document.getElementById("result").innerText = result

