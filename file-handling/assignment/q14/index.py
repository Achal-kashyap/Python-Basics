with open("marks.txt", "r") as file:
    with open("result.txt", "w") as result:

        for line in file:
            line = line.strip()

            if line != "":
                name, mark = line.split()
                mark = int(mark)

                if mark >= 40:
                    result.write(name + " Pass\n")
                else:
                    result.write(name + " Fail\n")

print("Results saved successfully")
