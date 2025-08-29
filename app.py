import streamlit as st

st.title("Aplikasi kalkulator")
st.write("Pilih fitur dari sidebar:")

menu = st.sidebar.selectbox("Pilih Fitur", ["Perhitungan Kalkulator Sederhana", "Perhitungan Konversi Suhu", "Perhitungan Deret Fibonacci"])

if menu == "Perhitungan Kalkulator Sederhana":
    st.header("Kalkulator Sederhana")
    num1 = st.number_input("Masukkan angka pertama", value=0.0, step=0.1, key="num1")
    num2 = st.number_input("Masukkan angka kedua", value=0.0, step=0.1, key="num2")
    
    operation = st.selectbox("Pilih operasi", ["+", "-", "×", "÷"])
    
    if st.button("Hitung"):
        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "×":
            result = num1 * num2
        elif operation == "÷":
            if num2 != 0:
                result = num1 / num2
            else:
                result = "Error: Pembagian dengan nol!"
        st.success(f"Hasil: {result:.2f}")

elif menu == "Perhitungan Konversi Suhu":
    st.header("Konversi Suhu")
    temp = st.number_input("Masukkan nilai suhu", value=0.0, step=0.1, key="temp")
    unit = st.selectbox("Satuan asal", ["Celsius (°C)", "Reamur (°R)", "Fahrenheit (°F)"])

    if st.button("Konversi"):
        if unit == "Celsius (°C)":
            reamur = (4/5) * temp
            fahrenheit = (9/5) * temp + 32
            st.write(f"Reamur: {reamur:.2f} °R")
            st.write(f"Fahrenheit: {fahrenheit:.2f} °F")
        
        elif unit == "Reamur (°R)":
            celsius = (5/4) * temp
            fahrenheit = (9/4) * temp + 32
            st.write(f"Celsius: {celsius:.2f} °C")
            st.write(f"Fahrenheit: {fahrenheit:.2f} °F")
        
        elif unit == "Fahrenheit (°F)":
            celsius = (5/9) * (temp - 32)
            reamur = (4/9) * (temp - 32)
            st.write(f"Celsius: {celsius:.2f} °C")
            st.write(f"Reamur: {reamur:.2f} °R")

elif menu == "Perhitungan Deret Fibonacci":
    st.header("Deret Fibonacci")
    n = st.number_input("Masukkan jumlah nilai Fibonacci (n)", min_value=1, max_value=100, value=10, step=1, key="n")

    if st.button("Tampilkan Deret"):
        fib = [0, 1]
        if n == 1:
            fib_seq = [0]
        else:
            for i in range(2, n):
                fib.append(fib[i-1] + fib[i-2])
            fib_seq = fib[:n]
        
        st.write(f"Deret Fibonacci hingga {n} nilai:")
        st.write(fib_seq)
