import os

from openpyxl import load_workbook

wb = load_workbook(os.path.join("/home/elei/learning", "staff.xlxs"))
ws = "sheet1"

ws = [x for x in wb.rows]

for i in ws[1:]:
    print(i[0], i[1], i[2], i[3])
    print(i[1:4])
