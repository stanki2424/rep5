import streamlit as st
author = st.text_input("ABTOP")
if st.button("Добави книгa"):
book = {
"title": title,
"author": author
}
st.session_state.books.append(book)
st.success("Книгата е добавена!")
st.write("### Списък с книги:") 
st.write(st.session_state.books)
