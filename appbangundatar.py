import streamlit as st

#halaman utama
st.title('Aplikasi Perhitungan Luas Bangun Datar')
st.header('ini buatan anak SI')

menu = st.sidebar.selectbox('pilih aplikasi',['luas persegi','luas segitiga','luas lingkaran'])

if menu ==  'luas persegi':
    st.write('ini halaman untuk menghitung luas persegi')
    st.markdown(':blue[ini halaman untuk menghitung luas persegi]:balloon::balloon:')
    st.image('https://www.doyanblog.com/wp-content/uploads/2023/05/rumus-luas-persegi-200x135.jpg', caption='gambar persegi')
    def luaspersegi(a):
        return a*a
    sisi = st.number_input('silahkan masukkan sisi', min_value=0)
    
    if st.button('hitung'):
        luas = sisi * sisi
        st.write(f'luas persegi adalah {luas}')

elif menu == 'luas segitiga':
    st.write('ini halaman untuk menghitung luas segitiga')