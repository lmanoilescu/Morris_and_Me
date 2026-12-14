Title: Content Analysis
Date: 2026-12-14 14:25
URL: content_analysis
save_as: content_analysis.html

The analysis conducted here is based on the Voyant analysis found at this link: https://voyant-tools.org/?corpus=08714c1989a2bf2c26ecd8229f9cf799. Voyant doesn't keep the stopwords when you export data (or at least that link does not contain stopwords), so make sure to enter the stopwords below, or stopwords of your own, if you want to work with the same/similar parameters to me.

Voyant does not indefinitely keep data, if you are viewing this website at a later date and the link is expired, you can upload the data into Voyant yourself and get the same results. To do this, open Voyant and upload all of the files from the morris_ocr_txt file in the github repository for this project, which can be found on my profile: https://github.com/lmanoilescu.

Enter the following words on the stoplist, the stoplist can be found by pressing the second to the right option on this menu, which pops up when you hover over any of the sections in Voyant.![Image](Images/Pasted%20image%2020261213150119.png)

The stoplist is set to auto if you don't make any edits, you can edit the auto-filtered list and add the following words to achieve the same results that I did: morris, archive, png, image, january, owner, contd, text, td, tr, time, div, side, make, course, used, just, image_1, quite, way, day, left, right, like, years, use, mr, said, end, year, hand, run, running, far, days, place, necessary, know, th, say, number, round, case, high, possible, fact, near, point, seen, away, taken, having, position, matter, present, set, come, half, recently, second, head, means, known, align, order, times, think, hill, open, main, let, given, ago, image_2, months, hour, shall, came, really, center.

### Navigating Voyant

When you click the link above, or enter the data yourself, Voyant will begin it's analysis and your tab should look like this (the word cloud is randomly generated using the top X number of terms you select each time you reload the page, this image uses the top 50 terms)

![Image](Images/Pasted%20image%2020261213150736.png)

If you are ever confused about what a tool is or how it works, click the question mark icon in the top right of each section, and it will bring you to a page telling you how the tool works.

There are five sections:

(1) The top left section has the cirrus, terms, and links. Cirrus is the word clouds, terms is all of the words used in order of most frequent to least frequent, and has a graph showing the word's usage over time, and links shows the biggest links between various words. The size of words in the word cloud are in relation to the frequency that they appear in the corpus.

(2) The top middle section has the reader and TermsBerry. The reader is just every file in your corpus, and the TermsBerry shows the relationship between terms.

![Image](Images/Pasted%20image%2020261213151135.png)

This is an example of what the TermsBerry looks like. We can hover over the word "free," and Voyant tells us that the word appears 240 times, and each pink highlighted terms shows the collocate frequency for that term relative to the selected term. The collocate frequency is how often that term appears next to our selected term. In the above image, we can see that the most common word that appears next to the word "free," is the word "wheel." This might indicate that there are many listings for free wheels throughout the magazine. The most common terms are at the center and are the largest.

(3) The top right section shows trends and document terms. If you select a term by clicking on it in the terms page or in the word cloud, the trends tab will adjust to show the usage of that term across your corpus (in our case, over time). The document terms tab showcases the terms that appear in each file in your corpus, as well as a graph of the distribution of this term across each document.

Using the trends tab, here is an example of the usage of the word "great" across time. Please note that, due to OCR-ing constraints, only 21 issues of the magazine are available, the January issue of each year between 1925-1945. This means that these observations are not indicative of major concerns or discourse in each year. This can be seen in the prevalence of words such as "January," "winter," or "cold," which are likely only frequent due to using January issues.

![Image](Images/Pasted%20image%2020261213152352.png)

We can see that the word does not consistently appear throughout the issues. There is a large drop off beginning in the January 1941 issue, which makes sense as it coincides with the outbreak of the Second World War in Europe (but remember that this does not mean it must be the case, as this is only one issue from each year). If you click on any of the dots visible in the graph, it will open the "contexts" tab in the fifth section of the website, in which you can see every instance this word is used and the sentence it was used in. Here is all the instances of the word "great" and its contexts in the January 1945 issue.![Image](Images/Pasted%20image%2020261213152617.png)

