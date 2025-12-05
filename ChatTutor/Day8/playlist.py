class Song:
    def __init__(self, title, artist):
        self.title = title 
        self.artist = artist 
        self.next = None 
        self.prev = None 

    
    def __repr__(self):
        return f"{self.title} by {self.artist}"




class Playlist:
    def __init__(self):
        self.head = None 
        self.tail = None 
        self.current = None

    
    def add_song(self, title, artist):
        """Add a song to the end of playlist"""
        new_song = Song(title, artist)
        if not self.head:
            self.head = self.tail = self.current = new_song
        else:
            self.tail.next = new_song
            new_song.prev = self.tail 
            self.tail = new_song
        print(f"🎵 Added: {title} by {artist}")


    def play_next(self):
        """Move to the next song"""
        if not self.current:
            print("No songs in playlist.")
            return
        if not self.current.next:
            print("🚫 You’re at the last song.")
        else:
            self.current = self.current.next
            print(f"▶️ Now playing: {self.current}")


    def play_prev(self):
        """Move tp the previous song"""
        if not self.current:
            print("No songs in playlist.")
            return 
        if not self.current.prev:
            print("🚫 You’re at the first song.")
        else:
            self.current = self.current.prev
            print(f"⏮️ Now playing: {self.current}")

        
    def current_song(self):
        """Show currently playing song"""
        if not self.current:
            print("No current song")
        else:
            print(f"🎶 Currently playing: {self.current}")


    def remove_song(self, title):
        """Remove a song by title"""
        song = self.head
        while song:
            if song.title == title:
                # Update previous node
                if song.prev:
                    song.prev.next = song.next
                else:
                    self.head = song.next 

                # Update next node
                if song.next:
                    song.next.prev = song.prev 
                else:
                    self.tail = song.prev

                # Adjust current song if deleted one was current
                if self.current == song:
                    self.current = song.next or song.prev 
                print(f"❌ Removed: {title}")
                return 

            song = song.next
        print(f"⚠️ Song '{title}' not found.")


    def show_playlist(self):
        """Display the playlist"""
        if not self.head:
            print("🎵 Playlist is empty.")
            return 
        
        print("\n📻 Current Playlist:")
        song = self.head 
        while song:
            marker = marker = "🎧" if song == self.current else "  "
            print(f"{marker} {song.title} by {song.artist}")
            song = song.next 



# from playlist import Playlist

if __name__ == "__main__":
    pl = Playlist()
    pl.add_song("Dream On", "Aerosmith")
    pl.add_song("Billie Jean", "Michael Jackson")
    pl.add_song("Shape of You", "Ed Sheeran")

    pl.show_playlist()

    pl.current_song()
    pl.play_next()
    pl.play_next()
    pl.play_next()
    pl.play_prev()

    pl.remove_song("Billie Jean")
    pl.show_playlist()
