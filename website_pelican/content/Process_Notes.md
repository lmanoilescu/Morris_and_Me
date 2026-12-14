Title: Process Notes
Date: 2026-12-14 14:25
URL: process_notes
save_as: process_notes.html

These are an edited and more formalized version of my process notes from my experience with this project. There are four sections: pre-project planning, the plan, the process, and what's next. The first three sections are near-identical copies of my notes throughout the process of planning and doing, just cleaned up and made more legible to read for someone who is not me. The final section is written after completing the process. It is not necessary to read the contents of this page, however, I strongly recommend reading the "What's Next?" section at the end.
## Pre-Project Planning

These are the notes for the plans that I had before attempting to begin this tutorial, please note that many of these ideas did not end up panning out in the final project. Reflections can be found in the unessay.

The Plan:
- Take the PDFs which have no OCR from the Morris Owner website
- Use the Google colab that Dr. Graham sent me to convert it into .md files
- Create an ordered data set using the Jon Crump programminghistorian tutorial
	- Goal: an ordered data set with issue: year, issue: month, total words, individual word occurrences
- Turn this data into visualizations in some way
- Write a .md file and use Jekyll or Pelican to turn it into a website
- Then: is it possible to draw any useful trends from the data? What types of analysis can I perform?
- Considerations: During our Nov. 5 class, we talked about how we want our metrics to work and to support the stories we want to tell, so I am thinking a lot about how to display relationships and what structures I want to use

Goals:
- I want to look at geographical change over time
	- Morris Owner is a British magazine, does it start in Britain and expand more internationally over time?
	- How will I go about doing this?
		- Manually searching for X terms?
		- What am I looking for to indicate geographic change? Countries mentioned? Brands? City names?
			- If I'm searching for country names, how will I do that? Eg. Germany, German, Germanic, etc.
		- Pulling lists of car brands, countries, etc from the internet and using that, but there are still issues. Eg. Morris no longer exists as a company, if I pulled a list from the website, what brands would it include?
- Looking at speed limits?
	- How increasing speed limits reflects advancing technology and motorcars that go faster, as well as more intensive car infrastructure.
- Could I write a program that could output page numbers of where mentions of women/lady/girl/female occur?

Concerns/Questions:
- When setting out what I want to do, what is better to automate, and what is more efficient to do manually? Where can I not do things by hand?

## THE PLAN.

### Step 1: Acquiring my dataset
- Get the files from Morris Owner downloaded on my computer
- I want to do a 20 year analysis of Morris Owner from 1925-1945, covering the interwar period until the end of the Second World War. 
	- I know from secondary research that WWII was a significant moment for the expansion of motoring accessibility and infrastructure, so this is a fruitful time to analyze.
	- Why these years: Morris Owner ran from 1924-1947, but the first and final two years are missing a lot of issues, so I think it's better to use 1925-1945 because it has a fuller dataset.
- POSSIBLE METHOD: writing a script to download the files instead of manually doing it
	- Taking a look at the URLs for each file, they are all very similar. Eg.  morris-archive.co.uk/F-L-I-P/MO1933_01.html vs https://morris-archive.co.uk/F-L-I-P/MO1933_02.html .
### Step 2: OCRing my files
- The basis of this will be the colab notebook that Dr. Graham sent me.
- The code from this notebook seems to do one image at a time. The January 1925 file has 62 images. I might want to try doing something like this and modifying the code to do mass amounts of data at once, because the easiest way to do things seems like downloading all 252 issues (21 years, 12 issues a year) and then embedding that somehow with the code to allow the code to just do stuff to those files.
### Step 3: Check the data: is it good/clean, or do I need to do something to it?
- Things like images, what happens to them and do I care?
- What do I want to keep and filter out?
### Step 4: Throw Everything into Mallet
### Step 5: Cursory Analysis of Mallet Output, Deciding How to Move Forward
- On top of searching for the most common words, I also want to look for specific words.
- Is this something that is possible to do in Mallet or do I need to use a different program to do this?
### Step 6: Analyze the Data
- I need to decide how I want to visualize the data
- Right now, pre-analysis, I am thinking of NodeGoat or Voyant
- Basically, analyze the data and see what methods are available and viable for me to visualize the data in ways that tell/show us something that matters
### Step 7: Visualize the Data as Decided by Step 6
### Step 8: Analyze the Visualizations
### Step 9: Make the .md File for the Website
### Step 10: Make Website
### Step 11: Submit
## The Process Begins...

