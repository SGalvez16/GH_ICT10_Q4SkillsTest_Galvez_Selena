from pyscript import display, document
import numpy as np

import matplotlib.pyplot as plt

absence = np.array([0, 2, 4, 6, 8])
days = np.array(['mon', 'tues', 'wed', 'thurs', 'fri'])

def computing_attendance(event):
    global absence
    output = document.getElementById("output")

    output.innerHTML = ""

    day = document.getElementById("day").selectedIndex - 1
    value = int(document.getElementById("absence").value or 0)

    if day >= 0:
        absence[day] += value   

    plt.clf()
    absence_graph = plt.plot(days, absence)

    plt.title("Weekly Attendance (Absences)")
    plt.xlabel('Days')
    plt.ylabel('Number of Absences')

    display(plt, target="output")