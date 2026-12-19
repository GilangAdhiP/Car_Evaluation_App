
## Konfigurasi aplikasi ##
import streamlit as st
import pandas as pd
import joblib
import json
import altair as alt

st.set_page_config(
    page_title="Car Evaluation System",
    page_icon="🚗",
    layout="wide"
)

model = joblib.load("car_evaluation_model.pkl")

with open("model_info.json") as f:
    info = json.load(f)

comparison = pd.read_json("model_comparison.json")

## Membuat navigasi sidebar ##
st.sidebar.title("Car Evaluation System")

menu = st.sidebar.radio(
    "Menu Navigasi",
    ["Dashboard", "Prediksi Mobil", "Evaluasi Model"]
)

## Membuat halaman Dashboard ##
if menu == "Dashboard":
    st.title("Car Evaluation System")

    st.write(
        "Sistem klasifikasi kelayakan mobil menggunakan "
        "Decision Tree, Random Forest, dan KNN."
    )

    c1, c2, c3 = st.columns(3)
    c1.metric("Jumlah Dataset", "1.728")
    c2.metric("Jumlah Fitur", 6)
    c3.metric("Jumlah Kelas", 4)

    st.subheader("Performa Model Terbaik")
    st.write("Model:", info["model_name"])

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Accuracy", f"{info['accuracy']:.2%}")
    c2.metric("Precision", f"{info['precision']:.2%}")
    c3.metric("Recall", f"{info['recall']:.2%}")
    c4.metric("F1 Macro", f"{info['f1_macro']:.2%}")

## Membuat halaman Prediksi Mobil ##
elif menu == "Prediksi Mobil":
    st.title("Prediksi Kelayakan Mobil")

    c1, c2 = st.columns(2)

    buying = c1.selectbox("Harga Pembelian", ["low", "med", "high", "vhigh"], format_func=lambda x: {"low": "Rendah", "med": "Sedang", "high": "Tinggi", "vhigh": "Sangat Tinggi"}[x])
    maint = c2.selectbox("Biaya Perawatan", ["low", "med", "high", "vhigh"], format_func=lambda x: {"low": "Rendah", "med": "Sedang", "high": "Tinggi", "vhigh": "Sangat Tinggi"}[x])
    doors = c1.selectbox("Jumlah Pintu", ["2", "3", "4", "5more"], format_func=lambda x: "5 atau lebih" if x == "5more" else x)
    persons = c2.selectbox("Kapasitas Penumpang", ["2", "4", "more"], format_func=lambda x: "Lebih dari 4 orang" if x == "more" else x + " orang")
    lug_boot = c1.selectbox("Ukuran Bagasi", ["small", "med", "big"], format_func=lambda x: {"small": "Kecil", "med": "Sedang", "big": "Besar"}[x])
    safety = c2.selectbox("Tingkat Keamanan", ["low", "med", "high"], format_func=lambda x: {"low": "Rendah", "med": "Sedang", "high": "Tinggi"}[x])

    if st.button("Prediksi Kelayakan"):
        data = pd.DataFrame(
            [[buying, maint, doors, persons, lug_boot, safety]],
            columns=info["features"]
        )

        prediction = model.predict(data)[0]
        probability = model.predict_proba(data)[0].max()

        labels = {
            "unacc": "Unacceptable",
            "acc": "Acceptable",
            "good": "Good",
            "vgood": "Very Good"
        }

        if prediction == "unacc":
            st.error(f"Hasil Prediksi: {labels[prediction]}")
        else:
            st.success(f"Hasil Prediksi: {labels[prediction]}")

        st.metric("Probabilitas Prediksi", f"{probability:.2%}")
        st.caption("Hasil berdasarkan dataset, bukan pemeriksaan kondisi mobil secara langsung.")

## Membuat halaman Evaluasi Model ##
elif menu == "Evaluasi Model":
    st.title("Evaluasi Model")

    st.subheader("Tabel Perbandingan Algoritma")

    st.dataframe(
        comparison.set_index("Model").style.format("{:.2%}"),
        row_height=45
    )

    st.subheader("Diagram Perbandingan Algoritma")

    chart_data = comparison.melt(
        id_vars="Model",
        var_name="Metrik",
        value_name="Nilai"
    )

    chart = alt.Chart(chart_data).mark_bar().encode(
        x=alt.X(
            "Model:N",
            sort=["Decision Tree", "Random Forest", "KNN"],
            axis=alt.Axis(labelAngle=0, title=None)
        ),
        y=alt.Y(
            "Nilai:Q",
            scale=alt.Scale(domain=[0, 1]),
            axis=alt.Axis(format=".0%")
        ),
        xOffset="Metrik:N",
        color="Metrik:N",
        tooltip=["Model", "Metrik", alt.Tooltip("Nilai:Q", format=".2%")]
    ).properties(height=450)

    st.altair_chart(chart, use_container_width=True)

    st.subheader("Kesimpulan")

    st.write(
        "Berdasarkan hasil penelitian menggunakan 1.728 data "
        "dengan enam fitur dan empat kelas klasifikasi, "
        "Decision Tree memperoleh performa terbaik dibandingkan "
        "Random Forest dan K-Nearest Neighbors (KNN)."
    )

    st.write(
        "Decision Tree menghasilkan Accuracy 99,13%, "
        "Precision Macro 96,55%, Recall Macro 97,43%, "
        "dan F1 Macro 96,84%. Oleh karena itu, Decision Tree "
        "dipilih sebagai model utama dalam sistem klasifikasi "
        "kelayakan mobil."
    )

    st.write(
        "Model berhasil diimplementasikan dalam aplikasi berbasis "
        "web menggunakan Streamlit untuk melakukan prediksi "
        "kelayakan mobil berdasarkan enam kriteria."
    )

    st.info(
        "Hasil prediksi terbatas pada karakteristik dataset "
        "dan tidak menggantikan pemeriksaan kondisi kendaraan "
        "secara langsung."
    )
