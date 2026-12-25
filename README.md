

\# 🛡️ AI-Based Phishing Email Detection System



An AI-powered cybersecurity project that uses Machine Learning and Natural Language Processing (NLP) to identify potentially phishing emails and distinguish them from safe emails.



\## 🚀 Project Overview



Phishing attacks are a common cybersecurity threat. This project analyzes email content using a Machine Learning model and predicts whether an email is \*\*Phishing\*\* or \*\*Safe\*\*.



\## ✨ Features



\- Phishing and safe email classification

\- Machine Learning-based prediction

\- TF-IDF text feature extraction

\- Suspicious URL feature detection

\- Interactive Flask web dashboard

\- Confusion matrix visualization

\- Email analysis results with warning messages



\## 🛠️ Technologies Used



\- Python 3.13

\- Flask

\- Scikit-learn

\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn

\- HTML

\- CSS

\- JavaScript



\## 🧠 Machine Learning Algorithm



\- TF-IDF Vectorization

\- Logistic Regression

\- Text preprocessing

\- URL feature extraction



\## 📊 Model Evaluation



Current demo dataset contains 30 email samples.



\- Training samples: 24

\- Testing samples: 6

\- Preliminary test accuracy: 83.33%



The model evaluation is based on a small test dataset. More diverse real-world email samples are needed for reliable performance evaluation.



\### Confusion Matrix



!\[Confusion Matrix](static/confusion\_matrix.png)



\## 📁 Project Structure



```text

Phishing\_Email\_Detection/

│

├── app.py

├── train\_model.py

├── dataset.csv

├── phishing\_model.pkl

├── requirements.txt

│

├── templates/

│   └── index.html

│

└── static/

&#x20;   ├── style.css

&#x20;   ├── script.js

&#x20;   └── confusion\_matrix.png

```



\## ⚙️ Installation



\### 1. Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



\### 2. Open the project folder



```bash

cd Phishing\_Email\_Detection

```



\### 3. Create a virtual environment



```bash

python -m venv venv

```



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



\### 5. Train the Machine Learning model



```bash

python train\_model.py

```



\### 6. Start the Flask application



```bash

python app.py

```



\### 7. Open in your browser



```text

http://127.0.0.1:5000/

```



\## 🔍 How It Works



1\. User enters email content into the dashboard.

2\. The application extracts text and URL-related features.

3\. TF-IDF converts the text into numerical features.

4\. Logistic Regression predicts the email category.

5\. The dashboard displays the prediction result.



\## 🔮 Future Enhancements



\- Larger real-world phishing email dataset

\- Advanced Machine Learning models

\- Email header analysis

\- Sender reputation checking

\- Real-time threat intelligence integration

\- Improved model evaluation



\## 👨‍💻 Author



\*\*MANAMASI VEERA RAGHAVULU\*\*



Machine Learning | Artificial Intelligence | Cybersecurity



\---



⭐ If you find this project useful, consider giving it a star!



