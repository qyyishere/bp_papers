import pdfplumber
from config import config
import os
import re

# 去除References
def _remove_references(text:str):
    # 从text中找到最后一个'Reference'的位置,不区分大小写
    match = list(re.finditer(r'reference', text, flags=re.IGNORECASE))[-1]
    last_pos = match.start()
    return text[:last_pos].strip()

# 获取pdf list
def get_pdf_list()->list[str]:

    root_path = "./"
    pdf_names_list = []

    assert "pdf" in config.keys()

    if "root_path" in config["pdf"].keys():
        root_path = config["pdf"]["root_path"]
    else:
        print("pdf root_path unset")
    
    if "pdf_names_list" in config["pdf"].keys():
        pdf_names_list = config["pdf"]["pdf_names_list"]
        for pdf_name in pdf_names_list:
            if not pdf_name.endswith(".pdf"):
                new_name = pdf_name + ".pdf"
                pdf_names_list.remove(pdf_name)
                pdf_names_list.append(new_name)
    else:
        print("pdf pdf_names_list unsent,traverse root directory...")
        for root, dirs, files in os.walk(root_path):
            for file in files:
                if file.endswith(".pdf"):
                    pdf_names_list.append(file)

    assert len(pdf_names_list) > 0

    print(f"{len(pdf_names_list)} pdf found in directory {root_path}")

    pdf_txt_list = []
    for pdf_name in pdf_names_list:
        print(f"processing {pdf_name}...")
        with pdfplumber.open(os.path.join(root_path, pdf_name)) as pdf:
            pdf_string = ""
            for page in pdf.pages:
                pdf_string += page.extract_text()
            pdf_string = _remove_references(pdf_string)
            pdf_txt_list.append(pdf_string)
    
    return pdf_txt_list

def get_title(context:str)->str:
    lines = context.split("\n")
    for line in lines:
        # 如果line中包含字母
        if re.search(r'[A-Za-z]', line):
            return line
