from text_getter import get_pdf_list,get_title
from summary import get_long_summary
from config import Result
from outter import text_printer
from tqdm import tqdm 
if __name__ == "__main__":
    pdf_txt_list = get_pdf_list()
    long_summary_list = []
    for pdf_txt in tqdm(pdf_txt_list):
        long_summary = get_long_summary(pdf_txt)
        long_summary_list.append(
            Result(title=get_title(pdf_txt),summary=long_summary)
        )
    text_printer(long_summary_list)

    