(editing Laura: these notes are NOT a tutorial, as throughout you will see me encounter problems, do things wrong, and go back and fix things. These are just the process notes from as I was actively thinking through and figuring out what I wanted to do and how I wanted to do it)

Goal: write a script to download everything I need from Morris Owner
- I feel like this will be similar to stuff we did in class re: brute forcing APIs?

I have vscode downloaded on my PC already, so I will be using vscode as my medium because everything can stay on my PC in it's neat little folder, which I prefer > giving everything to Google.

### Step 1: Make a Folder
- I didn't use the website that Martha showed us, but I took the idea of formatting my folders ahead of time and applied it here
- I made a folder on my desktop called HIST5706_Experiment
- Inside of that folder, the following folders exist:
	- morris_pdfs - the PDFs of the Morris Owner magazines that I downloaded from https://morris-archive.co.uk/m_owner.html
	- morris_images - the PDFs from above converted into images using the script that Dr. Graham gave me (note. this script seems to only do one image at a time, so I will TRY to edit it in order to do all the files of multiple images at once)
	- morris_ocr - the .md files that the OCR creates from the images using the script from above
	- scripts - all the scripts I will be using during this experiment
	- website_md - the .md file that will become my website
	- website - the actual code for the website/making it exist using Pelican
	- notes - all my notes while doing the experiment, which I want to eventually make a tab on my website, or at least my github if no where else (editing Laura here: this page/document that you're reading right now are my notes!)
	- README.md - a readme :)
		- will contain: a link to my website, a title, a description, and a copy of what folder is
### Step 2: Start My Scripts
- I made a new file in my scripts folder named morris_download.py
- When I added the .py extension to the file name in vscode, a little pop-up on my screen asked if I wanted to download python, I hit yes and it auto-downloaded.
- I am using python for three reasons:
	- (1) the script Dr. Graham gave me for OCRing is in python, so it seems best to stick to the language that the bulk of my work will be in
	- (2) a lot of the stuff we've done in class is python, so it's what I'm most familiar with
	- (3) python is very popular so I think it will be easy to find tutorials and other help online if I need it
### Step 3: Write the Script for Downloading Files
- Step 3.1: google how to mass download stuff based on URLs
	- I found this article which seems the most approachable: https://medium.com/data-science/use-python-to-download-multiple-files-or-urls-in-parallel-1759da9d6535
		-  Issues with this article: this guy is only downloading four articles so he just puts the four URLs into a list and then downloads off that list (I think?). I want to download 252 articles that have very similar URLs, so I am not interested in inputting every URL manually, because at that point I should just download the manually too cause it would be a similar amount of time. I think even writing this code is gonna take longer than manually downloading things, but I also feel like I should come out of a coding class having written at least one piece of code myself (INITIATIVE!)
	-  Because this seemed to be a major issue before starting, I set off back to my original search query and found this: https://stackoverflow.com/questions/47489456/downloading-list-of-urls-files-using-loop-python
		- Based on the reply this guy got of adding n+1, it seemed to be better suited to my needs
	- My basic understanding:
		- Example URL: https://morris-archive.co.uk/F-L-I-P/MO1933_02.html
		- I want a type of loop that, if it finds thing X, it does the thing then moves on to step two in the loop
		- Eg. I'm starting in 1925, so I want to download 1925_01, then 1925_02, etc., until 12, and then repeat as a loop to do the same thing for 1926
		- Not sure how to go about doing this
		- Instead of looping 1-12 I loop 25-45 then at each year I download months 1-12?
