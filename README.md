# Bank Customer Support Chatbot

An NLP-based customer support chatbot developed using Python, Flask and NLTK.

The chatbot allows customers to ask questions about different banking services and provides automated responses based on keyword matching, WordNet synonym expansion and a Greedy Best-First Search approach.

## Features

- Account Services
- Balance & Transactions
- Card Services
- Loan Information
- Online Banking
- ATM Services
- Bank Policies
- Customer Support
- Complaint Submission
- Complaint Tracking
- NLP-based query preprocessing
- WordNet synonym expansion
- Heuristic-based intent matching
- Flask REST API
- Web-based chatbot interface
- Bootstrap UI

## NLP Approach

The chatbot processes the user's message using:

1. Tokenization
2. Lowercase conversion
3. Stop-word removal
4. Lemmatization
5. WordNet synonym expansion
6. Keyword matching
7. Weighted heuristic scoring
8. Greedy Best-First Search

The system selects the intent with the highest score and returns the corresponding response.

## Technologies Used

- Python
- Flask
- NLTK
- HTML
- CSS
- JavaScript
- Bootstrap
- JSON

## Project Structure

bank-customer-support-chatbot/
│
├── app.py
├── dataset.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── chat.html
│   └── complaint.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── data/
    └── complaints.json