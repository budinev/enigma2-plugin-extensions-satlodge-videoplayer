# -*- coding: utf-8 -*-
from os import path as os_path, listdir
from Components.MenuList import MenuList
from Components.MultiContent import MultiContentEntryText, MultiContentEntryPixmapAlphaTest
from enigma import eListboxPythonMultiContent, gFont, RT_HALIGN_LEFT
from Tools.LoadPixmap import LoadPixmap
from Tools.Directories import resolveFilename, SCOPE_CURRENT_SKIN

def FileEntryComponent(name, directory, is_directory):
    res = [(directory, is_directory, name)]
    # Nome del file/cartella
    res.append(MultiContentEntryText(pos=(45, 1), size=(800, 30), font=0, flags=RT_HALIGN_LEFT, text=str(name)))
    
    # Icona
    png_path = "extensions/directory.png" if is_directory else "extensions/file.png"
    png = LoadPixmap(resolveFilename(SCOPE_CURRENT_SKIN, png_path))
    if png:
        res.append(MultiContentEntryPixmapAlphaTest(pos=(10, 5), size=(25, 25), png=png))
    return res

class FileList(MenuList):
    def __init__(self, directory, showFiles=True):
        MenuList.__init__(self, [], enableWrapAround=True, content=eListboxPythonMultiContent)
        self.l.setFont(0, gFont("Regular", 22))
        self.l.setItemHeight(35)
        self.showFiles = showFiles
        if directory is None:
            self.showMountpoints()
        else:
            self.directory = directory
            self.refresh()

    def showMountpoints(self):
        self.directory = None
        self.list = []
        import os
        
        # Scansioniamo la cartella /media dove Enigma2 monta i dispositivi
        if os.path.exists("/media/"):
            devices = os.listdir("/media/")
            for device in devices:
                target_path = os.path.join("/media/", device)
                # Se è una cartella ed è montata, la aggiungiamo alla lista
                if os.path.isdir(target_path) and not device.startswith('.'):
                    # Rendiamo il nome leggibile (es. hdd -> DISCO HDD)
                    display_name = "DISCO: " + device.upper()
                    self.list.append(FileEntryComponent(display_name, target_path + "/", True))
        
        # Aggiungiamo sempre la Root come ultima opzione
        self.list.append(FileEntryComponent("MEMORIA INTERNA (ROOT)", "/", True))
        
        self.l.setList(self.list)

    def refresh(self):
        self.list = []
        try:
            if self.directory and self.directory != "/":
                self.list.append(FileEntryComponent(".. [TORNA AI DISCHI]", None, True))
            files = listdir(self.directory)
            files.sort(key=lambda x: x.lower())
            for f in files:
                if f.startswith('.'): continue
                path = os_path.join(self.directory, f)
                if os_path.isdir(path):
                    self.list.append(FileEntryComponent(f, path + "/", True))
                # ... (nella funzione refresh del tuo Filelist.py)
                elif self.showFiles:
                    # LISTA COMPLETA ESTENSIONI
                    extensions = (
                        ".mp4", ".mkv", ".avi", ".ts", ".m2ts", ".flv", ".wmv", ".mov",
                        ".mp3", ".wav", ".flac", ".m3u", ".m3u8", ".jpg", ".png"
                    )
                    if f.lower().endswith(extensions):
                        self.list.append(FileEntryComponent(f, path, False))
        except: pass
        self.l.setList(self.list)

    def getFilename(self):
        return self.getCurrent()[0][0] if self.getCurrent() else None

    def canDescent(self):
        return self.getCurrent()[0][1] if self.getCurrent() else False

    def descent(self):
        selection = self.getFilename()
        if selection is None:
            self.showMountpoints()
        else:
            self.directory = selection
            self.refresh()
