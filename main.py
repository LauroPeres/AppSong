import flet as ft
import flet_audio as fta
import search as sr
import time
from storage import *
import url

path = url.getPath()


def getPath(url):
    return url

def main(page: ft.Page):
    playlists = load_playlists()
    main_container_ref = None 
    playlist_list_container = ft.Column([], scroll=ft.ScrollMode.AUTO, height=200, expand=True)
    musics = ft.Column([], scroll=ft.ScrollMode.AUTO, height=200,expand=True)
    text = ft.Text(size=30, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)
    
    # FIXED ROW
    def colorRow(e, cor_inicial):
        if e.data == "true":
            e.control.icon_color = ft.Colors.WHITE
        else:
            e.control.icon_color = cor_inicial
        e.control.update() 
        page.update() 

    cor_inicial = ft.Colors.with_opacity(0.3, ft.Colors.WHITE)
    fixedRow = ft.Container(
        content=ft.Row(
            controls=[
                ft.IconButton(ft.Icons.LIBRARY_BOOKS, 
                    expand=True, 
                    on_click=lambda _: main_page(),
                    icon_color=cor_inicial,
                    hover_color=ft.Colors.with_opacity(0.3, ft.Colors.WHITE),
                    on_hover=lambda e: colorRow(e, cor_inicial),
                ),
                ft.IconButton(ft.Icons.SEARCH, 
                    expand=True, on_click=lambda _: search_page(),
                    icon_color=cor_inicial,
                    hover_color=ft.Colors.with_opacity(0.3, ft.Colors.WHITE),
                    on_hover=lambda e: colorRow(e, cor_inicial) ,
                ),
            ]
        )
    )
        
    # MODAL
    name_field = ft.TextField(label="New Name", 
        color=ft.Colors.BLACK, 
        border_color=ft.Colors.BLACK,
        border=ft.Border.bottom, 
        label_style=ft.TextStyle(
        color=ft.Colors.GREY_600,                      
        )
    )
    
    modal = ft.Container(
        visible=False,
        alignment=ft.alignment.center,
        expand=True,
        bgcolor=ft.Colors.with_opacity(0.5, ft.Colors.BLACK),
        content=ft.Container(
            bgcolor=ft.Colors.GREY_200,
            expand=True,
            margin=10,
            width=420,
            height=160,
            border_radius=10,
            padding=20,
            content=ft.Column(
                controls=[
                    ft.Row(controls=[ft.Text("Create Playlist", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK)],alignment=ft.MainAxisAlignment.CENTER),
                    name_field,
                    ft.Row([
                        ft.ElevatedButton("Close",  
                            on_click=lambda e: close_modal(),expand=True,color=ft.Colors.WHITE),
                        ft.ElevatedButton("Create", color=ft.Colors.WHITE, 
                            on_click=lambda _: handle_create_playlist(),expand=True),
                    ], 
                    )
                ]
            )
        )
    )

    modal2 = ft.Container(
        visible=False,
        alignment=ft.alignment.center,
        expand=True,
        bgcolor=ft.Colors.with_opacity(0.5, ft.Colors.BLACK),
        content=ft.Container(
            bgcolor=ft.Colors.BLACK,
            border_radius=10,
            padding=20,
            content=ft.Column(
                controls=[
                    ft.Row(controls=[ft.Text("Choose a playlist", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)], alignment=ft.MainAxisAlignment.CENTER),              
                    playlist_list_container,
                    ft.Row([
                        ft.ElevatedButton("Cancel", 
                            expand=True,
                            on_click=lambda e: close_modal2(),
                            bgcolor=ft.Colors.with_opacity(0.2, ft.Colors.WHITE),
                            color=ft.Colors.WHITE), 
                    ], alignment=ft.MainAxisAlignment.END)
                ]
            )
        )
    )
    
    modal3 = ft.Container(
        visible=False,
        alignment=ft.alignment.center,
        expand=True,
        bgcolor=ft.Colors.with_opacity(0.5, ft.Colors.BLACK),
        content=ft.Container(
            bgcolor=ft.Colors.BLACK,
            border_radius=10,
            padding=20,
            content=ft.Column(
                controls=[
                    ft.Row(controls=[text], alignment=ft.MainAxisAlignment.CENTER),
                    musics,
                    ft.Row([
                        ft.ElevatedButton("Cancel", 
                            expand=True,
                            on_click=lambda e: close_modal3(),
                            bgcolor=ft.Colors.with_opacity(0.2, ft.Colors.WHITE),
                            color=ft.Colors.WHITE),
                    ], alignment=ft.MainAxisAlignment.END)
                ]
            )
        )
    )

    modal4 = ft.Container(
        visible=False,
        alignment=ft.alignment.center,
        expand=True,
        bgcolor=ft.Colors.with_opacity(0.5, ft.Colors.BLACK),
        content=ft.Container(
            bgcolor=ft.Colors.BLACK,
            border_radius=10,
            padding=20,
            content=ft.Column(
                controls=[
                    ft.Row(controls=[ft.Text("Choose a Playlist to Remove",size=30, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)], alignment=ft.MainAxisAlignment.CENTER),
                    playlist_list_container,
                    ft.Row([
                        ft.ElevatedButton("Cancel", 
                            expand=True,
                            on_click=lambda e: close_modal4(),
                            bgcolor=ft.Colors.with_opacity(0.2, ft.Colors.WHITE),
                            color=ft.Colors.WHITE),
                    ], alignment=ft.MainAxisAlignment.END)
                ]
            )
        )
    )

    modal5 = ft.Container(
        visible=False,
        alignment=ft.alignment.center,
        expand=True,
        bgcolor=ft.Colors.with_opacity(0.5, ft.Colors.BLACK),
        content=ft.Container(
            bgcolor=ft.Colors.BLACK,
            border_radius=10,
            padding=20,
            content=ft.Column(
                controls=[
                    ft.Text("Choose a Playlist to Remove", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                    playlist_list_container,
                    ft.Row([
                        ft.ElevatedButton("Cancel", 
                            expand=True,
                            on_click=lambda e: close_modal4()),
                    ], alignment=ft.MainAxisAlignment.END)
                ]
            )
        )
    )
    
    

    page.overlay.append(modal)
    page.overlay.append(modal2)
    page.overlay.append(modal3)
    page.overlay.append(modal4)
    page.overlay.append(modal5)
    
    
    # ============ Main Functions ============
    
    def createPlaylist(name):
        if not name.strip():
            return None
                
        playlist = {
            "id": len(playlists) + 1,
            "name": name,
            "songs": []
        }
        
        return playlist
    
    def createPlaylistWidget(playlist_data):
        return ft.Container(
            content=ft.Row([
                ft.Icon(ft.Icons.PLAYLIST_PLAY, color=ft.Colors.WHITE60),
                ft.Text(playlist_data["name"], size=16, expand=True, weight=ft.FontWeight.BOLD),
                ft.Text(f"{len(playlist_data['songs'])}", 
                       size=12, color=ft.Colors.GREY_600),
            ]),
            border=ft.border.all(2, ft.Colors.GREY_400),
            border_radius=8,
            padding=15,
            margin=ft.margin.only(bottom=5),
            on_click=lambda e: acessPlaylist(playlist_data),
            ink=True,
            bgcolor=ft.Colors.WHITE10,
        )
    
    def removeMusic(play, music):
        play["songs"].remove(music)
        save_playlists(playlists)
        page.update()
        acessPlaylist(play)

    def createMusicWidget(play, music):
        return ft.Container(
            content=ft.Row([
                ft.Icon(ft.Icons.MUSIC_NOTE, color=ft.Colors.GREY_600),
                ft.Text(music["title"], size=16, expand=True, weight=ft.FontWeight.BOLD),
                ft.Text(f"{int(music["duration"]//60)}:{int(music["duration"]%60):02d}", size=16),
                ft.IconButton(ft.Icons.DELETE,  icon_color=ft.Colors.GREY_600, on_click=lambda _: removeMusic(play, music))   
            ]),
            border=ft.border.all(2, ft.Colors.GREY_400),
            border_radius=8,
            padding=15,
            margin=ft.margin.only(bottom=5),
            on_click=lambda e: runMusic(play, music),
            ink=True,
            bgcolor=ft.Colors.WHITE10,
        )
    
    def handle_create_playlist():
        nonlocal main_container_ref
        playlist = createPlaylist(name_field.value)
        if playlist:
            playlists.append(playlist)
            save_playlists(playlists)
            playlist_widget = createPlaylistWidget(playlist)

            if main_container_ref:
                main_container_ref.content.controls.append(playlist_widget)
            
            close_modal()
            main_page()
            page.update()
            return playlist
        
        return None
    
    def close_modal():
        modal.visible = False
        name_field.value = ""
        page.update()
    
    def open_modal():
        modal.visible = True
        page.update()

    def close_modal2():
        modal2.visible = False
        page.update()
        main_page()
    
    def close_modal3():
        modal3.visible = False
        page.update()
        main_page()
    
    def close_modal4():
        modal4.visible = False
        page.update()
        main_page()
    
    
    def acessPlaylist(play):
        page.clean()
        text.value = play["name"] 
        musics.controls = [
            createMusicWidget(play, music) for music in play["songs"]
        ]
        modal3.visible = True
        page.update()


    
    def main_page():
        nonlocal main_container_ref
        
        page.clean()
        page.title = "Song App"
        page.window.width = 700
        page.window.height = 650
        page.theme_mode = ft.ThemeMode.DARK
        
        
        text = ft.Text("Playlists", size=40)
        new = ft.ElevatedButton(
            text="New Playlist",  
            icon=ft.Icons.ADD, 
            expand=True,
            on_click=lambda _: open_modal(),
            bgcolor=ft.Colors.with_opacity(0.2, ft.Colors.WHITE),
            color=ft.Colors.WHITE,  
        )
        remove = ft.ElevatedButton(
            text="Remove Playlist",  
            icon=ft.Icons.REMOVE, 
            expand=True,  
            on_click=lambda _: removePlaylist(),
            bgcolor=ft.Colors.with_opacity(0.2, ft.Colors.WHITE),
            color=ft.Colors.WHITE,  
        )
        
        
        playlist_widgets = []
        for playlist in playlists:
            playlist_widgets.append(createPlaylistWidget(playlist))
        

        main_container_ref = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(controls=[text], alignment=ft.MainAxisAlignment.CENTER), 
                    ft.Row(controls=[new, remove]),
                    ft.Container(
                        content=ft.Column(
                            controls=playlist_widgets,
                            scroll=ft.ScrollMode.AUTO
                        ),
                        expand=True,
                        padding=10
                    )
                ]
            ),
            expand=True,
        )
        
        page.add(
            ft.Column(
                expand=True,
                controls=[
                    main_container_ref,
                    fixedRow,
                ]
            )
        )
    
    def search_page():
        page.clean()    
        page.title = "Song App"
        page.window.width = 700
        page.window.height = 650
        page.theme_mode = ft.ThemeMode.DARK

        text = ft.TextField(label="Enter you music", expand=True, border_color=ft.Colors.with_opacity(0.5, ft.Colors.WHITE),label_style=ft.TextStyle(color=ft.Colors.GREY_600))
        send = ft.IconButton(ft.Icons.SEND, on_click=lambda _:search_music(text.value), icon_color=ft.Colors.GREY_600)
        
        row = ft.Container(content=ft.Row(controls=[text,send]), padding=10)
        column = ft.Column()
        
        


        mainlyContainer = ft.Container(
            content=ft.ListView(
                controls=[row,
                          column]
            ),
            expand=True,
            )
        
        

        page.add(
            ft.Column(
                expand=True,
                controls=[
                    mainlyContainer, 
                    fixedRow,  
                ]
            )
        )

        def search_music(value):
            column.controls = []
            page.update()
            searcher = sr.LocalMusicSearcher(path)
            searcher.build_index()
            results = searcher.search(value)
            for result in results:
                addButton = ft.IconButton(ft.Icons.ADD, on_click=lambda e, r=result: saveMusic(r), icon_color=ft.Colors.WHITE)
                text = ft.Text(result["title"])
                row2 = ft.Row(controls=[addButton,text])
                column.controls.append(row2)
            page.update()

    def saveMusic(result):
        def createWidget(playlist):    
            return ft.Container(
            content=ft.Row([
                ft.Icon(ft.Icons.PLAYLIST_ADD, color=ft.Colors.WHITE),
                ft.Text(playlist["name"], size=16, expand=True, weight=ft.FontWeight.BOLD),
                ft.Text(f"{len(playlist['songs'])}", 
                       size=12, color=ft.Colors.GREY_600),
            ]),
            border=ft.border.all(2, ft.Colors.GREY_400),
            border_radius=8,
            padding=15,
            margin=ft.margin.only(bottom=5),
            on_click=lambda _: addMusic(result, playlist),
            ink=True,
            bgcolor=ft.Colors.WHITE10,
        )
        main_page()
        playlist_list_container.controls = [
            createWidget(playlist) for playlist in playlists
        ]
        modal2.visible = True
        page.update()

    def removePlaylist():
        def createWidget(playlist):    
            return ft.Container(
            content=ft.Row([
                ft.Icon(ft.Icons.PLAYLIST_REMOVE, color=ft.Colors.WHITE),
                ft.Text(playlist["name"], size=16, expand=True, weight=ft.FontWeight.BOLD),
                ft.Text(f"{len(playlist['songs'])}", 
                       size=12, color=ft.Colors.GREY_600),
            ]),
            border=ft.border.all(2, ft.Colors.GREY_400),
            border_radius=8,
            padding=15,
            margin=ft.margin.only(bottom=5),
            on_click=lambda _: removed(playlist),
            ink=True,
            bgcolor=ft.Colors.WHITE10,
        )
        playlist_list_container.controls = [
            createWidget(playlist) for playlist in playlists
        ]
        modal4.visible = True
        page.update()
    
    def removed(result):
        playlists.remove(result)
        save_playlists(playlists)
        close_modal4()
        

    def addMusic(result, playlist):
        new_music = {
            "path": result["path"],
            "title": result["title"],
            "artist": result["artist"],
            "album": result["album"],
            "duration": result["duration"]  
        }
        playlist["songs"].append(new_music)
        save_playlists(playlists)
        close_modal2()
    
    def runMusic(play, music):
        message = ft.Text(size=15, weight=ft.FontWeight.BOLD)
        audio = fta.Audio(
            src=music["path"],
            autoplay=True,
            volume=1.0,
            on_position_changed=lambda e: on_position_changed(e),
            on_state_changed=lambda e: on_state_changed(e),
        )
        page.overlay.append(audio)
        audio_state = {
            "playing": True,
            "current_position": 0.0,  
            "duration": music["duration"],
        }

        def on_state_changed(e):
            if e.data == "completed":
                nextMusic(e)

        progress_bar = ft.ProgressBar(width=300, value=0, expand=True, color=ft.Colors.GREY_600, height=10)
        current_time = ft.Text("0:00")
        total_time = ft.Text(f"{int(music['duration']//60)}:{int(music['duration']%60):02d}")
        def on_position_changed(e):
            if e.data:
                audio_state["current_position"] = float(e.data)/1000
                progress_bar.value =  audio_state["current_position"] / audio_state["duration"]
                mins = int(audio_state["current_position"] // 60)
                secs = int(audio_state["current_position"] % 60)
                current_time.value = f"{mins}:{secs:02d}"
                
                page.update()

        close_modal3()
        page.clean()
        
        def controlMusic(e):
            if audio_state["playing"]:
                audio.pause()
                time.sleep(0.5)
                control_btn.icon = ft.Icons.PLAY_ARROW
                audio_state["playing"] = False
            else:
                audio.resume()
                control_btn.icon = ft.Icons.PAUSE
                audio_state["playing"] = True
            
            page.update()
        
        def lastMusic(e):
            index = play["songs"].index(music)
            if index - 1 < 0:
                message.value = "This is the First song"
                time.sleep(3)
                message.value = ""
            else:            
                audio.release()
                page.overlay.remove(audio)
                time.sleep(2)
                runMusic(play, play["songs"][index-1])
        def nextMusic(e):
            index = play["songs"].index(music)
            if index + 1 >= len(play["songs"]):
                message.value = "This is the last song"
                time.sleep(3)
                message.value = ""
            else:            
                audio.release()
                page.overlay.remove(audio)
                time.sleep(2)
                runMusic(play, play["songs"][index+1])

        def returned(e):
            audio.release()
            page.overlay.remove(audio)
            time.sleep(1)
            main_page()

        # Buttons
        last_btn = ft.IconButton(ft.Icons.SKIP_PREVIOUS, on_click=lastMusic, icon_size=50, icon_color=cor_inicial,
            hover_color=ft.Colors.with_opacity(0.3, ft.Colors.WHITE),
            on_hover=lambda e: colorRow(e, cor_inicial))
        control_btn = ft.IconButton(ft.Icons.PAUSE, on_click=controlMusic, icon_size=50, icon_color=cor_inicial,
            hover_color=ft.Colors.with_opacity(0.3, ft.Colors.WHITE),
            on_hover=lambda e: colorRow(e, cor_inicial))
        next_btn = ft.IconButton(ft.Icons.SKIP_NEXT, on_click=nextMusic, icon_size=50, icon_color=cor_inicial,
            hover_color=ft.Colors.with_opacity(0.3, ft.Colors.WHITE),
            on_hover=lambda e: colorRow(e, cor_inicial))

        #Volume Slider
        def on_volume_change_end(e):
            volume_value = e.control.value / 100.0
            audio.volume = volume_value
            audio.update() 

        container = ft.Container(
            visible=True,
            content=ft.Column(controls=[
                ft.Row(controls=[ft.IconButton(ft.Icons.ARROW_BACK, bgcolor=ft.Colors.GREY_600, icon_color=ft.Colors.BLACK, on_click=returned),
                    ft.Text(music["title"], size=25, expand=True, weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_600)],
                    expand=True),
                ft.Container(content=ft.Row(controls=[ft.Icon(name=ft.Icons.MUSIC_NOTE_ROUNDED, size=250, color=ft.Colors.GREY_600)],
                    expand=True, alignment=ft.MainAxisAlignment.CENTER),
                    padding=30,
                    expand=True
                    ),
                ft.Row(controls=[message], alignment=ft.MainAxisAlignment.CENTER),
                ft.Row(controls=[current_time, progress_bar, total_time]),
                ft.Row(controls=[
                    ft.Icon(name=ft.Icons.VOLUME_MUTE, color=ft.Colors.GREY_600),
                    ft.Slider(width=140, active_color=ft.Colors.GREY_600, on_change_end=on_volume_change_end, min=0, max=100, value=100),
                    ft.Icon(name=ft.Icons.VOLUME_UP, color=ft.Colors.GREY_600),
                        ],alignment=ft.MainAxisAlignment.CENTER),
                ft.Row(controls=[last_btn, control_btn, next_btn], alignment=ft.MainAxisAlignment.CENTER),
            ]
            )
            )
        page.add(container)
        page.update()

    main_page()

ft.app(target=main)

