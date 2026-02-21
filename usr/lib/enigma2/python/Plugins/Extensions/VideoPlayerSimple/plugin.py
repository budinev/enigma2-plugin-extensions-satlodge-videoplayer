# -*- coding: utf-8 -*-
from .Filelist import FileList
from Screens.Screen import Screen
from Screens.InfoBar import MoviePlayer as OrigMoviePlayer
from Plugins.Plugin import PluginDescriptor
from Components.Button import Button
from Components.ActionMap import ActionMap
from enigma import eServiceReference
from Components.Pixmap import Pixmap

SKIN_SATLODGE = """
<screen name="VideoPlayerSimple" position="center,center" size="1000,650" title="SatLodge VideoPlayer Simple">
    <eLabel position="0,0" size="1000,60" backgroundColor="#002d5a" zPosition="-1" />
    <widget name="filelist" position="20,80" size="960,480" scrollbarMode="showOnDemand" selectionColor="#f0a300" transparent="1" />
    <widget name="thumbnail" position="640,80" size="340,255" alphatest="on" />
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
        
        # Partiamo con None per mostrare HDD/USB
        self["filelist"] = FileList(None, showFiles=True)
        self["thumbnail"] = Pixmap()
        self["key_red"] = Button("Esci")
        self["key_green"] = Button("Riproduci")
        
        self["actions"] = ActionMap(["OkCancelActions", "ColorActions"],
        {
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
                ref = eServiceReference(4097, 0, filename)
                self.session.open(OrigMoviePlayer, ref)

def main(session, **kwargs):
    session.open(VideoPlayerSimple)

def Plugins(**kwargs):
    return [PluginDescriptor(name="SatLodge VideoPlayer", description="Player HDD/USB", where=PluginDescriptor.WHERE_PLUGINMENU, icon="logo_satlodge.png", fnc=main)]
