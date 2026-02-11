import os
from tinytag import TinyTag

class LocalMusicSearcher:
    def __init__(self, music_folder):
        self.music_folder = music_folder
        self.music_index = []  
        
    def build_index(self):
        for root, dirs, files in os.walk(self.music_folder):
            for file in files:
                if file.endswith(('.mp3', '.wav', '.flac', '.m4a')):
                    filepath = os.path.join(root, file)
                    try:
                        tag = TinyTag.get(filepath)
                        self.music_index.append({
                            'path': filepath,
                            'title': tag.title or os.path.splitext(file)[0],
                            'artist': tag.artist or 'Unknown',
                            'album': tag.album or 'Unknown',
                            'duration': tag.duration
                        })
                    except:
                        self.music_index.append({
                            'path': filepath,
                            'title': os.path.splitext(file)[0],
                            'artist': 'Unknown',
                            'album': 'Unknown',
                            'duration': 0
                        })
    
    def search(self, query):
        query = query.lower()
        results = []
        
        for song in self.music_index:
            if (query in song['title'].lower() or 
                query in song['artist'].lower() or 
                query in song['album'].lower()):
                results.append(song)
        
        return results
