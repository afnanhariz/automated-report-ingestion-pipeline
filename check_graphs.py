import os
from pdf2image import convert_from_path
import pytesseract

# To find the engine
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# To find the language dictionary
os.environ['TESSDATA_PREFIX'] = r'C:\Program Files\Tesseract-OCR\tessdata'

#Folder path
FOLDER_PATH = r"C:\Users\User\Desktop\TM_Reports"

def scan_pdfs():
    print("Starting the scan...")
    
    # Grab a physical list of all files in the folder
    for filename in os.listdir(FOLDER_PATH):
        if filename.endswith('.pdf'):
            pdf_path = os.path.join(FOLDER_PATH, filename)
            print(f"Checking: {filename}...")
            
            try:
                # Convert the PDF page to an image
                pages = convert_from_path(pdf_path, dpi=200, poppler_path=r"C:\Users\User\Desktop\TM_Reports\Release-26.02.0-0\poppler-26.02.0\Library\bin")
                
                for page in pages:
                    # 1. New config: NO quotes and NO spaces in the whitelist
                    custom_config = r'-c tessedit_char_whitelist=abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 --psm 6'
                    text = pytesseract.image_to_string(page, config=custom_config)
                    
                    # 2. Remove any accidental spaces Tesseract finds and make it all lowercase
                    clean_text = text.lower().replace(" ", "")
                    
                    # 3. Check for the squished word
                    if "nodata" in clean_text:
                        print(f"⚠️ ALERT: 'No data' found in {filename}")
                        break # Move to the next file once found
                else:
                    print(f"✅ {filename} is Fine.")
                    
            except Exception as e:
                print(f"Error reading {filename}: {e}")

if __name__ == "__main__":
    scan_pdfs()