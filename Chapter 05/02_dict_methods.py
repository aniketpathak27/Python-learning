marks = {
    "Aniket": 100,
    "Shubham": 86,
    "Rohan": 23,
    0: "Aniket"
}

# print(marks.items())
# print(marks.keys())
# print(marks.values())

# marks.update({"Aniket":99, "Renuka": 100})
# print(marks)

print(marks.get("Aniket2")) # prints none
print(marks["Aniket2"])     #returns an error
