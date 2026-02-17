---
title: Porto Seguro Safe Driver Prediction
emoji: 🚗
colorFrom: blue
colorTo: purple
sdk: streamlit
sdk_version: 1.30.0
app_file: src/app.py
pinned: false
---

# 🚗 Porto Seguro Safe Driver Prediction

Bu proje sigorta sürücülerinin risk seviyelerini tahmin eden bir makine öğrenmesi pipeline’ıdır. Kaggle yarışması kapsamında geliştirilmiş olup veri analizi, model eğitimi ve deploy adımlarını içeren tekrar üretilebilir bir yapı sunar.

---

## 🎯 Amaç

Riskli sürücüleri tahmin ederek sigorta risk analitiğini veri temelli hale getirmek.

---

## 📊 Veri Seti

Anonimleştirilmiş sürücü ve araç özelliklerinden oluşur.

**target → sürüş riski (binary)**

---

## 🧠 Model

Baseline model: **Random Forest Classifier**

- yüksek boyutlu veride stabil
- hızlı eğitim
- güçlü referans baseline

---

## ⚙️ Pipeline

1. Data Loading  
2. Exploratory Data Analysis  
3. Feature Engineering  
4. Model Training  
5. Validation  
6. Submission Generation  
7. Model Saving  

---

## Demo

https://huggingface.co/spaces/abmias/portoseguro-risk-KaggleCOM
