import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Streamlit page config
st.set_page_config(page_title="Punks Analysis", layout="centered")

st.title("Crypto Punks Dataset Analysis")

# File upload
uploaded_file = st.file_uploader("Upload punks.csv file", type=["csv"])
if uploaded_file is not None:
    # Read CSV
    df_punks = pd.read_csv(uploaded_file, encoding='unicode_escape')

    # Create new variable: Ratio of Currency
    df_punks['Ratio of Currency'] = df_punks['USD'] / df_punks['Crypto']
    st.subheader("Data Preview")
    st.write(df_punks.head())

    # Scatterplot: USD vs Crypto
    st.subheader("Scatterplot: USD vs. Crypto (ETH)")
    fig1, ax1 = plt.subplots()
    sns.scatterplot(x=df_punks['Crypto'], y=df_punks['USD'], ax=ax1)
    ax1.set_title('USD vs. Crypto (ETH)')
    st.pyplot(fig1)

    # Scatterplot: USD vs Crypto with Type as hue
    st.subheader("Scatterplot: USD vs. Crypto by Type")
    fig2, ax2 = plt.subplots()
    sns.scatterplot(x=df_punks['Crypto'], y=df_punks['USD'], hue=df_punks['Type'], ax=ax2)
    ax2.set_title('USD vs. Crypto (ETH) by Type')
    st.pyplot(fig2)

    # Histogram of Crypto
    st.subheader("Histogram of Crypto")
    fig3, ax3 = plt.subplots()
    sns.histplot(x=df_punks['Crypto'], binwidth=2.5, ax=ax3)
    ax3.set_title('Histogram of Crypto')
    st.pyplot(fig3)

    # Boxplot: Slots by Type
    st.subheader("Box Plot of Slots by Type")
    fig4, ax4 = plt.subplots()
    sns.boxplot(x=df_punks['Type'], y=df_punks['Slots'], ax=ax4)
    ax4.set_title('Box Plot of Slots by Types')
    st.pyplot(fig4)

    # Boxplot: Crypto by Skin
    st.subheader("Box Plot of Crypto by Skin")
    fig5, ax5 = plt.subplots()
    sns.boxplot(x=df_punks['Skin'], y=df_punks['Crypto'], ax=ax5)
    ax5.set_title('Box Plot of Crypto by Skin')
    st.pyplot(fig5)

else:
    st.warning("Please upload the 'punks.csv' file to begin the analysis.")
