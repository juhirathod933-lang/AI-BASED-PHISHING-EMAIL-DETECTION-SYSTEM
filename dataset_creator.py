"""
Dataset Creator for AI-Based Phishing Email Detection System
Creates a sample dataset for training and testing
"""

import pandas as pd
import random
import os

def create_sample_dataset(size=1000):
    """
    Create a sample phishing email dataset
    
    Args:
        size (int): Number of samples to generate
    
    Returns:
        pd.DataFrame: Generated dataset
    """
    
    print(f"📊 Creating dataset with {size} samples...")
    
    # Phishing email templates
    phishing_templates = [
        "URGENT: Your {company} account has been suspended! Click {link} to verify your identity immediately.",
        "Dear customer, we detected unusual activity on your {company} account. Please confirm your details {link}",
        "SECURITY ALERT: Your {company} password has been compromised. Reset now: {link}",
        "Your {company} payment has failed. Update billing info: {link}",
        "Congratulations! You've won ${amount}. Claim your prize: {link}",
        "Account Verification Required: Click {link} to avoid permanent suspension",
        "Fwd: Important security update from {company} - Action required immediately {link}",
        "Your {company} account will be closed. Restore access: {link}",
        "Unusual login attempt detected from unknown device. Verify your identity {link}",
        "Your {company} subscription expires today. Renew now to avoid service interruption {link}",
        "⚠️ FINAL WARNING: Your account will be deleted within 24 hours. Save your account {link}",
        "Dear User, We need to verify your email address. Click here: {link}",
        "Your PayPal account has been limited. Restore access: {link}",
        "Important: Your mailbox is full. Increase storage: {link}",
        "FedEx Delivery Failed - Reschedule delivery: {link}"
    ]
    
    # Safe email templates
    safe_templates = [
        "Hi {name}, here's the report you requested. Let me know if you need any changes.",
        "Team meeting scheduled for {date} at {time}. Please confirm your attendance.",
        "Your {company} statement is ready. Log in to your account to view it securely.",
        "Reminder: Project deadline is {date}. Let me know if you need extensions.",
        "Newsletter: Top 5 tips for improving productivity this week.",
        "Thank you for your purchase! Your order #{order} has been confirmed.",
        "Your appointment with {doctor} is confirmed for {date} at {time}.",
        "Weekly progress report attached. Please review by {date}.",
        "Team lunch on Friday at 1 PM. RSVP by {date}.",
        "Your password has been updated successfully. If this wasn't you, contact support.",
        "Meeting minutes from today's discussion are attached.",
        "HR: Your leave request has been approved.",
        "IT Department: System maintenance scheduled for Sunday.",
        "Your monthly bill is now available online.",
        "Welcome to the team! Here's your onboarding schedule."
    ]
    
    # Companies and services
    companies = ["PayPal", "Amazon", "Netflix", "Bank of America", "Chase", "Apple", "Microsoft", "Google", "Facebook", "Instagram", "Wells Fargo", "Discover"]
    
    # Links for phishing (suspicious)
    phishing_links = [
        "http://fake-verify.com/login",
        "http://secure-account.net/verify",
        "http://confirm-identity.org",
        "http://account-update.xyz/login",
        "http://paypal-secure-verify.com",
        "http://amazon-account-alert.net",
        "http://netflix-verify-account.com",
        "http://bank-alert-secure.com",
        "http://verify-account-fast.com",
        "http://secure-login-verify.net"
    ]
    
    # Safe links
    safe_links = [
        "https://paypal.com/login",
        "https://amazon.com/account",
        "https://netflix.com/verify",
        "https://bankofamerica.com",
        "https://chase.com",
        "https://apple.com/id",
        "https://microsoft.com/account",
        "https://google.com/security"
    ]
    
    data = []
    
    for i in range(size):
        # Determine if phishing or safe (balanced dataset)
        if i < size // 2:
            # Phishing email
            template = random.choice(phishing_templates)
            company = random.choice(companies)
            link = random.choice(phishing_links)
            amount = random.randint(100, 10000)
            
            email_text = template.format(company=company, link=link, amount=amount)
            
            # Add more suspicious elements for realism
            if random.random() > 0.6:
                email_text += " DO NOT IGNORE! Immediate action required!"
            
            if random.random() > 0.7:
                email_text += f"\n\nClick here to verify: {random.choice(phishing_links)}"
            
            if random.random() > 0.8:
                email_text += "\n\nFailure to comply will result in account termination."
            
            label = "phishing"
        else:
            # Safe email
            template = random.choice(safe_templates)
            name = random.choice(["John", "Jane", "Mike", "Sarah", "David", "Lisa", "Robert", "Emily"])
            date = f"{random.randint(1,28)}/{random.randint(1,12)}/2024"
            time = f"{random.randint(9,17)}:00"
            company = random.choice(companies)
            order = random.randint(10000, 99999)
            doctor = random.choice(["Dr. Smith", "Dr. Jones", "Dr. Wilson", "Dr. Brown"])
            
            email_text = template.format(name=name, date=date, time=time, company=company, 
                                       order=order, doctor=doctor)
            
            # Add safe links occasionally
            if random.random() > 0.8:
                email_text += f"\n\nView online: {random.choice(safe_links)}"
            
            label = "safe"
        
        data.append({
            'text': email_text,
            'label': label
        })
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Shuffle the dataset
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    return df

def main():
    """Generate and save the dataset"""
    
    print("="*60)
    print("🛡️ A1-Based Phishing Email Detection System")
    print("Dataset Creator")
    print("="*60)
    print()
    
    # Create dataset directory if not exists
    os.makedirs('dataset', exist_ok=True)
    
    # Create dataset
    df = create_sample_dataset(1000)
    
    # Display info
    print("\n📊 Dataset Statistics:")
    print(f"   Total samples: {len(df)}")
    print(f"   Columns: {df.columns.tolist()}")
    print(f"\n📈 Class Distribution:")
    print(df['label'].value_counts())
    
    # Save to CSV
    csv_path = 'dataset/phishing_emails.csv'
    df.to_csv(csv_path, index=False)
    
    print(f"\n💾 Dataset saved to: {csv_path}")
    
    # Display samples
    print("\n" + "="*60)
    print("📧 Sample Phishing Email:")
    print("-" * 60)
    phishing_sample = df[df['label'] == 'phishing'].iloc[0]['text']
    print(phishing_sample)
    
    print("\n" + "="*60)
    print("✅ Sample Safe Email:")
    print("-" * 60)
    safe_sample = df[df['label'] == 'safe'].iloc[0]['text']
    print(safe_sample)
    
    print("\n" + "="*60)
    print("🎉 Dataset creation completed successfully!")
    print("="*60)
    
    return df

if __name__ == "__main__":
    main()