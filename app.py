# from flask import Flask, render_template, request, jsonify
# import nltk
# from nltk.tokenize import word_tokenize
# from nltk.corpus import stopwords
# from nltk.stem import WordNetLemmatizer
# import threading
# from dataset import AccountServices,BankandTransactions,Cards,Loans,CustomerSupport,BankPolicies,OnlineBanking,AtmServices

# app = Flask(__name__)

# # ---------------------- NLP utilities ----------------------
# lemmatizer = WordNetLemmatizer()
# try:
#     stop_words = set(stopwords.words('english'))
# except Exception:
#     # fallback until downloads finish
#     stop_words = set(["the","and","is","in","to","of","a","for","on"])

# from typing import List

# def preprocess(text: str) -> List[str]:
#     """Simple preprocessing: tokenize, lower, keep alpha, lemmatize, remove stopwords."""
#     tokens = []
#     try:
#         raw = word_tokenize(text.lower())
#     except Exception:
#         raw = text.lower().split()

#     for word in raw:
#         if word.isalpha():
#             lemma = lemmatizer.lemmatize(word)
#             if lemma not in stop_words:
#                 tokens.append(lemma)
#     return tokens

# # ---------------------- Search / Heuristic ----------------------

# from nltk.corpus import wordnet

# # ---------------------------------------------------
# # Expand keywords using WordNet synonyms
# # ---------------------------------------------------
# def expand_keywords(keyword_list):
#     expanded = set(keyword_list)

#     for word in keyword_list:
#         synsets = wordnet.synsets(word)
#         for syn in synsets:
#             for lemma in syn.lemmas():
#                 new_word = lemma.name().lower().replace("_", " ")
#                 expanded.add(new_word)

#     return list(expanded)


# # ---------------------------------------------------
# # Improved heuristic: weighted scoring
# # ---------------------------------------------------
# def heuristic(userTokens, intentKeywords):
#     score = 0

#     for token in userTokens:
#         if token in intentKeywords:

#             # Higher weight for exact keyword match
#             score += 2  

#         # Add low weight if token is a synonym (not exact)
#         else:
#             for kw in intentKeywords:
#                 if token in kw or kw in token:
#                     score += 1
#                     break

#     return score

# def greedy_best_first_search(graph, userTokens):
#     bestIntent = None
#     bestScore = 0
    
#     for intent, data in graph.items():
#         # Expand keywords (only once)
#         if "expanded" not in data:
#             data["expanded"] = expand_keywords(data["keywords"])
#         score = heuristic(userTokens, data["expanded"])
#         if score > bestScore:
#             bestScore = score
#             bestIntent = intent
#     # Threshold: avoid wrong matches
#     if bestScore < 2:   # You can adjust this
#         return None, 0
#     return bestIntent, bestScore

# # ---------------------- Helper ----------------------

# def exitSystem(text: str) -> bool:
#     exit=["exit","quit","bye","thanks","ok","got it","thank you"]
#     for word in exit:
#         if(text.strip().lower()==word):
#             return True 
#     return False 

# def isGreeting(text: str) -> bool:
#     greeting=["hi", "hello", "hey", "salam", "assalamualaikum", "good morning", "good evening", "good afternoon","greetings"]
#     for word in greeting:
#         if(text.strip().lower()==word):
#             return True 
#     return False 

# # ---------------------- Flask routes ----------------------

# @app.route('/')
# def index():
#     return render_template('chat.html')


# @app.route('/get_response', methods=['POST'])
# def get_response():
#     data = request.json
#     if not data or 'message' not in data:
#         return jsonify({"response": "Invalid request"}), 400

#     message = data['message']
#     category = data.get('category', 'account')  # default category

#     # select graph by category
#     graphs = {
#         'account': AccountServices,
#         'transactions': BankandTransactions,
#         'cards': Cards,
#         'loans': Loans,
#         'online': OnlineBanking,
#         'atm': AtmServices,
#         'policies': BankPolicies,
#         'support': CustomerSupport,
#     }

#     graph = graphs.get(category, AccountServices)

#     tokens = preprocess(message)
#     intent, score = greedy_best_first_search(graph, tokens)

#     if exitSystem(message):
#         return jsonify({"response": "Thank you for banking with us!"})
#     elif isGreeting(message):
#         return jsonify({"response": "Hello how i can help you?"})
#     elif score == 0 or intent is None:
#         reply = "Please ask relevant questions"
#         return jsonify({"response": reply})
#     else:
#         reply = graph[intent]['response']
#         return jsonify({"response": reply})