- Step 3.2: Just Start Writing Shit
	- Throwing code against a wall, what I've done: I have a loop inside a loop that loops through years, and within that year loop, I loop through months and download everything
		- To get a better sense, I returned to the DHcode website from the start of the semester, but I didn't find it majorly helpful for what I'm trying to do here, although there is a module on writing loops which was nice
	- Issue: I don't know how to effectively google search? I'm searching things, but the output isn't necessarily what I want, and I think part of that is I just don't really know what I want to do or how I want to do it because I don't know what tools I have or what is possible.
		- Eg. I googled how to loop through a list of numbers in python, which, turns out, is not what I want.
		- I don't want a list of 1-12, I want to apply those numbers to some type of list that I do not yet now.
	- I googled "for loops python" and just clicked the w3schools link, which feels official to me because it has popped every time, but i don't know if it's actually official
		- https://www.w3schools.com/python/python_for_loops.asp
	- For Loops: after reading the above link, I slapped this into vscode:
	- ![Image](Images/Pasted%20image%2020261209094645.png)
		- For every year in the range of 25-46, then for every month in the range of 1-13, I want it to download
		- Year and month are variables, and the range is set to one number higher than what I want because of the way python works: it will go up to by not including the second number in the range
- Step 3.3: figure out how to get the Morris website into my code/give it a URL
	- I have a URL that I want to change slightly and then download something from each link
	- So basically, instead of giving it the URL I need to make a URL using the year and the month, because those are the only parts that change
- Step 3.4
	- (1) rethink my life
	- (2) cry
	- (3) panic
	- (4) google "making a changing URL python"
		- Basically everything said to use F strings, so I found the w3 article on python string formatting
		- F strings: allow me to format parts of a string by putting F in front of it, and use {} to contain shit
		- w3 example: 
			- price = 59 
			- txt = f"The price is {price} dollars"
			- print(txt)
	- Applying this to my dataset, VOILA: 
		- url = f"https://morris-archive.co.uk/F-L-I-P/MO19{year}_{month}.html"
	- (5) FREAK THE FUCK OUT BECAUSE IT WORKED
	- (6) confess you actually lied because it didnt work
- Step 3.5: make single digit months work
	- Step 3.5.1: Show your progress to your partner in a moment of pride, where they proceed to crush your dreams by informing you that the link you are working with is the link to VIEW the files, not DOWNLOAD them
	- Step 3.5.2: Try Again.
	- The link for downloading is: https://morris-archive.co.uk/F-L-I-P/pflip/PDFS/OWNER/1_9_4_5/MO1945_10.pdf
		- It is very similar, it just has a .pdf at the end, and it has the year in two locations, one of which it is separated by underscores
	- Attempt to do another loop by adding a variable year 2 with the range (2_5,4_5)
		- This did not work
	- My convoluted solution: split the loop up by decade, one loop for the 20s, one for the 30s, and one for the 40s
	- What I have:
	```python
	for year in range(1,10)
		for year2 in range(1,10)
			for month in range(01,13)
			    url = f"https://morris-archive.co.uk/F-L-I-P/pflip/PDFS/OWNER/1_9_2_{year2}/MO192{year}_{month}.pdf"
			    print(url)
	for year in range(1,10)
		for year2 in range(1,10)
		    for month in range(01,13)
			    url = f"https://morris-archive.co.uk/F-L-I-P/pflip/PDFS/OWNER/1_9_3_{year2}/MO192{year}_{month}.pdf"
			    print(url)
	for year in range(1,10)
		for year2 in range(1,10)
		    for month in range(01,13)
			    url = f"https://morris-archive.co.uk/F-L-I-P/pflip/PDFS/OWNER/1_9_4_{year2}/MO192{year}_{month}.pdf"
			    print(url)
	```
- Step 3.5
	- Step 3.5.2
	- This didn't work: ![Image](Images/Pasted%20image%2020261209103439.png)
	- I changed to just use {year} for both times the year occurs, added colons which I forgot (editing Laura: the colons kicked my ass), and removed the 0 in 01, as python doesn't allow integers to begin with 0
	- It worked!
![Image](Images/Pasted%20image%2020261209103911.png)
- Now to FINALLY fix single-digit months:
	- My convoluted solution part two: add another loop, one for single and one for double digit months, which looks like this:
![Image](Images/Pasted%20image%2020261209104437.png)
	- AND IT WORKED!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
