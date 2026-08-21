# ---------------------- Knowledge graphs (example subsets) ----------------------

AccountServices = {
    "account_opening": {
        "keywords": ["open", "create", "new", "apply"],
        "response": "To open an account, visit your nearest branch with your CNIC and one passport-size photo."
    },

    "account_closure": {
        "keywords": ["close", "terminate", "shutdown", "deactivate"],
        "response": "To close your account, submit an account closure form at any branch."
    },

    "account_types": {
        "keywords": ["types", "kind", "student", "business", "asaan"],
        "response": "We offer Savings, Current, Business, Student, and Asaan Accounts."
    },

    "account_statement": {
        "keywords": ["statement", "pdf", "download", "print"],
        "response": "You can download your account statement from the mobile app or get one printed at the branch."
    }
}

BankandTransactions = {
    "balance_inquiry": {
        "keywords": ["balance", "check", "available"],
        "response": "You can check your balance on the mobile app, ATM, or by calling the helpline."
    },

    "mini_statement": {
        "keywords": ["mini", "recent", "history"],
        "response": "Your mini-statement is available at ATM or the bank mobile application."
    },

    "transaction_failed": {
        "keywords": ["failed", "declined", "error", "unsuccessful"],
        "response": "If your transaction failed, it will be reversed within 24 hours automatically."
    },

    "unauthorized_transaction": {
        "keywords": ["unauthorized", "unknown", "suspicious", "fraud"],
        "response": "Please call the helpline immediately. We will block your account temporarily."
    }
}


Cards={
    "lost_card": {
        "keywords": ["lost", "block", "stolen", "missing"],
        "response": "Your card has been blocked. Please visit the branch to issue a replacement."
    },
    "card_activation": {
        "keywords": ["activate","get","reactivate"],
        "response": "You can activate your debit or credit card using the bank mobile app."
    },
    "card_limit_increase": {
        "keywords": ["increase", "limit", "spending"],
        "response": "Credit card limit increases are based on your income proof and usage history."
    },
    "card_charges": {
        "keywords": ["fees", "charges", "annual", "debit", "credit"],
        "response": "Annual charges vary by card type. Please check the fees section on our website."
    },
    "atm_pin_reset": {
        "keywords": ["reset", "forgot", "change", "pin"],
        "response": "If you forgot your ATM PIN, you can reset it through the mobile app or by visiting your nearest branch."
    },
    "atm_card_expired": {
        "keywords": ["expired", "renew", "expiry", "replacement"],
        "response": "If your ATM card has expired, you can request a replacement card at any branch."
    },
    "atm_card_types": {
        "keywords": ["types","kind","offer","available"],
        "response": "We are offering visa card, debit card and master card"
    }
}

Loans={
    "loan_info": {
        "keywords": ["interest", "apply", "rate", "information", "requirements"],
        "response": "Our loan interest starts at 18%. CNIC, salary slip, and bank statement are required."
    },
    "auto_loan": {
        "keywords": ["car", "auto", "vehicle"],
        "response": "Auto loans are available with flexible installments up to 5 years."
    },
    "home_loan": {
        "keywords": ["home", "house", "mortgage"],
        "response": "Home loans up to 20 years with low markup are available."
    },
    "personal_loan": {
        "keywords": ["personal", "salary", "urgent"],
        "response": "Personal loans up to PKR 3,000,000 are available based on salary verification."
    },
    "loan_repayment": {
        "keywords": ["repay", "complete", "payment", "due"],
        "response": "Loan installments can be paid via ATM, app, or bank counter."
    },
    "loan_policy": {
        "keywords": ["steps", "policies","rules", "eligibility"],
        "response": "Loan approval depends on income verification, credit score, and employment status."
    },
    "loan_types": {
        "keywords": ["types","kind","offer"],
        "response": "We offer personal loans, auto mobile loans and urgent loans"
    }
}

OnlineBanking={
     "mobile_app_help": {
        "keywords": ["app", "mobile", "error", "issue","help"],
        "response": "Please reinstall the app and ensure your phone number is registered with the bank."
    },
    "forgot_password": {
        "keywords": ["forgot", "password", "login", "reset"],
        "response": "Click 'Forgot Password' in the app and verify using your CNIC and OTP."
    },
    "fund_transfer": {
        "keywords": ["transfer", "send", "money", "ibft"],
        "response": "You can transfer money to any bank via IBFT using the mobile app or ATM."
    },
    "online_banking_registration": {
        "keywords": ["register", "internet", "banking"],
        "response": "Register using your account number and CNIC on our digital banking portal."
    }
}

AtmServices={
    "atm_withdrawal": {
        "keywords": ["withdraw", "get","take","transaction"],
        "response": "You can withdraw cash at any ATM in the 1LINK network."
    },
    "atm_out_of_service": {
        "keywords": ["service", "down", "not","working","faulty"],
        "response": "Please try other atms. We have notified our maintenance team."
    },
    "atm_card_blocked": {
        "keywords": ["unblock","reactivate","reissue"],
        "response": "If your ATM card is blocked, please contact customer support to unblock or reissue the card."
    },
    "atm_balance_inquiry": {
        "keywords": ["check","see"],
        "response": "You can check your balance at any ATM by selecting the 'Balance Inquiry' option."
    },
    "atm_cash_not_received": {
        "keywords": ["cash", "not", "received","issue"],
        "response": "Amount will be reversed automatically within 24 hours."
    }
}

BankPolicies={
    "timings": {
        "keywords": ["timing", "hours", "open", "close"],
        "response": "Bank timings are 9:00 AM to 5:00 PM (Monday to Friday)."
    },
    "documents_required": {
        "keywords": ["documents", "required", "need", "cnic"],
        "response": "CNIC and proof of income are required depending on the service."
    },
    "zakat_info": {
        "keywords": ["zakat", "deduction", "nisab"],
        "response": "Zakat is deducted based on the government-declared Nisab rate annually."
    },
    "loan_policy": {
        "keywords": ["loan", "rules", "eligibility"],
        "response": "Loan approval depends on income verification, credit score, and employment status."
    }
}

CustomerSupport={
    "complaint_registration": {
        "keywords": ["complaint", "issue", "report", "problem"],
        "response": "You can file a complaint through our helpline or use the complaint section below."
    },
    "branch_locator": {
        "keywords": ["branch", "near", "location"],
        "response": "Use our mobile app's branch locator to find the nearest branch."
    },
    "helpline_number": {
        "keywords": ["call", "contact", "number", "helpline"],
        "response": "You can call our helpline at 111-000-123 for assistance."
    },
    "iban_generate": {
        "keywords": ["iban", "generate", "account number"],
        "response": "You can generate your IBAN using the IBAN Generator available on our website."
    },
    "exchange_rate": {
        "keywords": ["dollar", "rate", "exchange", "currency"],
        "response": "Today's exchange rates are available on the bank's website homepage."
    },
    "remittance_info": {
        "keywords": ["remit", "western union", "moneygram", "international"],
        "response": "We support remittances through Western Union, MoneyGram, and RIA."
    }
}