(4) The bottom left section has a summary, documents, and phrases tab. The summary tab has basic information about your entire corpus. The documents tab has the list of files and basic information about each. The phrases tab has a list of phrases used in your corpus, which you can sort by count or length, and also see the frequency over time.

(5) The bottom right section has a contexts, bubblelines, and collocates section. The contexts tab show the contexts for each term as selected in the previous sections, with an example available above. The bubblelines tab showcases the usage of the term over time using bubbles that are larger or smaller depending on the frequency of the term throughout each issue. The collocates tab showcases which word the selected word appears most frequently beside.

![Image](Images/Pasted%20image%2020261213153744.png)

An example of the bubblelines tab and the word "great."

![Image](Images/Pasted%20image%2020261213153831.png)

An example of the collocates tab with the word "great." We can see that the three most common terms that the word appears next to is "deal," "road," and "britain."

As a general note, Voyant has a built in sentiment analyzer. This means that terms that the words program thinks are positive are highlighted with green, and terms that the program thinks are negative are highlighted in red. This is why the word "great" is highlighted in the above images. An example of the collocates tab with the word "petrol" is available below for comparison purposes.

![Image](Images/Pasted%20image%2020261213154133.png)

Finally, each section has it's own search bar, to search for specific terms using the tools that that section offers.
## Why Voyant?

Voyant, and other digital tools, provide avenues for historians to look at large corpuses of data in ways that are not possible, or extremely difficult and tedious, to do manually. They also provide visualizations of data that allow historians to make observations using data that would not otherwise be visible to us. Voyant is ultimately a tool for doing digital history that reveals trends, networks, and pieces of data that can be analyzed in congruency with manual primary or secondary source evidence.
## Basic Observations

This is a list of basic observations made from the data that Voyant gives us. This is not an in-depth analysis, and is not in an argumentative or narrative format.

Using the summary tab, we can see that this corpus has 21 documents, 650 014 total words, and 28 870 unique words. The longest document was the 1934 issue with 38 118 words, followed by the 1925, 1926, 1931, and 1945 issues. The shortest document was the 1943 issue with 16 995 words, followed by 1940, 1944, 1941, and 1942. 

The 1940s are generally underrepresented with the exception of 1945. This is something that we have to consider in our analysis and in the data, as not all of the issues contribute evenly to the total amount of text, and discourses that are present in these five issues will be less present in the terms tab, word clouds, and other tools that analyze frequency. There are various factors that these smaller issues sizes could be contributed. The first possibility is that the outbreak of war lead reduced members of the company, leading to smaller issues. Another possibility is the mergers and relaunches of the company that could indicate struggle within the early 1940s, with the magazine renaming itself to "New Outlook on Motoring" in 1945. This could also indicate why this year had a larger issue. 

The issues with the highest vocabulary density are 1940, 1943, 1944, and 1941. This could be attributed to the smaller issue sizes, but could also reflect changes in motoring culture and society. The First and Second World Wars were major periods of technological innovation, and increased vocabulary could reflect new innovations in motoring technology. Going further, an interesting analysis to be performed could be comparing what new terms are introduced during the 1940s. Right now, this is an analysis that is possible to do manually through parsing through the terms tab and viewing the frequency graphs, however I'm not sure if this is a feature Voyant offers or if it is possible to create a program to do this.

These are the 100 most common terms across the 21 issues: car, road, engine, miles, cars, good, great, water, oil, motor, petrol, speed, top, roads, small, motorist, work, style, clutch, london, traffic, man, driving, motoring, gear, oxford, bridge, driver, wheel, cowley, large, street, people, air, service, owners, best, winter, light, interesting, home, garage, town, british, drive, church, fitted, night, turn, war, view, wheels, free, control, cold, trouble, certain, rear, power, life, feet, radiator, brake, valve, m.p.h, pass, better, sir, short, interest, weather, battery, going, local, easy, starting, built, england, result, cylinder, body, look, spring, important, city, black, men, early, drivers, type, start, white, vehicles, transport, models, able, need, st.

The terms man (368), sir (214), and men all appear within the top 100 terms, while women (52), woman (75), and lady (67) are much less frequent. The words male (16) and female (12) appear similar amounts. Below are three graphs comparing the terms man and woman, men and women, and sir and lady.

