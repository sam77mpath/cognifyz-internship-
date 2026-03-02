import re

def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("❌ At least 8 characters required")

    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("❌ Add at least one uppercase letter")

    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("❌ Add at least one lowercase letter")

    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("❌ Add at least one digit")

    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1
    else:
        feedback.append("❌ Add at least one special character")

    levels = {5: "💪 Strong", 3: "⚠️ Moderate", 0: "🔴 Weak"}
    strength = next(v for k, v in levels.items() if score >= k)

    print(f"\nPassword Strength: {strength} ({score}/5)")
    for f in feedback:
        print(f)

password = input("Enter a password: ")
check_password_strength(password)