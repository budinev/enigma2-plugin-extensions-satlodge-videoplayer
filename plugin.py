# -*- coding: utf-8 -*-
from .Filelist import FileList
from Screens.Screen import Screen
from Screens.InfoBar import MoviePlayer as OrigMoviePlayer
from Plugins.Plugin import PluginDescriptor
from Components.Button import Button
from Components.ActionMap import ActionMap
from Components.MenuList import MenuList
from enigma import eServiceReference
from Components.Pixmap import Pixmap

SKIN_SATLODGE = """
<screen name="VideoPlayerSimple" position="center,center" size="1000,650" title="SatLodge VideoPlayer Simple">
    <eLabel position="0,0" size="1000,60" backgroundColor="#002d5a" zPosition="-1" />
    <widget name="filelist" position="20,80" size="960,480" scrollbarMode="showOnDemand" selectionColor="#f0a300" transparent="1" />
    <eLabel position="20,575" size="960,2" backgroundColor="#f0a300" />
    <widget name="key_red" position="20,590" size="220,40" font="Regular;22" halign="center" valign="center" backgroundColor="#9f1313" foregroundColor="#ffffff" />
    <widget name="key_green" position="260,590" size="220,40" font="Regular;22" halign="center" valign="center" backgroundColor="#1f771f" foregroundColor="#ffffff" />
</screen>
"""

class VideoPlayerSimple(Screen):
    def __init__(self, session):
        Screen.__init__(self, session)
        self.skin = SKIN_SATLODGE
        self.session = session
        self["filelist"] = FileList(None, showFiles=True)
        self["key_red"] = Button("Esci")
        self["key_green"] = Button("Riproduci")
        self["actions"] = ActionMap(["OkCancelActions", "ColorActions"], {
            "ok": self.okClicked,
            "cancel": self.close,
            "red": self.close,
            "green": self.okClicked,
        }, -1)

    def okClicked(self):
        if self["filelist"].canDescent():
            self["filelist"].descent()
        else:
            filename = self["filelist"].getFilename()
            if filename:
                if filename.lower().endswith((".m3u", ".m3u8")):
                    self.session.open(M3USelector, filename)
                else:
                    ref = eServiceReference(4097, 0, filename)
                    self.session.open(OrigMoviePlayer, ref)

class M3USelector(Screen):
    skin = """
    <screen name="M3USelector" position="center,center" size="850,550" title="Lista Canali Streaming">
        <widget name="list" position="10,10" size="830,530" scrollbarMode="showOnDemand" />
    </screen>"""
    def __init__(self, session, filepath):
        Screen.__init__(self, session)
        self.playlist = []
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                name = "Canale"
                for line in f:
                    line = line.strip()
                    if line.startswith("#EXTINF"):
                        name = line.split(",")[-1]
                    elif line.startswith("http"):
                        self.playlist.append((name, line))
                        name = "Canale"
        except: pass
        self["list"] = MenuList([x[0] for x in self.playlist])
        self["actions"] = ActionMap(["OkCancelActions"], {"ok": self.play, "cancel": self.close}, -1)

    def play(self):
        idx = self["list"].getSelectionIndex()
        if idx is not None:
            ref = eServiceReference(4097, 0, self.playlist[idx][1])
            self.session.open(OrigMoviePlayer, ref)

def main(session, **kwargs):
    session.open(VideoPlayerSimple)

def Plugins(**kwargs):
    # IMPORTANTE: Assicurati che il file si chiami logo_satlodge.png o cambia il nome qui sotto
    return [PluginDescriptor(name="SatLodge VideoPlayer", description="Player Video e M3U8", where=PluginDescriptor.WHERE_PLUGINMENU, icon="logo_satlodge.png", fnc=main)]
