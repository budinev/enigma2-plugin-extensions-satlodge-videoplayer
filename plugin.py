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

# SKIN INGRANDITA A 1280x720 (FULL HD)
SKIN_SATLODGE = """
<screen name="VideoPlayerSimple" position="center,center" size="1280,720" title="SatLodge Media Player">
    <eLabel position="0,0" size="1280,70" backgroundColor="#002d5a" zPosition="-1" />
    <eLabel text="SatLodge Media Player" position="30,15" size="1000,40" font="Regular;32" halign="left" transparent="1" foregroundColor="#ffffff" />
    <widget name="filelist" position="30,90" size="1220,530" scrollbarMode="showOnDemand" selectionColor="#f0a300" transparent="1" />
    <eLabel position="30,640" size="1220,2" backgroundColor="#f0a300" />
    <widget name="key_red" position="30,655" size="280,50" font="Regular;24" halign="center" valign="center" backgroundColor="#9f1313" foregroundColor="#ffffff" />
    <widget name="key_green" position="330,655" size="280,50" font="Regular;24" halign="center" valign="center" backgroundColor="#1f771f" foregroundColor="#ffffff" />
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
                ext = filename.lower()
                if ext.endswith((".m3u", ".m3u8")):
                    self.session.open(M3USelector, filename)
                elif ext.endswith(".ts"):
                    ref = eServiceReference(1, 0, filename)
                    self.session.open(OrigMoviePlayer, ref)
                else:
                    ref = eServiceReference(4097, 0, filename)
                    self.session.open(OrigMoviePlayer, ref)

class M3USelector(Screen):
    skin = """
    <screen name="M3USelector" position="center,center" size="900,600" title="Lista Streaming">
        <widget name="list" position="20,20" size="860,560" scrollbarMode="showOnDemand" />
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
                        name = line.split(",")[-1] if "," in line else "Canale"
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
    # IMPORTANTE: main deve essere definito sopra questa riga
    return [PluginDescriptor(name="SatLodge VideoPlayer", description="Player Video e M3U8", where=PluginDescriptor.WHERE_PLUGINMENU, icon="logo_satlodge.png", fnc=main)]
