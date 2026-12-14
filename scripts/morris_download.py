from urllib.request import urlretrieve
#1920s months 1-9
for year in range(5,10):
    for month in range(1,10):
        url = f"http://morris-archive.co.uk/F-L-I-P/pflip/PDFS/OWNER/1_9_2_{year}/MO192{year}_0{month}.pdf"
        print(url)
        filename = f"MORRIS_192{year}_0{month}.pdf"
        try: 
            urlretrieve(url, filename)
        except:
            print(f"Could not find the issue for 192{year} and {month} month")
#1920s months 10-12
for year in range(5,10):
    for month in range(10,13):
        url = f"http://morris-archive.co.uk/F-L-I-P/pflip/PDFS/OWNER/1_9_2_{year}/MO192{year}_{month}.pdf"
        print(url)
        filename = f"MORRIS_192{year}_{month}.pdf"
        try: 
            urlretrieve(url, filename)
        except:
            print(f"Could not find the issue for 192{year} and {month} month")
#1930s months 1-9
for year in range(0,10):
    for month in range(1,10):
        url = f"http://morris-archive.co.uk/F-L-I-P/pflip/PDFS/OWNER/1_9_3_{year}/MO193{year}_0{month}.pdf"
        print(url)
        filename = f"MORRIS_193{year}_0{month}.pdf"
        try: 
            urlretrieve(url, filename)
        except:
            print(f"Could not find the issue for 193{year} and {month} month")
#1930s months 10-12
for year in range(0,10):
    for month in range(10,13):
        url = f"http://morris-archive.co.uk/F-L-I-P/pflip/PDFS/OWNER/1_9_3_{year}/MO193{year}_{month}.pdf"
        print(url)
        filename = f"MORRIS_193{year}_{month}.pdf"
        try: 
            urlretrieve(url, filename)
        except:
            print(f"Could not find the issue for 193{year} and {month} month")
#1940s months 1-9
for year in range(0,6):
    for month in range(1,10):
        url = f"http://morris-archive.co.uk/F-L-I-P/pflip/PDFS/OWNER/1_9_4_{year}/MO194{year}_0{month}.pdf"
        print(url)
        filename = f"MORRIS_194{year}_0{month}.pdf"
        try: 
            urlretrieve(url, filename)
        except:
            print(f"Could not find the issue for 194{year} and {month} month")
#1940s months 10-12
for year in range(0,6):
    for month in range(10,13):
        url = f"http://morris-archive.co.uk/F-L-I-P/pflip/PDFS/OWNER/1_9_4_{year}/MO194{year}_{month}.pdf"
        print(url)
        filename = f"MORRIS_194{year}_{month}.pdf"
        try: 
            urlretrieve(url, filename)
        except:
            print(f"Could not find the issue for 194{year} and {month} month")