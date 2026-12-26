import joblib
import numpy as np
import pandas as pd
import streamlit as st
import xgboost as xgb

st.set_page_config(page_title="IoT Intrusion Detector", layout="wide")


@st.cache_resource
def load():
    model = xgb.XGBClassifier()
    model.load_model("xgb_baseline.json")
    prep = joblib.load("preprocess.joblib")
    return model, prep["features"], list(prep["label_encoder"].classes_)


st.title("IoT Intrusion Detector")
st.write("Upload network traffic records to see which are attacks, and why.")

try:
    model, features, classes = load()
except Exception as e:
    st.error(f"Could not load the model. Keep xgb_baseline.json and preprocess.joblib "
             f"next to app.py. Details: {e}")
    st.stop()

file = st.file_uploader("Traffic CSV (try demo.csv)", type="csv")
if file is None:
    st.stop()

df = pd.read_csv(file)
missing = [c for c in features if c not in df.columns]
if missing or df.empty:
    st.error(f"The file is empty or lacks these columns: {missing}")
    st.stop()

X = df[features].replace([np.inf, -np.inf], np.nan)
proba = model.predict_proba(X)
best = proba.argmax(axis=1)

out = pd.DataFrame({
    "Row": range(1, len(df) + 1),
    "Traffic": ["Normal" if classes[i] == "BenignTraffic" else "Malicious" for i in best],
    "Predicted class": [classes[i] for i in best],
    "Confidence (%)": (proba.max(axis=1) * 100).round(2),
})
if "label" in df.columns:
    out["Actual label"] = df["label"].values

a, b = st.columns(2)
a.metric("Records checked", len(out))
b.metric("Flagged as malicious", int((out["Traffic"] == "Malicious").sum()))

st.dataframe(out, hide_index=True)
st.bar_chart(out["Predicted class"].value_counts())
st.download_button("Download predictions", out.to_csv(index=False), "predictions.csv")

st.subheader("Why this prediction?")
row = st.number_input("Row number", 1, len(df), 1) - 1
k = best[row]
st.write(f"Row {row + 1} is predicted as **{classes[k]}**.")

# XGBoost computes SHAP values itself
contrib = model.get_booster().predict(
    xgb.DMatrix(X.iloc[[row]]), pred_contribs=True,
    iteration_range=(0, model.best_iteration + 1))
values = pd.Series(contrib[0][k][:-1], index=features)
top = values[values.abs().sort_values(ascending=False).index[:8]]
st.bar_chart(top, horizontal=True)
st.write("Bars above zero pushed the model towards this class. Bars below zero pushed against it.")
st.dataframe(X.iloc[row][top.index].rename("Value in this record"))
