import os
import pandas as pd
import json
from kaggle.api.kaggle_api_extended import KaggleApi
import zipfile
import shutil
from typing import List, Dict, Optional

class KaggleDataLoader:
    def __init__(self, data_dir: str = "."):
        self.data_dir = data_dir
        self.api = None
        self.dataset_name = "bahramjannesarr/goodreads-book-datasets-10m"
        self.local_data_file = os.path.join(data_dir, "books_database.json")
        self.download_dir = os.path.join(data_dir, "kaggle_data")
        
        # Ensure download directory exists
        os.makedirs(self.download_dir, exist_ok=True)
        
    def setup_kaggle_api(self) -> bool:
        """Setup Kaggle API. Returns True if successful, False otherwise."""
        try:
            self.api = KaggleApi()
            self.api.authenticate()
            return True
        except Exception as e:
            print(f"Kaggle API setup failed: {e}")
            print("Please ensure you have:")
            print("1. Created a Kaggle account")
            print("2. Downloaded kaggle.json from your account settings")
            print("3. Placed kaggle.json in ~/.kaggle/ directory (Linux/Mac) or C:\\Users\\<username>\\.kaggle\\ (Windows)")
            print("4. Set proper permissions: chmod 600 ~/.kaggle/kaggle.json")
            return False
    
    def download_dataset(self) -> bool:
        """Download the Goodreads dataset from Kaggle."""
        if not self.api:
            if not self.setup_kaggle_api():
                return False
        
        try:
            print("Downloading Goodreads dataset from Kaggle...")
            # Download the dataset to the download directory
            self.api.dataset_download_files(
                self.dataset_name, 
                path=self.download_dir, 
                unzip=True
            )
            print("Dataset downloaded successfully!")
            return True
        except Exception as e:
            print(f"Failed to download dataset: {e}")
            return False
    
    def load_sample_data(self) -> List[Dict]:
        """Load a sample of books data for testing when Kaggle API is not available."""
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
            },
            {
                "id": 6,
                "title": "Harry Potter and the Philosopher's Stone",
                "author": "J.K. Rowling",
                "year": 1997,
                "category": "Fantasy",
                "tags": ["magic", "young adult", "adventure"],
                "description": "The first book in the Harry Potter series, following a young wizard's journey at Hogwarts School of Witchcraft and Wizardry.",
                "rating": 4.5,
                "pages": 223
            },
            {
                "id": 7,
                "title": "The Lord of the Rings",
                "author": "J.R.R. Tolkien",
                "year": 1954,
                "category": "Fantasy",
                "tags": ["epic", "adventure", "classic"],
                "description": "An epic high-fantasy novel about the quest to destroy the One Ring and defeat the Dark Lord Sauron.",
                "rating": 4.5,
                "pages": 1216
            },
            {
                "id": 8,
                "title": "The Hobbit",
                "author": "J.R.R. Tolkien",
                "year": 1937,
                "category": "Fantasy",
                "tags": ["adventure", "fantasy", "classic"],
                "description": "A fantasy novel about a hobbit's unexpected journey to help dwarves reclaim their homeland from a dragon.",
                "rating": 4.3,
                "pages": 310
            },
            {
                "id": 9,
                "title": "Dune",
                "author": "Frank Herbert",
                "year": 1965,
                "category": "Science Fiction",
                "tags": ["space opera", "epic", "classic"],
                "description": "A science fiction epic set on the desert planet Arrakis, following Paul Atreides as he becomes involved in a war for control of the planet's valuable spice.",
                "rating": 4.2,
                "pages": 688
            },
            {
                "id": 10,
                "title": "The Chronicles of Narnia",
                "author": "C.S. Lewis",
                "year": 1950,
                "category": "Fantasy",
                "tags": ["children", "adventure", "classic"],
                "description": "A series of fantasy novels about children who discover the magical world of Narnia through a wardrobe.",
                "rating": 4.2,
                "pages": 767
            }
        ]
        return sample_books
    
    def process_kaggle_data(self, csv_file: str) -> List[Dict]:
        """Process the downloaded Kaggle dataset and convert to our format."""
        try:
            # Read the CSV file
            df = pd.read_csv(csv_file)
            
            # Select relevant columns and rename them
            # The actual column names may vary, so we'll handle common variations
            column_mapping = {
                'title': ['title', 'Title', 'book_title', 'name'],
                'author': ['author', 'Author', 'authors', 'author_name'],
                'year': ['year', 'Year', 'publication_year', 'publish_date'],
                'category': ['category', 'Category', 'genre', 'genres', 'subject'],
                'description': ['description', 'Description', 'summary', 'plot'],
                'rating': ['rating', 'Rating', 'average_rating', 'score'],
                'pages': ['pages', 'Pages', 'num_pages', 'page_count']
            }
            
            # Find the actual column names in the dataset
            actual_columns = {}
            for our_col, possible_names in column_mapping.items():
                for possible_name in possible_names:
                    if possible_name in df.columns:
                        actual_columns[our_col] = possible_name
                        break
            
            # Process the data
            books = []
            for idx, row in df.iterrows():
                if idx >= 1000:  # Limit to first 1000 books for performance
                    break
                    
                book = {
                    "id": idx + 1,
                    "title": str(row.get(actual_columns.get('title', 'title'), 'Unknown Title')),
                    "author": str(row.get(actual_columns.get('author', 'author'), 'Unknown Author')),
                    "year": int(row.get(actual_columns.get('year', 'year'), 2000)),
                    "category": str(row.get(actual_columns.get('category', 'category'), 'General')),
                    "tags": self._extract_tags(row, actual_columns),
                    "description": str(row.get(actual_columns.get('description', 'description'), 'No description available.')),
                    "rating": float(row.get(actual_columns.get('rating', 'rating'), 0.0)),
                    "pages": int(row.get(actual_columns.get('pages', 'pages'), 0))
                }
                books.append(book)
            
            return books
            
        except Exception as e:
            print(f"Error processing Kaggle data: {e}")
            return []
    
    def _extract_tags(self, row, column_mapping) -> List[str]:
        """Extract tags from various possible columns."""
        tag_columns = ['tags', 'genres', 'categories', 'subjects']
        for col in tag_columns:
            if col in row and pd.notna(row[col]):
                tags_str = str(row[col])
                if ',' in tags_str:
                    return [tag.strip() for tag in tags_str.split(',')[:5]]  # Limit to 5 tags
                else:
                    return [tags_str.strip()]
        return ['general']
    
    def load_data(self) -> List[Dict]:
        """Main method to load data - tries Kaggle first, falls back to sample data."""
        # First, try to load existing processed data
        if os.path.exists(self.local_data_file):
            try:
                print("Loading existing processed data...")
                with open(self.local_data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                print(f"Loaded {len(data)} books from existing data file.")
                return data
            except Exception as e:
                print(f"Error loading existing data: {e}")
        
        # Try to download and process Kaggle data
        if self.download_dataset():
            # Find the downloaded CSV file in the download directory
            csv_files = [f for f in os.listdir(self.download_dir) if f.endswith('.csv')]
            if csv_files:
                csv_file = os.path.join(self.download_dir, csv_files[0])
                books = self.process_kaggle_data(csv_file)
                if books:
                    # Save processed data for future use in root directory
                    with open(self.local_data_file, 'w', encoding='utf-8') as f:
                        json.dump(books, f, ensure_ascii=False, indent=2)
                    print(f"Processed and saved {len(books)} books from Kaggle dataset to {self.local_data_file}")
                    return books
        
        # Fall back to sample data
        print("Using sample data (Kaggle API not available or dataset download failed).")
        books = self.load_sample_data()
        
        # Save sample data
        with open(self.local_data_file, 'w', encoding='utf-8') as f:
            json.dump(books, f, ensure_ascii=False, indent=2)
        
        return books
    
    def refresh_data(self) -> List[Dict]:
        """Force refresh data from Kaggle."""
        # Remove existing data file
        if os.path.exists(self.local_data_file):
            os.remove(self.local_data_file)
        
        # Clear any downloaded files
        if os.path.exists(self.download_dir):
            for file in os.listdir(self.download_dir):
                if file.endswith('.csv') or file.endswith('.zip'):
                    os.remove(os.path.join(self.download_dir, file))
        
        # Load fresh data
        return self.load_data()

# Global instance
data_loader = KaggleDataLoader()
