import streamlit as st
import os
import time
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.llms import Ollama
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
# Importações novas e mais seguras:
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# Configurações do Ollama
LLM_MODEL = "phi3" 
EMBEDDING_MODEL = "nomic-embed-text"

st.set_page_config(page_title="Chatbot PI-V", page_icon="🤖")
st.title("🤖 Chatbot RAG Local - PI-V")
st.caption(f"Rodando 100% offline com Ollama ({LLM_MODEL})")

DOC_DIR = "documentos"

@st.cache_resource
def load_and_process_document():
    embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL)
    
    # 1. O "Pulo do Gato": Tenta carregar o banco se ele já existir (Rápido!)
    if os.path.exists("faiss_index"):
        return FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
    
    # 2. Se o banco não existir, vai ler os PDFs (Demorado, mas só acontece 1 vez)
    if not os.path.exists(DOC_DIR) or not os.listdir(DOC_DIR):
        return None
    
    with st.spinner('Vetorizando documentos (Isso só vai demorar desta vez!)...'):
        loader = PyPDFDirectoryLoader(DOC_DIR)
        docs = loader.load()
        
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1500, chunk_overlap=300)
        splits = text_splitter.split_documents(docs)
        
        vectorstore = FAISS.from_documents(splits, embeddings)
        
        # Salva o banco processado em uma pasta local
        vectorstore.save_local("faiss_index")
        
        return vectorstore

vectorstore = load_and_process_document()

if vectorstore is None:
    st.error(f"Arquivo '{DOC_DIR}' não encontrado. Coloque os PDFs na pasta 'documentos'.")
else:
    llm = Ollama(model=LLM_MODEL, temperature=0.2)
    retriever = vectorstore.as_retriever(
    search_type="mmr", 
    search_kwargs={"k": 6, "fetch_k": 20}
)
    
    system_prompt = (
    "Você é um analista de dados especialista na documentação do projeto PI-V. "
    "Responda SEMPRE em Português do Brasil. "
    "Sua única fonte de verdade é o contexto fornecido abaixo. Analise-o cuidadosamente. "
    "Se a resposta não estiver explicitamente contida no contexto fornecido, "
    "diga EXATAMENTE a seguinte frase: 'Não encontrei informações suficientes no documento para responder a essa pergunta.' "
    "Não invente leis, não deduza informações e não utilize conhecimentos externos.\n\n"
    "Contexto recuperado:\n{context}"
)
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
    ])
    
    # Nova estrutura RAG que ignora o langchain.chains e usa LCEL puro
    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    rag_chain = (
        {"context": retriever | format_docs, "input": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    # Interface de Chat
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Carrega o histórico de mensagens
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            # Se a mensagem for do assistente e tiver métricas salvas, exibe de forma discreta
            if "metrics" in message:
                m = message["metrics"]
                cols = st.columns(3)
                cols[0].caption(f"⏱️ **Latência:** {m['latency']:.2f}s")
                cols[1].caption(f"🪙 **Tokens (Est.):** ~{m['tokens']}")
                cols[2].caption(f"💸 **Custo:** R$ 0,00")

    if user_input := st.chat_input("Faça uma pergunta sobre a documentação..."):
        # Adiciona e exibe a mensagem do usuário
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        # Adiciona e exibe a resposta do assistente
        with st.chat_message("assistant"):
            with st.spinner("Buscando nos documentos e gerando resposta..."):
                
                # 1. Inicia o cronômetro para medir a latência
                start_time = time.time()
                
                # 2. Invoca o modelo (RAG)
                answer = rag_chain.invoke(user_input)
                
                # 3. Para o cronômetro
                end_time = time.time()
                latency = end_time - start_time
                
                # 4. Cálculo estimado de tokens (Regra prática: 1 palavra ≈ 1.3 tokens)
                input_tokens = int(len(user_input.split()) * 1.3)
                output_tokens = int(len(answer.split()) * 1.3)
                total_tokens = input_tokens + output_tokens
                
                # Exibe a resposta em texto
                st.markdown(answer)
                
                # 5. Cria 3 colunas no Streamlit para exibir as métricas lado a lado
                cols = st.columns(3)
                cols[0].caption(f"⏱️ **Latência:** {latency:.2f}s")
                cols[1].caption(f"🪙 **Tokens (Est.):** ~{total_tokens}")
                cols[2].caption(f"💸 **Custo:** R$ 0,00")
                
                # 6. Salva a resposta e as métricas no histórico da sessão
                st.session_state.messages.append({
                    "role": "assistant", 
                    "content": answer,
                    "metrics": {"latency": latency, "tokens": total_tokens}
                })