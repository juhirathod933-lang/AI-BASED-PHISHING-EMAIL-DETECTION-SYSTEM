"""
Create folder structure for A1-Based Phishing Email Detection System
"""

import os

def create_project_structure():
    """Create all necessary directories for the project"""
    
    folders = [
        'dataset',
        'reports',
        'static',
        'models'
    ]
    
    for folder in folders:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"✅ Created folder: {folder}")
        else:
            print(f"📁 Folder already exists: {folder}")
    
    print("\n🎉 Folder structure created successfully!")

if __name__ == "__main__":
    create_project_structure()