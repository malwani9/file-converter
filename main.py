from file_converter.pdf_to_markdown import pdf_to_markdown, split_markdown


def main():
   md_file = pdf_to_markdown("./example/logic-sample.pdf")
   
   with open("./outcome/markdown.txt", 'w') as f:
       f.write(md_file)
   
   sections = split_markdown(md_file)
   
   print(sections[0])


if __name__ == '__main__':
    main()