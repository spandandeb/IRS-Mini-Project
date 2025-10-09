import os
import json
import csv
from typing import List, Dict

class CSVDataLoader:
    def __init__(self, csv_file: str = "books.csv"):
        self.csv_file = csv_file
        self.database_file = "books_database.json"
        
    def load_sample_data(self) -> List[Dict]:
        """Load a sample of books data for testing when CSV is not available."""
        sample_books = [
            {
                "id": 1,
                "title": "The Great Gatsby",
                "author": "F. Scott Fitzgerald",
                "year": 1925,
                "category": "Fiction",
                "tags": ["classic", "american", "literature"],
                "description": "A classic American novel set in the Jazz Age, following the mysterious Jay Gatsby and his obsession with the beautiful Daisy Buchanan.",
                "rating": 3.9,
                "pages": 180
            },
            {
                "id": 2,
                "title": "To Kill a Mockingbird",
                "author": "Harper Lee",
                "year": 1960,
                "category": "Fiction",
                "tags": ["classic", "american", "social justice"],
                "description": "A gripping tale of racial injustice and childhood innocence in the American South during the 1930s.",
                "rating": 4.3,
                "pages": 281
            },
            {
                "id": 3,
                "title": "1984",
                "author": "George Orwell",
                "year": 1949,
                "category": "Fiction",
                "tags": ["dystopian", "political", "classic"],
                "description": "A dystopian social science fiction novel about totalitarian control and surveillance in a world where independent thinking is a crime.",
                "rating": 4.2,
                "pages": 328
            },
            {
                "id": 4,
                "title": "Pride and Prejudice",
                "author": "Jane Austen",
                "year": 1813,
                "category": "Fiction",
                "tags": ["romance", "classic", "british"],
                "description": "A romantic novel that critiques the British landed gentry of the early 19th century through the relationship between Elizabeth Bennet and Mr. Darcy.",
                "rating": 4.3,
                "pages": 432
            },
            {
                "id": 5,
                "title": "The Catcher in the Rye",
                "author": "J.D. Salinger",
                "year": 1951,
                "category": "Fiction",
                "tags": ["coming-of-age", "american", "classic"],
                "description": "A coming-of-age story following teenager Holden Caulfield as he navigates the complexities of adolescence and society.",
                "rating": 3.8,
                "pages": 277
            }
        ]
        return sample_books
    
    def process_csv_data(self, csv_file: str) -> List[Dict]:
        """Process the CSV file and convert to our format."""
        books = []
        
        try:
            with open(csv_file, 'r', encoding='utf-8') as file:
                csv_reader = csv.DictReader(file)
                
                for idx, row in enumerate(csv_reader):
                    if idx >= 1000:  # Limit to first 1000 books for performance
                        break
                    
                    # Extract and clean data
                    title = row.get('title', 'Unknown Title').strip()
                    author = row.get('authors', 'Unknown Author').strip()
                    
                    # Handle multiple authors (take first one)
                    if '/' in author:
                        author = author.split('/')[0].strip()
                    
                    # Extract year from publication date
                    year = 2000  # default
                    pub_date = row.get('publication_date', '')
                    if pub_date:
                        try:
                            # Try to extract year from various date formats
                            if '/' in pub_date:
                                year = int(pub_date.split('/')[-1])
                            elif '-' in pub_date:
                                year = int(pub_date.split('-')[0])
                        except:
                            year = 2000
                    
                    # Get rating
                    rating = 0.0
                    try:
                        rating = float(row.get('average_rating', 0))
                    except:
                        rating = 0.0
                    
                    # Get pages
                    pages = 0
                    try:
                        pages = int(row.get('num_pages', 0))
                    except:
                        pages = 0
                    
                    # Create category based on title/author patterns
                    category = self._determine_category(title, author)
                    
                    # Create tags
                    tags = self._create_tags(title, author, category)
                    
                    # Create description
                    description = f"A book by {author}. {title} is a {category.lower()} work."
                    
                    book = {
                        "id": idx + 1,
                        "title": title,
                        "author": author,
                        "year": year,
                        "category": category,
                        "tags": tags,
                        "description": description,
                        "rating": rating,
                        "pages": pages
                    }
                    books.append(book)
            
            return books
            
        except Exception as e:
            print(f"Error processing CSV data: {e}")
            return []
    
    def _determine_category(self, title: str, author: str) -> str:
        """Determine book category based on title and author patterns."""
        title_lower = title.lower()
        author_lower = author.lower()
        
        # Fiction categories
        if any(word in title_lower for word in ['harry potter', 'magic', 'wizard', 'fantasy']):
            return "Fantasy"
        elif any(word in title_lower for word in ['space', 'galaxy', 'robot', 'future', 'sci-fi']):
            return "Science Fiction"
        elif any(word in title_lower for word in ['mystery', 'detective', 'crime', 'murder']):
            return "Mystery"
        elif any(word in title_lower for word in ['love', 'romance', 'heart']):
            return "Romance"
        elif any(word in title_lower for word in ['war', 'battle', 'soldier', 'military']):
            return "War"
        elif any(word in title_lower for word in ['history', 'historical', 'ancient']):
            return "History"
        elif any(word in title_lower for word in ['business', 'management', 'leadership']):
            return "Business"
        elif any(word in title_lower for word in ['cook', 'recipe', 'food', 'kitchen']):
            return "Cooking"
        elif any(word in title_lower for word in ['art', 'painting', 'design', 'creative']):
            return "Art"
        elif any(word in title_lower for word in ['health', 'medical', 'doctor', 'medicine']):
            return "Health"
        else:
            return "Fiction"
    
    def _create_tags(self, title: str, author: str, category: str) -> List[str]:
        """Create tags based on title, author, and category."""
        tags = [category.lower()]
        
        title_lower = title.lower()
        author_lower = author.lower()
        
        # Add genre-specific tags
        if 'harry potter' in title_lower:
            tags.extend(['magic', 'young adult', 'adventure'])
        elif 'hitchhiker' in title_lower:
            tags.extend(['comedy', 'space', 'adventure'])
        elif 'lord of the rings' in title_lower or 'hobbit' in title_lower:
            tags.extend(['epic', 'adventure', 'classic'])
        elif 'dune' in title_lower:
            tags.extend(['space opera', 'epic', 'classic'])
        elif 'pride and prejudice' in title_lower:
            tags.extend(['romance', 'classic', 'british'])
        elif '1984' in title_lower:
            tags.extend(['dystopian', 'political', 'classic'])
        
        # Add author-based tags
        if 'rowling' in author_lower:
            tags.append('j.k. rowling')
        elif 'tolkien' in author_lower:
            tags.append('j.r.r. tolkien')
        elif 'adams' in author_lower:
            tags.append('douglas adams')
        
        # Limit to 5 tags
        return tags[:5]
    
    def load_data(self) -> List[Dict]:
        """Main method to load data from CSV file."""
        # First, try to load existing processed data
        if os.path.exists(self.database_file):
            try:
                print("Loading existing processed data...")
                with open(self.database_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                print(f"Loaded {len(data)} books from existing database file.")
                return data
            except Exception as e:
                print(f"Error loading existing data: {e}")
        
        # Try to process CSV file
        if os.path.exists(self.csv_file):
            print(f"Processing CSV file: {self.csv_file}")
            books = self.process_csv_data(self.csv_file)
            if books:
                # Save processed data for future use
                with open(self.database_file, 'w', encoding='utf-8') as f:
                    json.dump(books, f, ensure_ascii=False, indent=2)
                print(f"Processed and saved {len(books)} books from CSV to {self.database_file}")
                return books
        
        # Fall back to sample data
        print("CSV file not found. Using sample data.")
        books = self.load_sample_data()
        
        # Save sample data
        with open(self.database_file, 'w', encoding='utf-8') as f:
            json.dump(books, f, ensure_ascii=False, indent=2)
        
        return books
    
    def refresh_data(self) -> List[Dict]:
        """Force refresh data from CSV file."""
        # Remove existing database file
        if os.path.exists(self.database_file):
            os.remove(self.database_file)
        
        # Load fresh data from CSV
        return self.load_data()

# Global instance
csv_data_loader = CSVDataLoader()
