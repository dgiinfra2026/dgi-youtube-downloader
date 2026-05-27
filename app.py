import streamlit as st
import os
from downloader import YouTubeDownloaderService

# Configuração da página
st.set_page_config(page_title="YouTube Downloader", page_icon="🎥", layout="centered")

st.title("🎥 YouTube Video Downloader")
st.markdown("Cole a URL do vídeo abaixo, escolha a resolução e faça o download.")

# Inicializa o serviço
downloader = YouTubeDownloaderService()

# 1. Input da URL
url = st.text_input("URL do Vídeo:", placeholder="https://www.youtube.com/watch?v=...")

# 3. Escolha da resolução (Adaptado para 480p, que é o padrão real do YT próximo a 420p, e 720p)
resolution = st.selectbox("Escolha a resolução:", ["720p", "480p"])

# 2. Botão de Download
if st.button("Preparar Download", use_container_width=True):
    if url:
        with st.spinner("Processando e baixando o vídeo... Isso pode levar alguns segundos."):
            try:
                # Executa o download no servidor/máquina local
                file_path = downloader.download_video(url, resolution)
                
                if os.path.exists(file_path):
                    st.success("Vídeo processado com sucesso!")
                    
                    # Disponibiliza o botão de download nativo do navegador para o usuário
                    with open(file_path, "rb") as file:
                        st.download_button(
                            label="Clique aqui para Salvar o Arquivo",
                            data=file,
                            file_name=os.path.basename(file_path),
                            mime="video/mp4",
                            use_container_width=True
                        )
            except Exception as e:
                st.error(f"Ocorreu um erro ao baixar o vídeo: {e}")
    else:
        st.warning("Por favor, insira uma URL válida.")