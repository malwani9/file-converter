from io import StringIO
from pdfminer.high_level import extract_text_to_fp

def read_pdf_text():

    output_string = StringIO()
    with open('example/logic-sample.pdf', 'rb') as fin:
        extract_text_to_fp(fin, output_string)
    print(output_string.getvalue().strip())