# AI Recommendation System

## Project 3 – Artificial Intelligence Recommendation Logic

### Objective
The objective of this project is to build a simple recommendation system that suggests relevant courses based on a user's interests. The system uses TF-IDF Vectorization and Cosine Similarity to identify and rank the most relevant courses.

### Technologies Used
- Python
- Scikit-Learn
- TF-IDF Vectorizer
- Cosine Similarity

### Project Workflow
1. Take user interests as input.
2. Convert user interests and course descriptions into numerical vectors using TF-IDF.
3. Calculate similarity scores using Cosine Similarity.
4. Rank courses based on similarity scores.
5. Display the top recommended courses.

### Dataset
Sample courses used in the project:

- Python Artificial Intelligence Machine Learning
- Java Programming Software Development
- Web Development HTML CSS JavaScript
- Data Science Python Analytics
- Cloud Computing AWS DevOps

### How to Run

Install required library:

```bash
pip install scikit-learn
```

Run the project:

```bash
python project3.py
```

### Example

Input:

```text
python ai
```

Output:

```text
Recommended Courses:

Python Artificial Intelligence Machine Learning --> Match Score: 0.78
Data Science Python Analytics --> Match Score: 0.45
Cloud Computing AWS DevOps --> Match Score: 0.00
```

### Concepts Used
- Recommendation Systems
- Content-Based Filtering
- TF-IDF (Term Frequency–Inverse Document Frequency)
- Cosine Similarity
- Text Processing

### Learning Outcome
Through this project, I learned:
- How recommendation systems work.
- How text data can be converted into numerical vectors.
- How similarity between user preferences and items is calculated.
- How AI can be used to provide personalized recommendations.

### Author
PENDYALA BHAVYASREE
B.Tech – Artificial Intelligence Project Internship
DecodeLabs Batch 2026