"""Проверка структуры и выполнение ноутбуков. Для наставника, не обязательная часть урока.
python scripts/verify_course.py --execute --spark --solutions
--save-output сохраняет проверенные выводы в ноутбуки. Использовать на чистой учебной копии.
"""
from pathlib import Path
import argparse, json, re, sys, os, ast
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
parser=argparse.ArgumentParser()
parser.add_argument("--execute", action="store_true")
parser.add_argument("--spark", action="store_true")
parser.add_argument("--solutions", action="store_true")
parser.add_argument("--save-output", action="store_true")
args=parser.parse_args()
import nbformat
manifest=json.loads((ROOT/"course-manifest.json").read_text(encoding="utf-8"))
errors=[]; total=0; executed=0; skipped=[]
def links(path,text):
    text=re.sub(r"```.*?```","",text,flags=re.S)
    for ref in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)",text):
        if re.match(r"(?:https?://|mailto:|#)",ref): continue
        target=ref.split("#")[0].strip('<>')
        if target and not (path.parent/target).exists(): errors.append(f"Broken link: {path.relative_to(ROOT)} -> {ref}")
for path in ROOT.rglob("*.md"):
    if '.git' not in path.parts: links(path,path.read_text(encoding="utf-8"))
allbooks=sorted((ROOT/"notebooks").glob("*.ipynb"))
if args.solutions: allbooks+=sorted((ROOT/"solutions").glob("*.ipynb"))
for path in allbooks:
    total+=1
    try:
        book=nbformat.read(path,as_version=4); nbformat.validate(book)
        for cell in book.cells:
            if cell.cell_type=="code": ast.parse(cell.source)
            else: links(path,cell.source)
        is_spark=book.metadata.course.get("spark",False)
        if args.execute and is_spark and not args.spark:
            skipped.append(str(path.relative_to(ROOT))); continue
        if args.execute:
            from nbclient import NotebookClient
            print("RUN",path.relative_to(ROOT),flush=True)
            # Новый kernel на каждый ноутбук. Имя python3 используется из текущего окружения.
            client=NotebookClient(book,timeout=240,kernel_name=os.environ.get("COURSE_QA_KERNEL","python3"),resources={"metadata":{"path":str(path.parent)}})
            client.execute()
            for cell in book.cells:
                for output in cell.get("outputs",[]):
                    if output.output_type=="error": raise RuntimeError(output.get("evalue"))
                    if "text" in output: output.text=output.text.replace(str(ROOT),"<папка курса>")
                    for key,value in output.get("data",{}).items():
                        if isinstance(value,str): output.data[key]=value.replace(str(ROOT),"<папка курса>")
            if args.save_output: nbformat.write(book,path)
            executed+=1
    except Exception as error:
        errors.append(f"{path.relative_to(ROOT)}: {type(error).__name__}: {error}")
        print("FAIL",errors[-1],flush=True)
from coursekit import check, sql_connection
# Неправильный и пустой ответ не должны считаться выполненным упражнением.
assert check("01-1",None) is False
try: check("01-1",99999)
except AssertionError: pass
else: errors.append("Checker accepted a wrong answer")
con=sql_connection()
assert con.execute("SELECT SUM(units) FROM sales").fetchone()[0]==54
assert con.execute("SELECT SUM(units*price) FROM sales").fetchone()[0]==3870
assert con.execute("SELECT COUNT(*) FROM sales s LEFT JOIN products_duplicate p ON s.product_id=p.product_id").fetchone()[0]==12
result={"notebooks_checked":total,"notebooks_executed":executed,"skipped":skipped,"errors":errors,"exercise_count":manifest["exercise_count"]}
out=ROOT/".qa"; out.mkdir(exist_ok=True)
(out/"validation.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps(result,ensure_ascii=False,indent=2))
sys.exit(bool(errors))
