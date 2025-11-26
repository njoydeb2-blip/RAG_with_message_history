import streamlit as st
from langchain_chroma import Chroma
from langchain_classic.chains import create_history_aware_retriever,create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_cerebras import ChatCerebras
import os
from dotenv import load_dotenv
load_dotenv()
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader



os.environ["HF_TOKEN"]=os.getenv("HF_TOKEN")
# embedding=HuggingFaceEmbeddings(model="all-MiniLM-L6-v2")
embedding = HuggingFaceEmbeddings(
    model_name="intfloat/e5-small",
    encode_kwargs={"normalize_embeddings": True}
)



# Streamlit setup
st.title("CONVERSATIONAL RAG WITH PDF UPLOAD AND CHATHISTORY")
st.write(">> UPLOAD PDF AND CHAT WITH THEIR CONTENT")

api_key = st.text_input("Enter your Cerebras api key: ", type="password")

if not api_key:
    # st.warning("⚠️ Please enter your API key to continue.")
    st.stop()  # stops execution of the rest of the script


if api_key:
    
        llm=ChatCerebras(api_key=api_key,model="gpt-oss-120b")
        session_id=st.text_input("SESSION ID", value='default_session')

        # # Statefully manage chat history
        if "store" not in st.session_state:
            st.session_state.store={}
        upload_files=st.file_uploader("Choose a PDF file", type="pdf",accept_multiple_files=True)
        if upload_files:
            documents=[]
            for upoloaded_file in upload_files:
                temppdf="./temp.pdf"
                with open(temppdf,"wb") as file:
                    file.write(upoloaded_file.getvalue())
                loader=PyPDFLoader(temppdf)
                docs=loader.load()
                documents.extend(docs)
            

            # Split text
            text_splitter=RecursiveCharacterTextSplitter(chunk_size=5000,chunk_overlap=200)
            split=text_splitter.split_documents(documents)
            vectore_store=Chroma.from_documents(documents=split,embedding=embedding)
            retriver=vectore_store.as_retriever()
        
            contextual_q_system_prompt=(
                "Given a chat history and latest user question "
                "which might reference context in the chat history, "
                "formulate a stand alone question which can be understood "
                "without the chat history do not answer the question ,"
                "just reformulate it if needed and otherwise return it as it is."
            )
            contextual_q_prompt=ChatPromptTemplate.from_messages(
                [
                    ("system",contextual_q_system_prompt),
                    MessagesPlaceholder("chat_history"),
                    ("human","{input}")
                ]
            )

            history_aware_retriver=create_history_aware_retriever(llm,retriver,contextual_q_prompt)


            ## QA prompt
            system_prompt=(
                "you are an assistent for an question-answring task. "
                "Use the following piece of retrived context to answer"
                "the question. If you don't know the answer, say that"
                "you don't know humblely. Use three sentence maximum and keep the"
                "answer concise."
                "\n\n"
                "{context}"
            )


            qa_prompt=ChatPromptTemplate.from_messages(
                [
                    ("system",system_prompt),
                    MessagesPlaceholder("chat_history"),
                    ("human","{input}")
                ]
            )

            question_answer_chain=create_stuff_documents_chain(llm,qa_prompt)

            rag_chain=create_retrieval_chain(history_aware_retriver,question_answer_chain)

            def get_session_history(session_id:str)->BaseChatMessageHistory:
                if session_id not in st.session_state.store:
                    st.session_state.store[session_id]=ChatMessageHistory()
                return st.session_state.store[session_id]
            
            conversational_rag_chain=RunnableWithMessageHistory(rag_chain,get_session_history,
                                                                input_messages_key="input",
                                                                history_messages_key="chat_history",
                                                                output_messages_key="answer")
            user_input=st.text_input("What you want to know?")
            if user_input:
                session_history=get_session_history("user1")
                response=conversational_rag_chain.invoke(
                    {"input":user_input},
                    config={
                        "configurable":{"session_id":session_id}
                    }
                )
            
                st.write(f"{response['answer']}")
                






