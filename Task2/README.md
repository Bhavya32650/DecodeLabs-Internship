# Data Classification Using AI

## Project 2 – Iris Flower Classification

### Objective

The objective of this project is to build a machine learning classification model using the Iris dataset. The model learns patterns from flower measurements and predicts the species of a flower.

### Technologies Used

* Python
* Scikit-Learn
* K-Nearest Neighbors (KNN)
* StandardScaler
* Iris Dataset

### Project Workflow

1. Load the Iris dataset.
2. Split the dataset into training and testing sets.
3. Apply feature scaling using StandardScaler.
4. Train a K-Nearest Neighbors (KNN) classification model.
5. Predict flower species on test data.
6. Evaluate model performance using Accuracy Score, Confusion Matrix, and Classification Report.

### Dataset Information

The Iris dataset contains 150 flower samples belonging to three species:

* Iris Setosa
* Iris Versicolor
* Iris Virginica

Features used:

* Sepal Length
* Sepal Width
* Petal Length
* Petal Width

### Machine Learning Algorithm

**K-Nearest Neighbors (KNN)**

KNN classifies a new data point by finding the nearest neighbors and assigning the most common class among them.

### How to Run

Install required libraries:

```bash
pip install scikit-learn
```

Run the program:

```bash
python project2.py
```

### Example Output

```text
Accuracy: 1.0

Confusion Matrix:
[[10 0 0]
 [0 9 0]
 [0 0 11]]

Classification Report:
              precision    recall  f1-score   support

           0       1.00      1.00      1.00        10
           1       1.00      1.00      1.00         9
           2       1.00      1.00      1.00        11

    accuracy                           1.00        30
```

### Concepts Used

* Supervised Machine Learning
* Classification
* Data Preprocessing
* Feature Scaling
* K-Nearest Neighbors (KNN)
* Model Evaluation

### Evaluation Metrics

* Accuracy Score
* Confusion Matrix
* Precision
* Recall
* F1-Score

### Learning Outcome

Through this project, I learned:

* How to load datasets using Scikit-Learn.
* How to split data into training and testing sets.
* How feature scaling improves model performance.
* How KNN classification works.
* How to evaluate machine learning models using standard metrics.



