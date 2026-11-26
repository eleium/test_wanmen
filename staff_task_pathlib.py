from pathlib import Path
from openpyxl import load_workbook

source_file=Path('/home/elei/test/staff.xlsx')
target_dir=Path('/home/elei/learning/staff_task')
target_dir.mkdir(parents=True,exist_ok=True)

wb=load_workbook(source_file)
ws=work_book['工作表1']
ws_list=list(ws.rows)

for x in ws_list[1:]:
    name=x[0].value
    if not name:
        continue
    name_str=str(name).strip()

    person_dir=target_dir/name_str
    person_dir.mkdir(parents=True,exist_ok=True)
    
    file_path=person_dir / f'{name_str}资料.txt'

    with open(file_path,'w',encoding='utf-8') as f:
        f.write(f'姓名:{x[0].value}\n')
        f.write(f'职业:{x[1].value}\n')
        f.write(f'年龄:{x[2].value}\n')
        f.write(f'学历:{x[3].value}\n')
        
           
    
