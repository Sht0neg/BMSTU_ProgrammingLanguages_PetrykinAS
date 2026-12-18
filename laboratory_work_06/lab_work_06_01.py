from laboratory_work_01.lab_work_01_02 import fz1, fz2

with open("./laboratory_work_06/input1.txt", "r") as ifile:
    head = "       x        y1        y2"
    x = float(ifile.readline())
    output = " {0:7.2f} {1:9.4f} {2:9.4f}".format(x, fz1(x), fz2(x))
    with open("./laboratory_work_06/output1.txt", "w") as ofile:
        ofile.write(head + "\n" + output + "\n")

