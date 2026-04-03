def scan_message():
    print("---🛡️Welcome to the Message Scanner🛡️---")
    print("Paste the message you received below to check for risks.\n")
    

    user_message = input("Message Text: ").lower()
    
    
    red_flags = [
        "lottery", "winner", "cash prize", "urgent", "account blocked", 
        "verify kyc", "click here", "gift card", "bank", "suspicious"
    ]
    
    found_flags = []
    risk_score = 0


    for word in red_flags:
        if word in user_message:
            found_flags.append(word)
            risk_score += 1


    print("\n--- 🔎 Scanning Results ---")
    
    if risk_score >= 3:
        print(f"🚨 HIGH RISK: Found {risk_score} scam indicators!")
        print(f"Common triggers found: {', '.join(found_flags)}")
        print("ADVICE: Do not click any links. Delete this message immediately.")
        
    elif 1 <= risk_score < 3:
        print(f"⚠️ CAUTION: This message looks a bit suspicious.")
        print(f"Triggers detected: {', '.join(found_flags)}")
        print("ADVICE: Verify the sender before taking any action.")
        
    else:
        print("✅ SAFE: No common fraud patterns detected.")
        print("ADVICE: Still stay alert, but this message looks okay.")


if __name__ == "__main__":
    scan_message()
