from io import StringIO
from pdfminer.high_level import extract_pages
from pdfminer.layout import LTTextContainer, LTChar

def pdf_to_markdown(pdf_path, heading_size=12):
    md = ""

    for page_layout in extract_pages(pdf_path):
        for element in page_layout:
            if isinstance(element, LTTextContainer):
                for text_line in element:

                    sizes = [char.size for char in text_line if isinstance(char, LTChar)]

                    if not sizes:
                        continue

                    avg_size = sum(sizes) / len(sizes)
                    text = text_line.get_text().strip()

                    if not text:
                        continue

                    if avg_size > heading_size:
                        md += "# " + text + "\n\n"
                    else:
                        md += text + "\n"

                md + "\n\n"

    return md