### Step 4: Getting Downloaded Files into My Folder
- Considerations: how do I tell it where to download stuff to, and I also want to be able to name the files that I am downloading
- Google how to download files from URL python
- Solution:  https://realpython.com/python-download-file-from-url/  and using f-strings to name files, the way that I did to download files
![Image](Images/Pasted%20image%2020261209111620.png)
- IT WORKEEEEDDDDDDDDDDDDDDD
- (note: this screenshot is from before I fixed a minor error of writing the correct decade, it originally gave an error but once I fixed it by setting my 1920s loop to begin from 1925 it worked)
- Issue: the March 1927 issue is missing, so my code crashes whenever it gets to March 1927
- Solution: a try-except: tells the code to TRY to do something, but if it can't then to output something else instead, in my case, a message telling me what issue did not download using the print() command
- Now my sections look like this (note: this screenshot forgot the f in front of the except statement, I added the f before I actually ran it):
![Image](Images/Pasted%20image%2020261209113111.png)
- Minor issue: it skipped 1930 because I started from 1 and not 0, and I forgot to format the months correctly for the 1930s and 40s
- After all the corrections, this is what my code looked like:
![Image](Images/Pasted%20image%2020261209114129.png)
- This worked! Everything except the missing issue was successfully downloaded!
- It downloaded directly into my 5706 folder instead of my downloads folder because I forgot to set it up, but I just manually moved them over.
- Time taken from the first line of code written to getting working code: 2 hours and 51 minutes
- I now have 251 issues, because of the missing issue
### Step 5: Turning PDFs into Images
- The colab notebook Dr. Graham sent me OCRs images, not PDFs like I have right now
- The notebook only OCRs one page at a time, which, for 251 issues that are around 60 pages each, seems like an absolute nightmare, so I want to automate this somehow. 
- Preliminary thoughts: I want to split it into two sections, one for turning PDFs into images, and one for OCRing those images
- Step 5.1: make a new script in my scripts folder called morris_image_conversion.py and populate it with my code
- This is the base code that I'll be modifying
![Image](Images/Pasted%20image%2020261209124933.png)
- Step 5.1.1: Install pypdfium as instructed in the colab
	- I had to do this by launching vscode as administrator, or else it wouldn't work
- Step 5.1.2: I now want to loop through all the files that I downloaded in Step 4, turn all of the pages in each of those files into images using pdfium, then save those photos into my morris_images folder
- I also used this step to rename the month from 01 to 1 to make things easier for the future
- My code looks like this now:![Image](Images/Pasted%20image%2020261209131339.png)
- I ran this and it worked! It printed the name of every file that I got in Step 4.
- Next, I want to load the documents using code from the colab:
	- pdf = pdfium.PdfDocument(filename)
