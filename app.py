import streamlit as st
import pandas as pd

# --- ARAYÜZ TASARIMI ---
st.set_page_config(page_title="Geçici Esnaf POS", layout="wide")

st.markdown("""
    <style>
    .stButton>button { width: 100%; height: 70px; font-size: 20px !important; border-radius: 12px; background-color: #E91E63; color: white; border: none; }
    .stTextInput>div>div>input { height: 50px; font-size: 18px !important; }
    </style>
    """, unsafe_allow_html=True)

# --- GEÇİCİ HAFIZA (KAYIT YAPMAZ) ---
# Sayfa yenilenene kadar verileri burada tutar
if 'gecici_urunler' not in st.session_state:
    st.session_state.gecici_urunler = pd.DataFrame(columns=["Barkod", "Ürün Adı", "Fiyat", "Stok"])

# Menü
menu = st.sidebar.radio("İşlem Seçin", ["🛒 Hızlı Satış", "📦 Ürün Ekle/Sil"])

# --- 1. ÜRÜN YÖNETİMİ ---
if menu == "📦 Ürün Ekle/Sil":
    st.header("📦 Anlık Ürün Girişi")
    st.info("Not: Programı kapatırsanız buradaki tüm ürünler silinecektir.")
    
    with st.expander("➕ Yeni Ürün Ekle", expanded=True):
        c1, c2 = st.columns(2)
        ad = c1.text_input("Ürün Adı")
        brk = c1.text_input("Barkod No")
        fiyat = c2.number_input("Fiyat", min_value=0.0)
        stok = c2.number_input("Stok", min_value=0)
        
        if st.button("EKLE"):
            if ad and brk:
                yeni = pd.DataFrame([[brk, ad, fiyat, stok]], columns=st.session_state.gecici_urunler.columns)
                st.session_state.gecici_urunler = pd.concat([st.session_state.gecici_urunler, yeni], ignore_index=True)
                st.success(f"{ad} eklendi!")
                st.rerun()

    st.subheader("Şu Anki Liste")
    st.table(st.session_state.gecici_urunler)
    
    if st.button("🗑️ TÜM LİSTEYİ SIFIRLA"):
        st.session_state.gecici_urunler = pd.DataFrame(columns=["Barkod", "Ürün Adı", "Fiyat", "Stok"])
        st.rerun()

# --- 2. SATIŞ EKRANI ---
else:
    st.header("🛒 Satış Terminali")
    
    barkod_input = st.text_input("Barkod Yazın", placeholder="111...")
    
    if barkod_input:
        df = st.session_state.gecici_urunler
        urun = df[df.Barkod == barkod_input]
        
        if not urun.empty:
            u = urun.iloc[0]
            st.warning(f"Ürün: **{u['Ürün Adı']}** | Fiyat: **₺{u['Fiyat']}**")
            
            if st.button("✅ SATIŞI YAP"):
                # Sadece bu oturumdaki stoğu düşürür
                st.session_state.gecici_urunler.loc[st.session_state.gecici_urunler.Barkod == barkod_input, "Stok"] -= 1
                st.success("Satış bitti!")
                st.balloons()
        else:
            st.error("Ürün bulunamadı! Önce 'Ürün Ekle' kısmından giriş yapın.")