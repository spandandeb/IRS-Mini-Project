let currentQuery = '';

document.addEventListener('DOMContentLoaded', () => {
    loadMetrics();
    loadDocuments();

    document.getElementById('search-input').addEventListener('input', debounce(performSearch, 300));
    document.getElementById('search-input').addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            performSearch();
        }
    });
    document.getElementById('ranking-method').addEventListener('change', performSearch);
    document.getElementById('category-filter').addEventListener('change', performSearch);
});

function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

async function loadMetrics() {
    try {
        const response = await fetch('/api/metrics', {headers: {'x-api-key': API_KEY}});
        const data = await response.json();
        document.getElementById('total-docs').textContent = data.total_documents;
        document.getElementById('vocab-size').textContent = data.vocabulary_size;
        document.getElementById('indexed-terms').textContent = data.indexed_terms;
        const categoryFilter = document.getElementById('category-filter');
        categoryFilter.innerHTML = '<option value="all">All</option>';
        data.categories.forEach(cat => {
            const option = document.createElement('option');
            option.value = cat;
            option.textContent = cat;
            categoryFilter.appendChild(option);
        });
    } catch (error) {
        console.error('Error loading metrics:', error);
    }
}

async function loadDocuments() {
    await performSearch();
}

async function performSearch() {
    const query = document.getElementById('search-input').value;
    const method = document.getElementById('ranking-method').value;
    const category = document.getElementById('category-filter').value;
    try {
        const response = await fetch('/api/search', {
            method: 'POST',
            headers: {'Content-Type': 'application/json', 'x-api-key': API_KEY},
            body: JSON.stringify({ query, method, category })
        });
        const data = await response.json();
        displayResults(data.results);
        document.getElementById('results-count').textContent = data.total;
        document.getElementById('results-text').textContent = `${data.total} document(s) found`;
        const preprocessedDiv = document.getElementById('preprocessed-query');
        if (query && data.preprocessed_query.length > 0) {
            preprocessedDiv.textContent = `Preprocessed Query: ${data.preprocessed_query.join(', ')}`;
            preprocessedDiv.classList.add('show');
        } else {
            preprocessedDiv.classList.remove('show');
        }
    } catch (error) {
        console.error('Error searching:', error);
    }
}

function displayResults(results) {
    const container = document.getElementById('results');
    if (results.length === 0) {
        container.innerHTML = `
            <div class="no-results">
                <h2>📭 No documents found</h2>
                <p>Try different keywords or add more documents</p>
            </div>
        `;
        return;
    }
    container.innerHTML = results.map(result => {
        const doc = result.document;
        const score = result.score.toFixed(4);
        const matched = result.matched_terms.slice(0, 3).join(', ');
        return `
            <div class="result-card">
                <div class="result-header">
                    <div>
                        <div class="result-title">${doc.title}</div>
                        ${score > 0 ? `
                            <div class="result-scores">
                                <span class="score-badge">Score: ${score}</span>
                                ${matched ? `<span class="matched-badge">Matched: ${matched}</span>` : ''}
                            </div>
                        ` : ''}
                    </div>
                    <button class="btn-delete" onclick="deleteDocument(${doc.id})">Delete</button>
                </div>
                <div class="result-meta">
                    <span>👤 ${doc.author}</span>
                    <span>📅 ${doc.year}</span>
                    <span>📁 ${doc.category}</span>
                    ${doc.rating ? `<span>⭐ ${doc.rating.toFixed(1)}</span>` : ''}
                    ${doc.pages ? `<span>📖 ${doc.pages} pages</span>` : ''}
                </div>
                <div class="result-description">${doc.description}</div>
                <div class="result-tags">
                    ${doc.tags.map(tag => `<span class="tag">${tag}</span>`).join('')}
                </div>
            </div>
        `;
    }).join('');
}

function addDocument() {
    document.getElementById('add-form').classList.remove('hidden');
}

function cancelAdd() {
    document.getElementById('add-form').classList.add('hidden');
    clearForm();
}

function clearForm() {
    document.getElementById('new-title').value = '';
    document.getElementById('new-author').value = '';
    document.getElementById('new-year').value = '';
    document.getElementById('new-category').value = '';
    document.getElementById('new-tags').value = '';
    document.getElementById('new-description').value = '';
}

async function submitDocument() {
    const doc = {
        title: document.getElementById('new-title').value,
        author: document.getElementById('new-author').value,
        year: document.getElementById('new-year').value,
        category: document.getElementById('new-category').value,
        tags: document.getElementById('new-tags').value,
        description: document.getElementById('new-description').value
    };
    if (!doc.title || !doc.author || !doc.year || !doc.category || !doc.description) {
        alert('Please fill in all required fields');
        return;
    }
    try {
        await fetch('/api/documents', {
            method: 'POST',
            headers: {'Content-Type': 'application/json', 'x-api-key': API_KEY},
            body: JSON.stringify(doc)
        });
        cancelAdd();
        loadMetrics();
        performSearch();
    } catch (error) {
        console.error('Error adding document:', error);
    }
}

async function deleteDocument(id) {
    if (!confirm('Are you sure you want to delete this document?')) return;
    try {
        await fetch(`/api/documents/${id}`, { method: 'DELETE', headers: {'x-api-key': API_KEY} });
        loadMetrics();
        performSearch();
    } catch (error) {
        console.error('Error deleting document:', error);
    }
}

async function refreshData() {
    if (!confirm('This will refresh the data from Kaggle dataset. This may take a few minutes. Continue?')) return;
    
    const button = event.target;
    const originalText = button.textContent;
    button.textContent = '🔄 Refreshing...';
    button.disabled = true;
    
    try {
        const response = await fetch('/api/refresh-data', {
            method: 'POST',
            headers: {'x-api-key': API_KEY}
        });
        const data = await response.json();
        
        if (data.success) {
            alert(`Data refreshed successfully! Loaded ${data.total_documents} books.`);
            loadMetrics();
            performSearch();
        } else {
            alert(`Error refreshing data: ${data.message}`);
        }
    } catch (error) {
        console.error('Error refreshing data:', error);
        alert('Error refreshing data. Please check console for details.');
    } finally {
        button.textContent = originalText;
        button.disabled = false;
    }
}