![Image](Images/Pasted%20image%2020261214025255.png)
![Image](Images/Pasted%20image%2020261214025309.png)
![Image](Images/Pasted%20image%2020261214025323.png)

Looking at terms like m.p.h can be useful in looking at things like technological advancement and changing infrastructure over time. The reasoning behind this is due to some manual reading of the issues, where many mentions of the word m.p.h. are used in the context of discussing changing speed limits. The increase of speed limits can reflect how cars are getting faster and more advanced, as well as how roads and transit infrastructure is changing as society develops into a carscape. Using Voyant to view the contexts of the word m.p.h through the trends tab, we can also see that speed is used to discuss the new speeds that cars are increasingly able to reach, which reflects the same changes in regards to advancement and infrastructure. The other usage of the term appears in relation to driving manuals and handbooks, and discussing what speeds are appropriate to drive in various conditions. This analysis is another key moment to draw attention to the limit of scope, and how these magazines are not necessarily representative of their years. Below is an image of the trends graph for this term. Please note that this graph is not accurate in representing the total discourse in each year and is not representative of change over time, as it is disproportionately effected by the specific stories that each issue features.
![Image](Images/Pasted%20image%2020261213181822.png)
We can see that there is a large spike in 1938. We are looking at only one issue from 1938, and taking a look at the contexts page, we can see that, out of 20 mentions of m.p.h in this issue, 14 of them are all from the same article which discusses new speed records. Therefore, this issue is likely not representative of the whole of 1938, and it would be inaccurate to describe 1938 as a year in which many land speed records were broken as opposed to other years, as we lack the data to make those comparisons.

The word war appear rarely before 1940 where it then balloons, continuing to 1945, which aligns with the outbreak of war in Europe.
![Image](Images/Pasted%20image%2020261213184943.png)
In it's early appearances in the 1920s, the word appears next to a variety of concepts, such as referring back to the Great War, discussing war medals, and referring to the "petrol war." An interesting appearance occurs in the January 1936 issue, which seems to be the first appearance amongst the 21 documents that discusses the usage of cars in warfare and cars as more effective than horses.
![Image](Images/Pasted%20image%2020261213185333.png)
Snippet of excerpt from the reader tab, January 1936. As of 1940 onwards, the majority of mentions of the war is in reference to the Second World War.

We can also see indications of audience that go against some early hypotheses that I had about this data. I predicted that the magazine would start exclusively British, and expand to be more international and feature discourse, brands, and topics relevant to mainland Europe. This did not end up being the case. The first non-British city or country name to appear is the word France, which is the 724th most common word. Below is an image comparing the usage of the word London, the most common geographical location, to the word France.
![Image](Images/Pasted%20image%2020261213202146.png)
This can showcase how Morris Owner remained firmly grounded in British culture and society throughout this 21 year period, again accounting for the small corpus.

Words like small/large/big/little also appear. Spikes or trends upwards or downwards in these words could reflect changing fashions and styles, but in this case, the usage of all size-related words does not change over time and does not showcase any clear trend. This could be a consequence of the small data set used in this corpus, or there could just be no clear size-related trends. Secondary source research indicates that cars generally became smaller over time as a result of increasing accessibility and selling to middle-class buyers, but this is not reflected in the 21 issues we are analyzing here.![Image](Images/Pasted%20image%2020261213185818.png)

The spike in 1931 can be attributed to the inclusion of formatting data in this issue, in which the OCR describes an image that occurs on the page multiple times, as shown below.
![Image](Images/Pasted%20image%2020261214025921.png)

It's interesting to see the drop off in the frequency of the most common terms. The most common term, car, is used 2511 times, and used quite consistently throughout the 21 year period. The second term, road, is used 1610 times, and is common throughout but has a spike in 1926 and 1933. Due to the corpus size constraints, we can't make broad statements about these years, however, such as naming these years as moments of widening carscape infrastructure. The third most common term, engine, appears 922 times, and is generally static in it's frequency before a spike in the 1940s.![Image](Images/Pasted%20image%2020261213190205.png)
Although these three terms are our top three most frequent words, the graph above can showcase the gap between each of these top three. If we add our next two most common words, cars and good, the discrepancy becomes more clear. The most common term, car, is clearly visible, the second term, road, is visible but has muddier areas, and the next three most common terms all blend together in frequency.![Image](Images/Pasted%20image%2020261213190329.png)

