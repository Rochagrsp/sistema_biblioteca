import streamlit as st

st.title("Sistema de Biblioteca")
if "livros" not in st.session_state:
    st.session_state.livros=[]
st.subheader("Cadrastrar Livro")
nome_livro=st.text_input("Nome do livro")
autor=st.text_input('Autor')

if st.button("Cadastrar Livro"):
    if nome_livro!="":
        livro={
            "nome":nome_livro,
            "autor":autor,
            "emprestado":False
        }
        st.session_state.livros.append(livro)
        st.success("Livros cadastrado com sucesso!")
st.subheader("livros Cadastrados")
if len(st.session_state.livros)==0:
    st.warning("Nenhum livro cadastrado")
else:
    for i,livro in enumerate(st.session_state.livros):
        st.write(f"Nome do livro:{livro["nome"]}")
        st.write(f"Autor:{livro["autor"]}")

        if livro["emprestado"]==False:
            st.success("Disponivel")
        else:
            st.error("Emprestado")
        col1,col2=st.columns(2)
    with col1:
        if st.button("Emprestar", key=f"emp{i}"):
            st.session_state.livros[i]["emprestado"]=True
            st.rerun()
    with col2:
        if st.button("Devolver",key=f"dev{i}"):
            st.session_state.livros[i]["emprestado"]=False
            st.rerun()
    st.divider()

