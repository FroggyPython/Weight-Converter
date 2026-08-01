import streamlit as st

st.title('Weight Converter')
st.subheader('Convert Kg to Lbs')

weight = st.text_input('What is your weight? ')
scale_L = st.button('(L)bs')
scale_K = st.button('(K)g')

if weight:
    if scale_L:
        st.write('Weight in kg:', round((int (weight) / 2.205),2))
    elif scale_K:
        st.write("Weight in Lbs:", round((int (weight) * 2.205), 2))


st.write('Sincerely: Frop⊂二二二（＾ω＾）二⊃')
