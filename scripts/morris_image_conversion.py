import pypdfium2 as pdfium
from pathlib import Path
#year loop
#unlike the morris_download code where i separated by final digit/decade because of the 
#formatting of the URL, because the filenames have the year as a single thing unseparated by
#underscores, i can just write the final two digits
for year in range(25,46):
    for month in range(1,10):
        filename = f"morris_pdfs/MORRIS_19{year}_0{month}.pdf"
        print(f"Loaded: {filename}")
        try:
            pdf = pdfium.PdfDocument(filename)
            Path(f"morris_images/MORRIS_19{year}_{month}").mkdir(parents=True, exist_ok=True)
            for page_number, page in enumerate(pdf):
                #render at 150 dpi (scale=150/72 ~ 2.083)
                bitmap = page.render(scale=2.0)
                    #this line is rendering the page and turning it into an image and 2.0 scale
                pil_img = bitmap.to_pil()
                    #converts this into python image which idk what that means but
                image_path = f"morris_images/MORRIS_19{year}_{month}/MORRIS_19{year}_{month}_{page_number+1}.jpg"
                    #this creates an image path: i am opening the morris_images folder i made earlier, then it created a folder for the year and month, 
                    #and then it makes a jpg image for each page with the name i specified, and puts it into the correct folder
                pil_img.save(image_path, "JPEG")
                print(f"Saved: {image_path} with size {pil_img.size}")
        except:
            print(f"Could not find issue from 19{year} and month {month}")
        
            
    for month in range(10,13):
        filename = f"morris_pdfs/MORRIS_19{year}_{month}.pdf"
        print(f"Loaded: {filename}")
        try:
            pdf = pdfium.PdfDocument(filename)
            Path(f"morris_images/MORRIS_19{year}_{month}").mkdir(parents=True, exist_ok=True)
            for page_number, page in enumerate(pdf):
                #render at 150 dpi (scale=150/72 ~ 2.083)
                bitmap = page.render(scale=2.0)
                    #this line is rendering the page and turning it into an image and 2.0 scale
                pil_img = bitmap.to_pil()
                    #converts this into python image which idk what that means but
                image_path = f"morris_images/MORRIS_19{year}_{month}/MORRIS_19{year}_{month}_{page_number+1}.jpg"
                    #this creates an image path: i am opening the morris_images folder i made earlier, then it created a folder for the year and month, 
                    #and then it makes a jpg image for each page with the name i specified, and puts it into the correct folder
                pil_img.save(image_path, "JPEG")
                print(f"Saved: {image_path} with size {pil_img.size}")
        except:
            print(f"Could not find issue from 19{year} and month {month}")