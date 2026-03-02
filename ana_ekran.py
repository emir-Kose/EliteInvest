import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime, timedelta

# 1. SAYFA AYARLARI VE TASARIM (CSS)
st.set_page_config(page_title="EliteInvest Pro", page_icon="💎", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #0b0e14; color: white; }
    div[data-testid="stMetricValue"] { color: #00d4ff !important; font-size: 1.8rem !important; }
    div[data-testid="metric-container"] {
        background-color: #1a1c24;
        border: 1px solid #003366;
        padding: 15px;
        border-radius: 15px;
    }
    .stButton>button { 
        background-color: #003366; 
        color: white; 
        border-radius: 10px; 
        width: 100%; 
        border: none; 
        height: 3em;
        font-weight: bold;
    }
    .stButton>button:hover { border: 1px solid #00d4ff; color: #00d4ff; }
    </style>
    """, unsafe_allow_html=True)

# 2. VERİ ÜRETME FONKSİYONU (SİMÜLASYON)
def generate_candle_data(base_price, volatility):
    now = datetime.now()
    dates = [now - timedelta(minutes=x) for x in range(30, 0, -1)]
    opens, highs, lows, closes = [], [], [], []
    current = base_price
    for _ in range(30):
        change = np.random.uniform(-volatility, volatility)
        open_p = current
        close_p = current + change
        high_p = max(open_p, close_p) + np.random.uniform(0, volatility/2)
        low_p = min(open_p, close_p) - np.random.uniform(0, volatility/2)
        opens.append(open_p); highs.append(high_p); lows.append(low_p); closes.append(close_p)
        current = close_p
    return dates, opens, highs, lows, closes

# Piyasa Sabitleri
markets = {
    "BIST 100": {"price": 9155.0, "vol": 20.0, "unit": "₺"},
    "ALTIN (ONS)": {"price": 2045.0, "vol": 3.0, "unit": "$"},
    "DOLAR/TRY": {"price": 31.42, "vol": 0.02, "unit": "₺"},
    "BITCOIN": {"price": 62500.0, "vol": 200.0, "unit": "$"}
}

# --- BAŞLIK ---
st.title("💎 ELITE INVEST | PRO YATIRIM TERMİNALİ")
st.caption(f"Durum: Canlı Simülasyon Aktif | Son Güncelleme: {datetime.now().strftime('%H:%M:%S')}")

# 3. ÜST PANEL: CANLI RAKAMLAR
c1, c2, c3, c4 = st.columns(4)
current_prices = {}
for i, (name, m) in enumerate(markets.items()):
    # Rastgele küçük değişimler ekleyerek canlı hissi veriyoruz
    p = round(m['price'] + np.random.uniform(-m['vol'], m['vol']), 2)
    current_prices[name] = p
    [c1, c2, c3, c4][i].metric(name, f"{p} {m['unit']}", f"{np.random.uniform(-1.5, 1.5):.2f}%")

st.divider()

# 4. ANA GÖVDE: SOL (PROFİL) & SAĞ (GRAFİK)
col_left, col_right = st.columns([1, 2.2])

with col_left:
    st.subheader("👤 Yatırımcı Profili")
    with st.container(border=True):
        isim = st.text_input("Adınız Soyadınız", "Elite Kullanıcı")
        miktar = st.number_input("Yatırım Miktarı (₺)", min_value=1000, value=50000, step=5000)
        risk = st.select_slider("Risk Tercihi", options=["Düşük", "Orta", "Yüksek"])
        vade = st.selectbox("Yatırım Vadesi", ["Kısa Vade (0-1 Yıl)", "Orta Vade (1-3 Yıl)", "Uzun Vade (3+ Yıl)"])
        
        # Grafik Seçimi Buraya Bağlı
        secili_piyasa = st.selectbox("İzlenecek Piyasa", list(markets.keys()))
        
        st.write("##")
        analiz_btn = st.button("STRATEJİ OLUŞTUR")

    if analiz_btn:
        st.toast("Yapay Zeka Analiz Ediyor...")
        st.subheader("📋 Özel Strateji Raporu")
        if risk == "Düşük":
            st.success(f"Merhaba {isim}, ana paranı korumaya odaklandık. {miktar*0.7:.0f}₺ Altın ve {miktar*0.3:.0f}₺ Para Piyasası Fonu öneriyoruz.")
        elif risk == "Orta":
            st.info(f"Merhaba {isim}, dengeli bir sepet oluşturduk. {miktar*0.5:.0f}₺ BIST 100 ve {miktar*0.5:.0f}₺ Eurobond alabilirsin.")
        else:
            st.warning(f"Merhaba {isim}, agresif büyüme hedefindeyiz. {miktar*0.6:.0f}₺ NASDAQ Hisseleri ve {miktar*0.4:.0f}₺ Bitcoin önerilir.")

with col_right:
    st.subheader(f"📊 {secili_piyasa} Mum Grafiği (Canlı)")
    
    # Mum Verisi Oluştur
    m_info = markets[secili_piyasa]
    dates, opens, highs, lows, closes = generate_candle_data(m_info['price'], m_info['vol'])
    
    # Plotly Mum Grafiği
    fig = go.Figure(data=[go.Candlestick(
        x=dates, open=opens, high=highs, low=lows, close=closes,
        increasing_line_color='#00ff88', # Yükseliş Yeşil
        decreasing_line_color='#ff3333'  # Düşüş Kırmızı
    )])
    
    fig.update_layout(
        template="plotly_dark",
        height=500,
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="#11141c",
        plot_bgcolor="#11141c",
        xaxis_rangeslider_visible=False # Alt çubuğu gizle daha şık dursun
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Teknik Bilgi Notu
    st.info(f"💡 **Uzman Notu:** {secili_piyasa} şu an teknik olarak {np.random.choice(['aşırı alım', 'toplanma', 'kar satışı'])} bölgesinde görünüyor.")