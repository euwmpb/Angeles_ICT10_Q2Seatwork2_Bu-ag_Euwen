from js import document

def calculateGWA(event=None):

    try:
        science = float(document.getElementById("science").value)
        math = float(document.getElementById("math").value)
        english = float(document.getElementById("english").value)
        filipino = float(document.getElementById("filipino").value)
        ict = float(document.getElementById("ict").value)
        pe = float(document.getElementById("pe").value)
    except:
        result = document.getElementById("result")
        result.innerText = "Please enter all grades"
        result.style.display = "block"
        return

    grades = []
    grades.append(science)
    grades.append(math)
    grades.append(english)
    grades.append(filipino)
    grades.append(ict)
    grades.append(pe)

    units = (3, 3, 3, 3, 2, 2)

    total = grades[0] * units[0]
    total = total + grades[1] * units[1]
    total = total + grades[2] * units[2]
    total = total + grades[3] * units[3]
    total = total + grades[4] * units[4]
    total = total + grades[5] * units[5]

    unitTotal = units[0] + units[1] + units[2] + units[3] + units[4] + units[5]

    gwa = total / unitTotal

    info = document.getElementById("info")
    result = document.getElementById("result")

    info.innerText = (
        "Name: " +
        document.getElementById("fname").value + " " +
        document.getElementById("lname").value + "\n"
        "Science: " + str(science) + "\n"
        "Math: " + str(math) + "\n"
        "English: " + str(english) + "\n"
        "Filipino: " + str(filipino) + "\n"
        "ICT: " + str(ict) + "\n"
        "PE: " + str(pe)
    )

    info.style.display = "block"
    result.innerText = "GWA: " + str(round(gwa, 2))
    result.style.display = "block"