# if __name__ == '__main__':
#     app.run(debug=True, host = "127.0.0.1" , port = 5000)


from flask import Flask, render_template, request, jsonify
import json, os
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords, wordnet

from dataset import (
    AccountServices, BankandTransactions, Cards, Loans,
    CustomerSupport, BankPolicies, OnlineBanking, AtmServices
)

app = Flask(__name__)

# NLP Setup
lemmatizer = WordNetLemmatizer()
try:
    stop_words = set(stopwords.words('english'))
except:
    stop_words = {"the","and","to","is","in","a"}

def preprocess(text):
    try:
        words = word_tokenize(text.lower())
    except:
        words = text.lower().split()
    return [lemmatizer.lemmatize(w) for w in words if w.isalpha() and w not in stop_words]

# Expand Keywords With WordNet
def expand_keywords(keywords):
    expanded = set(keywords)
    for w in keywords:
        for syn in wordnet.synsets(w):
            for lemma in syn.lemmas():
                expanded.add(lemma.name().replace("_", " ").lower())
    return list(expanded)

# Heuristic
def heuristic(userTokens, intentKeywords):
    score = 0
    for t in userTokens:
        if t in intentKeywords:
            score += 2
        else:
            for kw in intentKeywords:
                if t in kw:
                    score += 1
    return score

def greedy_best_first_search(graph, tokens):
    bestIntent = None
    bestScore = 0
    for intent, data in graph.items():
        if "expanded" not in data:
            data["expanded"] = expand_keywords(data["keywords"])
        score = heuristic(tokens, data["expanded"])
        if score > bestScore:
            bestScore = score
            bestIntent = intent
    return (bestIntent, bestScore) if bestScore >= 2 else (None, 0)

# HELPERS
def exitSystem(text):
    return text.lower().strip() in ["exit", "quit", "bye", "ok", "thanks","thank you"]

def isGreeting(text):
    return text.lower().strip() in ["hi", "hello", "hey", "salam", "assalamualaikum", "good morning", "good evening", "good afternoon","greetings"]

# ---------------- Complaint Storage ----------------
COMPLAINT_FILE = "complaints.json"

def load_complaints():
    if not os.path.exists(COMPLAINT_FILE):
        return {}
    with open(COMPLAINT_FILE, "r") as f:
        return json.load(f)

def save_complaints(data):
    with open(COMPLAINT_FILE, "w") as f:
        json.dump(data, f, indent=4)

# ---------------- ROUTES ----------------

@app.route("/")
def index():
    return render_template("chat.html")

@app.route("/complaint")
def complaint_page():
    return render_template("complaint.html")

@app.route("/submit_complaint", methods=["POST"])
def submit_complaint():
    data = request.json
    name = data.get("name")
    issue = data.get("issue")
    contact = data.get("contact")

    complaints = load_complaints()

    complaint_id = str(len(complaints) + 1)
    complaints[complaint_id] = {
        "name": name,
        "issue": issue,
        "contact": contact,
        "status": "Pending"
    }

    save_complaints(complaints)

    return jsonify({"message": "Complaint submitted successfully!", "complaint_id": complaint_id})

@app.route("/track_complaint", methods=["POST"])
def track_complaint():
    cid = request.json.get("id")
    complaints = load_complaints()

    if cid in complaints:
        return jsonify({"found": True, "details": complaints[cid]})
    else:
        return jsonify({"found": False})

@app.route("/get_response", methods=["POST"])
def get_response():
    data = request.json
    message = data.get("message")
    category = data.get("category", "account")

    graphs = {
        "account": AccountServices,
        "transactions": BankandTransactions,
        "cards": Cards,
        "loans": Loans,
        "online": OnlineBanking,
        "atm": AtmServices,
        "policies": BankPolicies,
        "support": CustomerSupport,
    }

    graph = graphs.get(category, AccountServices)

    tokens = preprocess(message)
    intent, score = greedy_best_first_search(graph, tokens)

    if exitSystem(message):
        return jsonify({"response": "Thank you for contacting us!"})

    if isGreeting(message):
        return jsonify({"response": "Hello! How can I help you today?"})

    if not intent:
        return jsonify({"response": "I could not understand. Please ask again."})

    return jsonify({"response": graph[intent]["response"]})

if __name__ == "__main__":
    app.run(debug=True)