The words winter, cold, and January appear among the more common words. This is almost certainly a result of the dataset that I am using, being January issues. I believe that if you were to expand the corpus to include all twelve months, these words would disappear.

Voyant also shows us the most unique/distinctive terms in each issue, although these are less useful because they lack the filtering abilities that our cirrus and terms page have, which means that words involved in the formatting and html of the issues appears more frequently.
![Image](Images/Pasted%20image%2020261212152625.png)
What happened in 1936 and why does the word nipple appear seventeen times in 1928...

(In 1936, there is an advertisement entirely in Japanese at the end of the issue. In 1928, there is an article discussing "Enots nipples," a car part that is found on some older British cars. These are generally called zerks today.)

One option for taking this research a step further could be do perform a sentiment analysis, however sentiment analysis does raise some issues of its own (how to decide what word is considered positive/negative/other values, and who is the one making those decisions?). Doing a sentiment analysis on various words, such as speed, women, war, London, or whatever is relevant to your research, can show the contexts that this word is used in, if these topics are spoken about positively or negatively, and other information depending on the sentiment analysis program being used.
## Conclusions: What Does the Data Tell Us?

The size of the corpus that this project deals with isn't large or expansive enough to make any definitive claims about change over time within motoring technologies or motoring discourses in Britain between 1925-1945. What it can do, however, is give a glimpse into how digital tools can be used to analyze change over time, and begin hinting at possible trends within this corpus.

Returning to my three early hypotheses, (1) increasing women over time, (2) expanding geographically over time, and (3) increasing car brands over time, none of these three things came true in the analysis that these 21 issues provided. However, as we've seen with specific issues and the impact a single article can have, this doesn't necessarily mean that these hypotheses are entirely untrue. Based on analysis from the data available to us in Voyant, I feel confident in determining that it is likely that a magazine made for the Morris car company deals with Morris cars, and that the have a primarily British audience and consumer base. My expanding women's theory, however, could still prove fruitful if you analyzed a larger corpus of data. As we saw with women's analysis, the terms do not contain any spikes in trend, and any spikes that were to occur would not be representative of that year in motoring. That is to say, the data that I used is not sufficient to make conclusive claims about women in motoring, international motoring as visible in this magazine, or a variety of car brands over time, although I personally feel more confident about two of these topics than the third.

In answering the question of what the data can tell us, I believe the collocates and the TermsBerry tabs are the most useful. For very common terms, such as engine, petrol, great, or British, a manual analysis using the data from Voyant can show us that these terms are used consistently next to the same other terms, which indicates the contexts that they are used in. This alone does not draw us to any conclusions about the significance of these words or what discourses surrounded them, but opens the door for further forms of analysis. Using the contexts tab, a further analysis could extract all the contexts of each term, ideally across the full magazine and not the limited issues featured here, and track those dominant discourses over time. One method of doing this using Voyant would be to extract all sentences or paragraphs that surround the term and place them into one document, and upload that document into Voyant.

Unrelated to an analysis of the data, Voyant and digital tools can also be beneficial to use as in-depth searching methods. If you are searching for one specific term within a corpus, and that document has OCR, you can ctrl + F to find all instances of that word. This method requires significant manual combing, pattern recognition, and tedious tracking from the researcher, however. If you upload that corpus into Voyant, you can search for that same term through Voyant's tools, which automates processes of collocation, trends over time (or over whatever factor your research looks at), and word frequencies, which could indicate the most common terms that appear next to your selected term. 

To conclude: this corpus of data is too small to form any definitive conclusions, see any usable trends, or analyze the relationships and networks between words effectively. This does not mean that this project was useless, however. The analysis performed, data created, and scripts written provide a meaningful basis for further research, and call for new possibilities of what can be done in the world of motorsport research, working with periodicals in historical research, and ways to use various digital tools to analyze data.