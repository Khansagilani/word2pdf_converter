from docx2pdf import convert
import os

output_folder = r"C:\\Users\\IDEAL COMPUTER\\Desktop\\pdfs"
# C:\\Users\\IDEAL COMPUTER\\Desktop\\word1.docx

input_docx = input("Enter full path of the Word (.docx) file: ").strip()

if not os.path.isfile(input_docx):
    print("File not found. Please check the path.")
else:
    convert(input_docx, output_folder)
    print("Word to PDF done successfully!")