- I ran into errors because of the missing March 1927 issue, so I added a try except just like the previous section, and now it looks like this![Image](Images/Pasted%20image%2020261209132148.png)
- This worked without errors! It didn't do anything because all I asked it to do was call the files.
- Now I want to loop through all the pages of each file, so I will use this code from the colab as a base
- ![Image](Images/Pasted%20image%2020261209132415.png)
- This is what my full code now looks like, with comments explaining what I'm doing![Image](Images/Pasted%20image%2020261209133755.png)
- There were a lot of errors........
- The issue: it was trying to save items to a folder that doesn't exist
- There needs to be 251 folders because there are 251 magazine issues, and I don't want to do that by hand, so I used this tutorial: https://stackoverflow.com/questions/273192/how-do-i-create-a-directory-and-any-missing-parent-directories
- I added the following to my try statements:
	- Path(f"morris_images\MORRIS_19{year_{month}.mkdir(parents=True, exist_ok=True) 
		- There's a second curly bracket after the word year, however Obsidian automatically makes everything italicized if I add it in due to the underscore after it so I have left it out.
- Running that code made all the folders but the folders are empty
- Step 5.2: Fix Everything
- ![Image](Images/Pasted%20image%2020261209134532.png)
- This troubleshooting process took a very long time and involved making many small, small changes. The solution, however, was very large. I forgot to pip install pillow............
- After some more troubleshooting of small issues (removing slashes at weird spots), it finally worked, and this is what it looked like.![Image](Images/Pasted%20image%2020261209140014.png)
- It worked!
- It took 24 minutes to convert all the PDFs into images.
- I now have a file called morris_images that looks like this:
![Image](Images/Pasted%20image%2020261209142507.png)
- Inside these folders, it looks like this.
![Image](Images/Pasted%20image%2020261209142527.png)
### Step 6: OCR the Images
- I will be using the colab notebook as a base again
- I created a new file in the scripts folder titled morris_ocr_script.py
- I started by importing the five things from the top of the colab notebook (glob, os, gc, torch, and PIL Image)
- I already made the folder I want the transcriptions to go in in the pre-step procedure, so instead of creating an output directory I just set the output directory to morris_ocr, the file I already created
- The colab notebook looks at multiple files in the same folder, I want to look at all the files in all the folders, so I need to make another loop
- This is what my code looks like, it is very similar to colab, the changes are: I didn't have to make a directory because I already have one, I made a loop because I have multiple folders, and I used the pynative website (https://pynative.com/python-glob/) to globglob sort instead of the colab sorting because my files are named differently. I also changed the names of variables to something that made more sense to me.
- It ran correctly and told me how many pages are in each issue. I double checked some of these results just to make sure it was correct, and it was. 

![Image](Images/Pasted%20image%2020261209165712.png)

- Now I have to actually OCR the images.
- Using the colab as a base, this is what my code looks like:![Image](Images/Pasted%20image%2020261209171850.png)
- Pros: It worked!
- Cons: ![Image](Images/Pasted%20image%2020261212192108.png)
- IT IS SO SLOW. SO SO SLOW.
- The first page took 10 minutes to OCR, the next few pages took around 7 minutes each. On the eighth page of the first volume, it ran for about 30 minutes and without doing anything so I just killed the program.
- I tried to put all my code in a colab, which was able to actually OCR stuff (it wasn't as slow), but it still took around 90 minutes to OCR one issue of the magazine.
- I have 251 issues.

### Step 7: Reevaluate
- I did not have the time to wait for the 15 days/376.5 hours it would take to OCR all of the volumes, this meant I had to reevaluate what I was going to do.
- I sent my code to my partner, who has a better computer than I do, and asked him to run it on his PC.
	- Why not colab?
		- Colab has a maximum runtime, which means that I wouldn't be able to leave it running overnight, or while I'm at work or school, which vastly reduces the amount of time it can OCR.
- It took my partner's computer around 30 minutes per issue to OCR. This is faster, although still not amazing, but will allow me to work with more magazine issues than I would otherwise have.
- I've instead chosen to evaluate 21 issues instead of the 251. Using his PC, I OCR-ed the January issue of each year from 1925-1945.
	- This time range will allow for some analysis of change over time, but each issue is not fully representative of the full year. In a full project in which the timeline is longer and you were to be aware of the time constraints earlier, I encourage a full analysis, but that is just not possible for this assignment.
	- The data will be skewed towards certain topics as a result of this, but this will be discussed further on the analysis page.

### Step 8: Mallet
- Mallet is the first program that I will use to attempt to analyze the data, as I now have .md files for 21 issues of the magazine. 
- Step 7.1: installing mallet
	- I used the programminghistorian module for installing and using mallet: https://programminghistorian.org/en/lessons/topic-modeling-and-mallet
	- I followed the download instructions and it was largely very simple, the only difference is that I believe Windows has since been updated so the "System and Security" section of the Windows control panel has been renamed to just "System," but the contents are the same
	- As a separate note, this was the easiest to follow programminghistorian that I have encountered so far.
- Step 7.2: importing my data to mallet
	- I followed the programminghistorian tutorial again to do this
	- I made a folder in mallet called test_morris_data, and I copied and renamed my 1925 OCR file to TEST_MORRIS_TRANSCRIPTION_1925_1.txt (note that I also changed the file from a .md to .txt by just renaming the last characters/changing the extension), and put it in that folder. 
	- I started with a smaller sample size just to test out how mallet worked.
- Step 7.3: do something with the data
	- I cd-ed over to the test_morris_data in the command prompt, again following the tutorial about how to move around in mallet
	- I followed the "Your first topic model" section of the tutorial but replaced the word tutorial.mallet with test_morris_data
		- This didn't work, that was because the tutorial.mallet was the OUTPUT of the command I was trying to do, and the test_morris_data was my INPUT data
	- I did this command next, as outlined in the tutorial: bin\mallet import-dir --input test_morris_data --output test2_morris_data --keep-sequence --remove-stopwords
		- this created a file called test2_morris_data, which would be the output location for what I did
	- Then, to do something with my data, you need to train topics, so I entered this: bin\mallet train-topics  --input test2_morris_data
		- This used the output folder than I created in the previous step as my input to train topics
	- It looked like this![Image](Images/Pasted%20image%2020261210100212.png)
	- I then entered this command from the tutorial, replacing filenames with my filenames: bin\mallet train-topics  --input test2_morris_data --num-topics 20 --output-state topic-state.gz --output-topic-keys test2_morris_output_file.txt --output-doc-topics tutorial_compostion.txt
	- This is what my directory now looks like:![Image](Images/Pasted%20image%2020261210100414.png)
	- Step 7.4: do something with the data
		- For transparency, everything from this point onwards is done after the end-of-term meeting at Irene's, including all of the other files on this website.
		- Now that I understood how to use mallet, I want to put all of my data in.
		- In the mallet folder, I made a new folder called morris_data and put a copy of all my OCR-ed issues into it (I kept the originals in my original 5706 folder)
		- I entered this command: bin\mallet import-dir --input morris_data --output morris_output --keep-sequence --remove-stopwords
		- This made a new file in my directory called morris_output
		- Then I entered this command, based on the tutorial: bin\mallet train-topics --input morris_output --num-topics 20 --optimize-interval 20 --output-state topic-state.gz --output-topic-keys morris_data_file.txt --output-doc-topics morris_data_composition.txt
			- This opens my morris_output file, trains mallet to find 20 topics, outputs every word in my corpus into a compressed .gz file, outputs a text document showing me what the top key words are for each topic, and then outputs a text file indicating the breakdown, by percentage, of each topic; the optimize-interval is just to get better topics
		- The results of this still seemed somewhat gibberish-y, so I found an online mallet article which mentioned that I can use num-iterations to do more iterations which will create better results, and the default is 1000. I re-entered the same command as above but I added --num-iterations 2000 this time, and it looked like this:![Image](Images/Pasted%20image%2020261212140701.png)
		- It also gave me a spreadsheet that looked like this, showing the weight of each topic.![Image](Images/Pasted%20image%2020261212140537.png)
		- These results were still somewhat gibberish-y to me, and I want to filter out certain words because it doesn't yet feel like the results are helpful, although it is better than previous iterations.
		- Ultimately, due to difficulty with interpreting mallet results, I decided to switch tools.

### Step 9: Voyant
- https://voyant-tools.org/
- Mallet didn't seem to be the most useful to me, it didn't have many simple ways to create visualizations, and I had trouble sorting out the filters, so I'm now moving onto Voyant, which is, on all accounts, much more user-friendly.
- I first tried to import my files, but they have to be .txts, so I just made a copy of all of them and changed the extension from .md to .txt, and put them into a new folder I made in HIST5706 called morris_ocr_txt
- Issue: thinking about what words I want to filter out, and Morris is a hard one
	- Morris is the name of the magazine but also a car company, and I don't think any search of the word Morris will be representative because the name of the magazine will appear too much, although it does feel bad to filter out because it is almost certainly the most discussed car company.
- Note: it would be quite interesting to model these results with a magazine like Autocar, which covers a wide period of time. Our range here is 1925-1945, but the first big "boon" in car development and accessibility comes with the First World War, so Morris Owner doesn't cover that period. Autocar began in 1896, two years after the invention of the motorcar (or, the first internal combustion engined motorcar), and covers a wider breadth and more periods of intense innovation.
- Now that I've renamed everything, I uploaded all 21 issues to Voyant, and it popped up with this.![Image](Images/Pasted%20image%2020261212141759.png)
- Why wasn't I using this the whole time...
- I now want to remove certain words. The stoplist was set to auto, so I kept that auto and edited it to add some of my own stop words:
	- morris, archive, png, image, january, owner, contd, text, td, tr, time, div, side, make, course, used, just, image_1, quite, way, day, left, right, like, years, use, mr, said, end, year, hand, run, running, far, days, place, necessary, know, th, say, number, round, case, high, possible, fact, near, point, seen, away, taken, having, position, matter, present, set, come, half, recently, second, head, means, known, align, order, times, think, hill, open, main, let, given, ago, image_2, months, hour, shall, came, really, center
	- I found these words by going to the "Terms" tab on the top left, and browsing through the top terms, filtering out anything that I thought wasn't a representative or significant word within the top 200~ or so words
	- After filtering, this was the result:![Image](Images/Pasted%20image%2020261212195230.png)
	- This was another random generation of those terms which I prefer because there are more horizontal words, and I also really liked the placement of man right above the word motorists in the top middle.![Image](Images/Pasted%20image%2020261212150624.png)
- Now my data is set!
### Step 10: Making a Website with Pelican
- After I completed all of my writing, I set out to use Pelican to turn my github repository into a website, following this link: https://docs.getpelican.com/en/latest/install.html
- Pelican appears to be a website intended for people familiar with coding already, as step 1 just gives us a line of code without telling us where to put it.
- I opened my terminal /command prompt and entered: python3 -m pip install --user "pelican[markdown]"
	- This didn't work, so I retried the same command but just python instead of python3, and it worked.
- Then I cd-ed over to my HIST5706 folder I made at the start. In this folder I had a folder called website_md. I dropped one of the OCR .md files in there to test it out.
- Issue: Pelican has a making folders system, but I already formatted and made folders for my work
- Issue: the next step is to type pelican-quickstart into the command prompt, it does not work and says it is not recognized as a command. I tried again with python at the start, because this was the solution to the same issue with mallet, and it said no such file or directory existed.
- Did some troubleshooting with my partner. After trying to download pelican in command prompt, Windows powershell, and vscode, pelican never downloaded.
	- I looked in my scripts folder for python, and pelican wasn't there, but whenever I tried to download pelican, it said it already existed.
- Man.
![Image](Images/Pasted%20image%2020261213210600.png)
(not my image)
- I asked my partner to try it on his Windows PC, and all the steps just successfully worked. I'm not sure why they don't work on mine. This is what happens when I run pelican-quick-start
- ![Image](Images/Pasted%20image%2020261213212240.png)
- When I pip install pelican[markdown], however, it says everything is already installed. I don't know what to do at this point.![Image](Images/Pasted%20image%2020261213212332.png)
- I did pip uninstall pelican and then entered this command: python -m pip install "pelican[markdown]"
	- It told me everything was already installed. What.
- I did that exact command but did python -m pip uninstall "pelican[markdown]" then did the install command again, and it finally installed.
- I did pelican-quickstart again and it didn't work. This EXACT process worked on my partner's PC.![Image](Images/Pasted%20image%2020261213213003.png)
- This is what pelican-quickstart looks like for him:![Image](Images/Pasted%20image%2020261213213403.png)
- I am going to install the newest version of python because I have 3.11 and 3.15 is out. 
	- Oh my god 3.11 won't uninstall. If I press uninstall in the Windows add/remove programs it just does nothing.
- Typing python --version tells me my python is 3.11 even though I've downloaded 3.15, but typing py --version tells me 3.15. So, everywhere it tells me to type python, I will type py instead, such as: py -m pip install "pelican[markdown]"
- It worked!
- I kept following the instructions from this: https://docs.getpelican.com/en/latest/quickstart.html
- My website now looks like this:![Image](Images/Pasted%20image%2020261213214817.png)
## What Next?
- This project has transformed from an in-depth analysis of the Morris Owner magazine data into something more of a tutorial on how to perform your own analysis using the tools that I did, with some of my analysis at the end. A bit of a hybrid--50% tutorial, 50% analysis.
- Although I doubt anyone who does not personally know me will ever read this, I think that a lot of what I did here could be valuable and useful to other people, and so each section is written with an assumption that the reader does not know how to use the tools that I am discussing, and that they are interested in doing their own digital history, working with the same corpus that I am, or doing motorsport history.
- For this specific project, the next steps would be to OCR the remaining 230 issues of Morris Owner that we downloaded earlier, or go on to download the available issues from years that I did not include in my scope.