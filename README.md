# 🚚 Amazon Delivery Time Prediction  

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Regression-green?logo=scikit-learn)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit)
![MLflow](https://img.shields.io/badge/MLflow-Tracking-orange?logo=mlflow)
![Status](https://img.shields.io/badge/Status-In%20Progress-yellow)

---

## 📌 Project Overview  
This project predicts **delivery times** for e-commerce orders on Amazon 🚀.  
Using **Machine Learning & Regression models**, we estimate delivery times based on **traffic, weather, distance, and logistics factors**.  

The final output is a **Streamlit web app** where users can enter order details and get an estimated delivery time.  

---

## 🛠️ Tech Stack  
- **Languages**: Python 🐍  
- **Libraries**: Pandas, NumPy, Scikit-learn, XGBoost, Matplotlib, Seaborn  
- **Model Tracking**: MLflow 📊  
- **Frontend**: Streamlit 🎨  
- **Deployment**: Streamlit Cloud / Render  

---

## 📂 Project Structure  

amazon-delivery-time-prediction/   
├── data/ # Dataset (amazon_delivery.csv)    
├── notebooks/ # Jupyter notebooks for EDA & modeling   
├── src/ # Python scripts (cleaning, training, evaluation)    
├── models/ # Saved trained models   
├── app/ # Streamlit app    
├── requirements.txt # Dependencies    
└── README.md # Project documentation    






---

## 📊 Dataset Description  

- **Order_ID** → Unique identifier for each order  
- **Agent_Age / Agent_Rating** → Delivery agent info  
- **Store & Drop Lat/Long** → Geographical details 🌍  
- **Weather / Traffic** → External conditions ☀️🌧️🚦  
- **Vehicle / Area** → Logistics details  
- **Delivery_Time** → ⏱️ Target variable (hours)  

---

## 🔎 Approach  

1. **Data Cleaning & Preprocessing** 🧹  
   - Handle missing values & duplicates  
   - Standardize categorical variables  

2. **Feature Engineering** ⚙️  
   - Distance calculation (store → drop)  
   - Extract time features (hour, day of week)  

3. **Exploratory Data Analysis (EDA)** 📈  
   - Delivery time distributions  
   - Effect of traffic & weather  
   - Correlation heatmaps  

4. **Modeling** 🤖  
   - Linear Regression  
   - Random Forest Regressor  
   - Gradient Boosting Regressor  
   - Model evaluation (RMSE, MAE, R²)  

5. **Model Tracking with MLflow** 📝  
   - Log models, metrics, hyperparameters  
   - Compare models visually  

6. **Streamlit App** 🎨  
   - User-friendly interface  
   - Input details → Get predicted delivery time  

---

## 🚀 How to Run  

Clone the repo:  
```bash
git clone https://github.com/Pujakumari1202/amazon-delivery-time-prediction

cd amazon-delivery-time-prediction
```

## Create a new virtual environment
```bash
conda create -n amazona-delivery python
conda activate amazon-delivery
```


Install dependencies:  
```bash
python -m pip install -r requirements.txt
```

Run the Streamlit app:  
```bash
streamlit run app/app.py
```

📌 Results & Insights

✔️ A cleaned dataset ready for modeling
✔️ Multiple regression models compared with MLflow
✔️ Delivery time predictions with ~X% accuracy
✔️ Interactive Streamlit app for real-time use





🏆 Business Use Cases

✅ Customer Satisfaction: More accurate delivery estimates

✅ Operational Efficiency: Optimize routes & schedules

✅ Agent Evaluation: Track performance & improvements

✅ Dynamic Adjustments: Handle traffic & weather variations