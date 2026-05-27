import os
import yt_dlp

class YouTubeDownloaderService:
    def __init__(self, download_path="./downloads"):
        self.download_path = download_path
        if not os.path.exists(self.download_path):
            os.makedirs(self.download_path)

    def download_video(self, url: str, resolution: str) -> str:
        """
        Baixa o vídeo na resolução escolhida usando apenas formatos 
        que já possuem áudio e vídeo juntos (evita a necessidade de FFmpeg).
        """
        # Remove o 'p' da string (ex: '720p' vira '720')
        res_num = resolution[:-1]
        
        # Esta regra diz: "Pegue o melhor formato que tenha vídeo E áudio juntos, 
        # cuja altura seja menor ou igual à escolhida, e dê preferência para MP4"
        res_format = f"best[height<={res_num}][ext=mp4]/best[height<={res_num}]/best"
        
        ydl_opts = {
            'format': res_format,
            'outtmpl': os.path.join(self.download_path, '%(title)s.%(ext)s'),
            'merge_output_format': 'mp4',
            # 🔑 Força o yt-dlp a usar clientes alternativos (como o da versão de iOS/Android)
            # que raramente pedem verificação de bot
            'extractor_args': {
                'youtube': {
                    'player_client': ['ios', 'android', 'web_embedded']
                }
            }
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            return filename
