import streamlit as st
st.set_page_config(
    page_title="Trading App", 
    page_icon=":chart_with_downwards_trend:", 
    layout="wide"
    )
st.title("Trading Guide App :bar_chart:")
st.header("We provide the Greatest Platform to collect all your trading needs")
st.image("app.png.jpg")
st.markdown("## we provide the following services :")
st.markdown("#### :one: Stock information")
st.write("Through this page ypu can get all the information about a stock. ")
st.markdown("#### :two: Stock  Prediction")
st.write("you can explore the stock prediction page to get the future price of a stock.")
st.markdown("#### :three: CAPM return") 
st.write("Discover the CAPM return page to calculate the expected return of a stock using the Capital Asset Pricing Model (CAPM).")              
st.markdown("#### :four: CAPM Beta")
st.write("Calculates beta and expected return for individual stocks.")    