import streamlit as st 
import appdirs as ad
ad.user_cache_dir=lambda *args: "/tmp"
st.title("Welcome to Shohijahon's Investment Co.")
st.write(' This is the best investment company in Tajikistan')
image_url="https://www.google.com/url?sa=i&url=https%3A%2F%2Fwww.bankrate.com%2Finvesting%2Fgrowth-investing%2F&psig=AOvVaw3W59TvCQfbo9WFBTfWYhdD&ust=1761281752732000&source=images&cd=vfe&opi=89978449&ved=0CBUQjRxqFwoTCJjQj_zDuZADFQAAAAAdAAAAABAE"
st.image(image_url)




