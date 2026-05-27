import streamlit as st
from downloader import YouTubeDownloaderService

st.set_page_config(page_title="YouTube Downloader Pro", page_icon="🎥", layout="centered")

st.title("🎥 YouTube Video Downloader")
st.markdown("Se o download demorar, a barra de progresso abaixo mostrará o status.")

downloader = YouTubeDownloaderService()

url = st.text_input("URL do Vídeo:", placeholder="https://www.youtube.com/watch?v=...")
resolution = st.selectbox("Escolha a resolução:", ["720p", "480p"])

if url:
    # Criamos uma área de status para o usuário não ficar no escuro
    status_placeholder = st.empty()
    status_placeholder.info("🔍 Analisando conexões do YouTube... Aguarde.")
    
    try:
        # Obtém o link direto do servidor do YouTube
        stream_url, filename = downloader.get_video_stream(url, resolution)
        
        status_placeholder.success(f"✅ Vídeo encontrado: {filename}")
        
        st.markdown("### Seu download está pronto!")
        # Rota de arquitetura limpa: O link de download aponta direto para o fluxo do YT
        st.video(stream_url) # Mostra um player do próprio vídeo para testar se funcionou
        
        st.markdown(f"[📥 Clique aqui para baixar o vídeo direto]({stream_url})")
        st.caption("Nota: Clique com o botão direito no link acima e escolha 'Salvar link como...' se o download não iniciar automaticamente.")

    except Exception as e:
        status_placeholder.error(f"❌ Erro detectado no servidor: {str(e)}")
