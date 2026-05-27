import yt_dlp
import io

class YouTubeDownloaderService:
    def __init__(self):
        pass

    def get_video_stream(self, url: str, resolution: str):
        """
        Extrai o vídeo e retorna os bytes na memória para o Streamlit,
        evitando timeouts de disco no servidor.
        """
        res_num = resolution[:-1]
        
        # Estratégia de formato compatível com download direto sem merge complexo
        res_format = f"best[height<={res_num}][ext=mp4]/best"
        
        ydl_opts = {
            'format': res_format,
            'quiet': True,
            'no_warnings': True,
            'extractor_args': {
                'youtube': {
                    'player_client': ['ios', 'android', 'web_embedded']
                }
            }
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Extrai as informações do vídeo
            info = ydl.extract_info(url, download=False)
            video_url = info.get('url')
            title = info.get('title', 'video')
            ext = info.get('ext', 'mp4')
            
            return video_url, f"{title}.{ext}"
