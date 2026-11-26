import os
from openpyxl import load_workbook

source=('/home/elei/learning/staff.xlsx')
work_book=load_workbook(source)
work_sheet=work_book['工作表1']

target_dir='/home/elei/learning/staff'
os.makedirs(target_dir,exist_ok=True)

for x in (list(work_sheet.rows)[1:]):
    name=x[0].value
    if not name:
        continue
    
    name_str=str(name).strip()

##    print(x[0].value,x[1].value,x[2].value,x[3].value)
    os.makedirs(os.path.join(target_dir,name_str),exist_ok=True)

    file_path=os.path.join(target_dir,name_str,f'{name_str}资料.txt')
    with open(file_path,'w',encoding='utf-8') as f:
        f.write(f'姓名:{x[0].value}\n')
        f.write(f'职业:{x[1].value}\n')
        f.write(f'年龄:{x[2].value}\n')
        f.write(f'学历:{x[3].value}\n')
        
        
        
        
                
