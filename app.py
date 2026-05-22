import streamlit as st
import yfinance as yf
import datetime

# 画面の基本設定
st.set_page_config(page_title="Nikkei 225 Morning Signal", layout="centered")

st.title("📊 日経平均 寄り付き判断ダッシュボード")
today = datetime.date.today().strftime("%Y/%m/%d")
st.subheader(f"📅 本日の判定データ（{today} 時点）")

st.write("---")
st.write("🔄 インターネットから最新のデータを自動取得中...")

try:
    # NYダウとドル円の最新データを yfinance から取得
    dow_data = yf.Ticker("^DJI").history(period="2d")
    jpy_data = yf.Ticker("JPY=X").history(period="2d")

    dow_close = dow_data['Close'].iloc[-1]
    dow_prev = dow_data['Close'].iloc[-2]
    dow_change = dow_close - dow_prev
    dow_pct = (dow_change / dow_prev) * 100
    jpy_close = jpy_data['Close'].iloc[-1]

    st.success("✅ データの取得に成功しました！")
    
    # 画面に分かりやすく表示
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="🇺🇸 NYダウ 終値", value=f"${dow_close:,.2f}", delta=f"{dow_change:+,.2f} ({dow_pct:+.2f}%)")
    with col2:
        st.metric(label="💵 ドル円（USD/JPY）", value=f"¥{jpy_close:.2f}")

    # 仮のロジック判断
    st.write("---")
    st.subheader("💡 今朝の方針（仮）")
    if dow_pct > 0:
        st.info("🚀 NYダウがプラスのため：【1570】日経レバ 買い目線")
    else:
        st.error("📉 NYダウがマイナスのため：【1357】日経インバース 買い目線")

except Exception as e:
    st.error(f"データの取得に失敗しました: {e}")

st.write("---")
st.caption("※このデータはインターネットから自動で取得されています。")