# 📊 Amazon Sentiments Analysis System

## 📑 Table of Contents
- [Project Overview](#-project-overview)
- [Business Use Cases](#-business-use-cases)
- [Key Features](#-key-features)
- [Tech Stack](#-tech-stack)
- [System Architecture](#-system-architecture)
- [Output & Visualizations](#-output--visualizations)
- [How It Works](#-how-it-works)
- [Sample Sentiment Logic](#-sample-sentiment-logic)
- [Skills Demonstrated](#-skills-demonstrated)
- [Why This Project Stands Out for Recruiters](#-why-this-project-stands-out-for-recruiters)
- [Future Enhancements](#-future-enhancements)
- [Author](#-author)

## 🔍 Project Overview
The **Sentiment Analysis System** is an end-to-end **Natural Language Processing (NLP) based analytics application** that analyzes user feedback and classifies sentiments into **Positive, Negative, and Neutral** categories.

The system automatically collects data from **Google Forms via Google Sheets**, processes it using **Python and NLP techniques**, and visualizes insights through an **interactive dashboard** built with **Streamlit and Plotly**.

This project demonstrates **real-world data analysis, automation, NLP-based insight generation, and visualization skills**, making it highly relevant for **Data Analyst roles**.

---

## 🎯 Business Use Cases
- 📦 Product & Service Feedback Analysis  
- 📣 Customer Satisfaction Monitoring  
- 📊 Survey & Review Analysis  
- 📱 Brand & Sentiment Monitoring  
- 🧠 Decision Support for Business Teams  

---

## 🧠 Key Features
- ✅ Automated data collection from **Google Forms**
- ✅ Real-time sentiment classification using **VADER NLP**
- ✅ Classification into **Positive / Negative / Neutral**
- ✅ Writes processed results back to **Google Sheets**
- ✅ Interactive dashboards for insight generation
- ✅ Web-based interface accessible over **LAN**

---

## 🛠️ Tech Stack

### Backend
- **Python**
- **Pandas** – data cleaning & transformation
- **NLTK & VADER Sentiment Analyzer** – sentiment scoring
- **Google Sheets API** – data ingestion & updates

### Frontend
- **Streamlit** – analytics web application
- **Plotly** – interactive visualizations

### Data Source
- **Google Forms**
- **Google Sheets**

---

## ⚙️ System Architecture
```

Google Form → Google Sheet → Python (NLP Analysis)
↓
Sentiment Classification
↓
CSV / Google Sheet Update
↓
Streamlit Dashboard

````

---

## 📈 Output & Visualizations
- Sentiment distribution (Positive / Negative / Neutral)
- Interactive **Pie Charts**
- Tabular view of analyzed feedback
- Automated CSV generation for further analysis

---

## 🚀 How It Works
1. User submits feedback through **Google Form**
2. Data is fetched from **Google Sheets** using Python
3. Text data is analyzed using **VADER Sentiment Analyzer**
4. Sentiment labels are generated
5. Results are:
   - Saved as CSV
   - Updated back to Google Sheets
6. **Streamlit dashboard** displays insights visually

---

## 🧪 Sample Sentiment Logic
```python
if compound_score > 0.5:
    sentiment = "Positive"
elif compound_score < -0.5:
    sentiment = "Negative"
else:
    sentiment = "Neutral"
````

---

## 🧑‍💻 Skills Demonstrated

* Data Cleaning & Transformation
* Text Data Analysis (NLP)
* API Integration
* Python Automation
* KPI & Insight Generation
* Data Visualization & Storytelling
* End-to-End Analytics Workflow

---

## 📌 Why This Project Stands Out for Recruiters

* ✔ Uses **real-world survey data**
* ✔ End-to-end analytics pipeline
* ✔ Converts unstructured text into business insights
* ✔ Demonstrates analytical thinking, not just coding
* ✔ Strong alignment with **customer analytics & feedback analysis**

---

## 📎 Future Enhancements

* 🔹 Advanced ML models (BERT, RoBERTa)
* 🔹 Cloud deployment (AWS / GCP)
* 🔹 User authentication & role-based access
* 🔹 Real-time sentiment streaming
* 🔹 Export insights to **PDF / Excel**

---

## 👤 Author

**Ujjawal Ambuj Pandey**
Aspiring **Data Analyst** | Python | Power BI | MySQL | Excel | Machine Learning
https://www.linkedin.com/in/ujjawal-ambuj-pandey/

📧 *Open to Data Analyst opportunities*
