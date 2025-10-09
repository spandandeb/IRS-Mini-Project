#!/usr/bin/env python3
"""
Database initialization script for Personal Library Search Engine
This script initializes the book database in the root folder
"""

import os
import json
from csv_data_loader import csv_data_loader

def initialize_database():
    """Initialize the book database in the root folder"""
    print("=" * 60)
    print("Personal Library Search Engine - Database Initialization")
    print("=" * 60)
    
    # Check if database already exists
    if os.path.exists("books_database.json"):
        print("Database already exists: books_database.json")
        with open("books_database.json", 'r', encoding='utf-8') as f:
            data = json.load(f)
        print(f"   Contains {len(data)} books")
        
        response = input("\nDo you want to refresh the database? (y/N): ").lower()
        if response == 'y':
            print("\nRefreshing database...")
            books = csv_data_loader.refresh_data()
        else:
            print("Using existing database")
            books = data
    else:
        print("Initializing new database...")
        books = csv_data_loader.load_data()
    
    print(f"\nDatabase initialized successfully!")
    print(f"   Location: {os.path.abspath('books_database.json')}")
    print(f"   Total books: {len(books)}")
    
    # Show sample of categories
    categories = list(set(book['category'] for book in books))
    print(f"   Categories: {', '.join(categories[:5])}{'...' if len(categories) > 5 else ''}")
    
    # Show sample of authors
    authors = list(set(book['author'] for book in books))
    print(f"   Authors: {len(authors)} unique authors")
    
    print("\nYou can now run the application with: python app.py")
    print("=" * 60)

if __name__ == "__main__":
    try:
        initialize_database()
    except KeyboardInterrupt:
        print("\n\nDatabase initialization cancelled by user")
    except Exception as e:
        print(f"\nError initializing database: {e}")
        print("The application will use sample data instead.")
