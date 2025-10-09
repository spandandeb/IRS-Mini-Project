# Personal Library Search Engine with Kaggle Integration

A Flask-based Information Retrieval system that uses real book data from Kaggle datasets to power a personal library search engine with TF-IDF and BM25 ranking algorithms.

## Features

- **Real Book Data**: Integrates with Kaggle's Goodreads Book Dataset (10M+ books)
- **Advanced Search**: TF-IDF and BM25 ranking algorithms
- **Interactive UI**: Modern web interface with real-time search
- **Data Management**: Add, delete, and refresh book data
- **API Access**: RESTful API with authentication
- **Fallback Data**: Sample book data when Kaggle API is not available

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Kaggle API Setup (Optional but Recommended)

To use real book data from Kaggle:

1. **Create a Kaggle Account**: Go to [kaggle.com](https://www.kaggle.com) and create an account
2. **Get API Credentials**: 
   - Go to your account settings
   - Click "Create New API Token"
   - This downloads a `kaggle.json` file
3. **Configure Credentials**:
   - **Windows**: Place `kaggle.json` in `C:\Users\<YourUsername>\.kaggle\`
   - **Linux/Mac**: Place `kaggle.json` in `~/.kaggle/` and set permissions:
     ```bash
     chmod 600 ~/.kaggle/kaggle.json
     ```

### 3. Initialize Database (Optional)

```bash
python init_database.py
```

This will set up the book database in the root folder. You can skip this step and the app will initialize automatically.

### 4. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## How It Works

### Data Loading
- **Primary**: Downloads and processes the Goodreads Book Dataset from Kaggle
- **Fallback**: Uses curated sample book data if Kaggle API is not available
- **Database**: Stores processed data in `books_database.json` in the root folder
- **Caching**: Processes and caches data locally for faster subsequent loads

### Search Features
- **TF-IDF Ranking**: Term Frequency-Inverse Document Frequency scoring
- **BM25 Ranking**: Best Matching 25 algorithm for relevance scoring
- **Category Filtering**: Filter results by book categories
- **Real-time Search**: Instant search results as you type

### API Endpoints
- `GET /api/documents` - Get all documents
- `POST /api/search` - Search documents
- `POST /api/documents` - Add new document
- `DELETE /api/documents/<id>` - Delete document
- `GET /api/metrics` - Get system metrics
- `POST /api/refresh-data` - Refresh data from Kaggle

## Usage

### Web Interface
1. Open `http://localhost:5000` in your browser
2. Use the search bar to find books
3. Select ranking method (TF-IDF or BM25)
4. Filter by category if needed
5. Click "Refresh Data" to update from Kaggle
6. Add new books using the "Add Document" button

### API Usage
All API endpoints require authentication using the API key:
```bash
curl -H "x-api-key: MY_SECRET_KEY" http://localhost:5000/api/documents
```

## Database Structure

The application stores book data in `books_database.json` in the root folder with the following structure:
```json
[
  {
    "id": 1,
    "title": "Book Title",
    "author": "Author Name",
    "year": 2023,
    "category": "Fiction",
    "tags": ["tag1", "tag2"],
    "description": "Book description...",
    "rating": 4.5,
    "pages": 300
  }
]
```

## Dataset Information

The system uses the **Goodreads Book Datasets With User Rating 2M** from Kaggle, which includes:
- Book titles and authors
- Publication years
- Categories/genres
- User ratings
- Page counts
- Descriptions

## Technical Details

### Information Retrieval Algorithms
- **TF-IDF**: Calculates term frequency and inverse document frequency
- **BM25**: Probabilistic ranking function with term frequency normalization
- **Cosine Similarity**: Measures similarity between query and document vectors

### Data Processing
- **Tokenization**: Splits text into individual words
- **Stemming**: Reduces words to their root forms
- **Stopword Removal**: Filters out common words
- **Inverted Index**: Efficient data structure for fast searching

## Troubleshooting

### Kaggle API Issues
If you encounter Kaggle API issues:
1. Verify your `kaggle.json` file is in the correct location
2. Check file permissions (Linux/Mac: `chmod 600 ~/.kaggle/kaggle.json`)
3. Ensure you have internet connectivity
4. The system will automatically fall back to sample data

### Performance
- Large datasets may take time to process initially
- Data is cached locally for faster subsequent loads
- Consider limiting dataset size for development

## Contributing

Feel free to contribute by:
- Adding new ranking algorithms
- Improving the UI/UX
- Adding more data sources
- Optimizing performance

## License

This project is open source and available under the MIT License.
