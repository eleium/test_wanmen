
#最近学习的用pathlib进行把一个excel文件的人员名单,分别给建立以名字为文件夹.
from openpyxl import load_workbook
from pathlib import Path

def staff_name(source_file,target_dir):
    target_dir.mkdir(parents=True,exist_ok=True)

    workbook=load_workbook(source_file)
    sheet=workbook['sheet1']
    sw=[x for x in sheet.rows]
    #sw=list(sheet.rows)

    for i in sw[1:]:
        name=i[0].value
        str_name=str(name).strip()

        if not name:
            continue
        
        (target_dir / str_name).mkdir(exist_ok=True)
        file_name=(target_dir/str_name/f'{str_name}的资料.txt')

        with open(file_name,'w',encoding='utf-8') as f:
            f.write(f'姓名:{i[0].value}\n')
            f.write(f'职业:{i[1].value}\n')
            f.write(f'年龄:{i[2].value}\n')
            f.write(f'学历:{i[3].value}\n')
    print('ok,finished')
if __name__=="__main__":
    source_file=Path('/home/elei/learning/staff.xlsx')
    target_dir=Path('/home/elei/learning/staff_task')

    staff_name(source_file,target_dir)
    
