from pdfminer.high_level import extract_pages
from pdfminer.layout import LTTextContainer, LTChar

def pdf_to_markdown(pdf_path):
    md_file = ""
    
    for i, page_layout in enumerate(extract_pages(pdf_path)):
        md_page = ""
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

                    if avg_size >= 18:
                        md_page += "# " + text + "\n\n"
                    elif avg_size < 18 and avg_size >= 16:
                        md_page += "## " + text + "\n\n"
                    elif avg_size < 16 and avg_size >= 14:
                        md_page += "### " + text + "\n\n"
                    else:
                        md_page += text + "\n" 

                md_page + "\n\n"
        md_file += md_page + "\n\n" 
    return md_file

def split_markdown(md):
    sections = md.split("\n\n\n")
    return sections


