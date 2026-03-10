# AI-Resume-Analyzer
AI Resume Analyzer using NLP and Machine Learning

# AI Resume Analyzer

AI Resume Analyzer is a web application that analyzes resumes and compares them with a given job description. It extracts skills from the resume using Natural Language Processing (NLP) and calculates a match score to help job seekers improve their resumes.

------------------------------------------------------------

Features

• Upload Resume in PDF format  
• Extract skills from resume using NLP  
• Compare resume with job description  
• Calculate resume-job match score  
• Identify missing skills  
• Provide suggestions to improve resume  
• Visualize results using charts  

------------------------------------------------------------

Tech Stack

Backend  
Python  
Flask  

Natural Language Processing  
SpaCy  

Machine Learning  
TF-IDF Vectorization  
Cosine Similarity  

Frontend  
HTML  
CSS  
Bootstrap  

Visualization  
Matplotlib  

------------------------------------------------------------

Project Structure

AI-Resume-Analyzer

app.py  
skills.txt  
requirements.txt  

templates/  
   index.html  

static/  
   chart.png  

uploads/

------------------------------------------------------------

Installation

Clone the repository

git clone https://github.com/pallaviaddanki/AI-Resume-Analyzer.git

Go to project folder

cd AI-Resume-Analyzer

Install dependencies

pip install -r requirements.txt

Download NLP model

python -m spacy download en_core_web_sm

Run the application

python app.py

Open in browser

http://127.0.0.1:5000

------------------------------------------------------------

How It Works

1. User uploads a resume in PDF format  
2. The system extracts text from the resume  
3. Skills are identified using NLP techniques  
4. Job description is compared with resume using TF-IDF and cosine similarity  
5. A match score is generated  
6. Missing skills and suggestions are displayed  

------------------------------------------------------------

Future Improvements

• AI-powered resume suggestions  
• ATS compatibility scoring  
• Resume section analysis  
• Job role recommendation  
• Support for DOCX and TXT resumes  

------------------------------------------------------------

Author

Pallavi Addanki  
GitHub: https://github.com/pallaviaddanki
