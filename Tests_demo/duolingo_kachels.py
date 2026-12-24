from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.animation import Animation
from kivy.graphics import Color, RoundedRectangle, Line, Triangle, StencilUse, StencilPush, StencilUnUse, StencilPop
from kivy.metrics import dp
import random

# Fenster-Einstellungen (Dunkler Duolingo-Look)
Window.clearcolor = (0.07, 0.12, 0.15, 1)


# 1. Die originale __init__-Methode von Kivy sichern
original_init = Button.__init__

# 2. Neue __init__ mit plattformunabhängigen dp-Radien
def custom_init(self, **kwargs):
    original_init(self, **kwargs)
    
    # Wir starten die Schablone VOR dem Zeichnen des Buttons
    with self.canvas.before:
        StencilPush()
        self.stencil_before = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(15)])
        StencilUse()
        
    # Wir schließen die Schablone NACH dem Zeichnen des Buttons wieder
    with self.canvas.after:
        StencilUnUse()
        # WICHTIG: Hier muss auch dp(30) stehen, damit die Maske deckungsgleich ist!
        self.stencil_after = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(15)])
        StencilPop()
        
    # Die Maske muss mitwandern, wenn sich die Position oder Größe ändert
    self.bind(pos=update_stencil, size=update_stencil)

# 3. Hilfsfunktion, damit die runden Ecken bei Größenänderungen exakt mitgehen
def update_stencil(instance, *args):
    instance.stencil_before.pos = instance.pos
    instance.stencil_before.size = instance.size
    instance.stencil_before.radius = [dp(15)] # Aktualisiert den Radius in dp
    
    instance.stencil_after.pos = instance.pos
    instance.stencil_after.size = instance.size
    instance.stencil_after.radius = [dp(15)]  # Aktualisiert den Radius in dp

# 4. Die originale Kivy-Button Klasse global überschreiben
Button.__init__ = custom_init


class SpeechBubble(BoxLayout):
    def __init__(self, **kwargs):
        kwargs['size_hint'] = (None, None)
        kwargs['width'] = 500
        kwargs['orientation'] = 'vertical'
        kwargs['spacing'] = 5
        kwargs['padding'] = [15, 15, 15, 15]
        super().__init__(**kwargs)

        with self.canvas.before:
            Color(0.2, 0.28, 0.32, 1) 
            self.border = Line(width=2)
            self.arrow = Triangle()

        self.bind(minimum_height=self._adjust_height)
        self.bind(pos=self._update_graphics, size=self._update_graphics)

    def _adjust_height(self, instance, value):
        self.height = value

    def _update_graphics(self, *args):
        self.border.rounded_rectangle = (self.x, self.y, self.width, self.height, 15)
        mitte_y = self.y + (self.height / 2)
        self.arrow.points = [
            self.x, mitte_y - 8,       
            self.x - 12, mitte_y,      
            self.x, mitte_y + 8        
        ]


class LektionsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # 1. HAUPTLAYOUT
        self.layout = FloatLayout()
        self.add_widget(self.layout)
        
        # 2. DIE DATEN
        self.richtige_loesung = ["print", "(", "'Hello World!'", ")"]
        
        # NEU: Wir mischen die richtige Lösung durch random.sample() durch,
        # damit die Wortbank unten jedes Mal eine andere, zufällige Reihenfolge hat.
        self.wort_liste = random.sample(self.richtige_loesung, len(self.richtige_loesung))
        
        self.kacheln = []         
        self.gewaehlte_worte = []  
        
        # 3. MAẞE & GRÖẞEN
        self.hoehe = 50
        self.abstand = 15
        self.padding_x = 40 
        
        # 4. OBERFLÄCHE (UI)
        self.titel = Label(
            text="Zeige Text an", font_size='26sp', bold=True,
            size_hint=(None, None), size=(400, 40),
            pos_hint={'x': 0.08, 'top': 0.93}, halign='left'
        )
        self.layout.add_widget(self.titel)

        self.sprechblase = SpeechBubble()
        
        label1 = Label(text="Erstelle einen Python-Output.", font_size='13sp', color=(0.5, 0.6, 0.65, 1), bold=True, size_hint_y=None)
        label1.bind(texture_size=lambda instance, value: setattr(instance, 'height', value[1]))
        
        label2 = Label(text="Erinnere dich, mit welchem Befehl du das tust.", font_size='13sp', color=(0.5, 0.6, 0.65, 1), bold=True, size_hint_y=None)
        label2.bind(texture_size=lambda instance, value: setattr(instance, 'height', value[1]))

        self.sprechblase.add_widget(label1)
        self.sprechblase.add_widget(label2)
        self.layout.add_widget(self.sprechblase)

        self.ergebnis_anzeige = Label(
            text="Richtig!", font_size='32sp', bold=True, color=(0.36, 0.72, 0.16, 1),
            size_hint=(None, None), size=(200, 50),
            pos_hint={'center_x': 0.5, 'y': 0.08}
        )

        # 5. BUTTONS ERSTELLEN
        for index, text in enumerate(self.wort_liste):
            kachel = Button(
                text=text, font_size='16sp', bold=True,
                size_hint=(None, None), height=self.hoehe,
                background_normal='', background_color=(0.15, 0.24, 0.28, 1)
            )
            kachel.start_index = index
            kachel.ist_oben = False
            kachel.bind(on_release=self.kachel_geklickt)
            kachel.bind(texture_size=self._berechne_kachel_breite)
            
            self.kacheln.append(kachel)
            self.layout.add_widget(kachel)

        self.layout.bind(size=self.grafik_und_positionen_erneuern)

    def _berechne_kachel_breite(self, instance, size):
        instance.width = size[0] + self.padding_x
        self.grafik_und_positionen_erneuern(self.layout, self.layout.size)

    def grafik_und_positionen_erneuern(self, instance, size):
        layout = instance
        layout.canvas.before.clear()
        
        y_charakter = layout.height * 0.62
        y_linie = layout.height * 0.50
        y_bank = layout.height * 0.28
        
        gesamt_breite_bank = sum(k.width for k in self.kacheln) + (len(self.kacheln) - 1) * self.abstand
        start_x_bank = (layout.width / 2) - (gesamt_breite_bank / 2)

        with layout.canvas.before:
            # A. Charakter
            Color(0.72, 0.43, 0.15, 1)
            RoundedRectangle(pos=(layout.width * 0.12, y_charakter), size=(70, 90), radius=[10])
            Color(0.95, 0.76, 0.62, 1)
            RoundedRectangle(pos=(layout.width * 0.13, y_charakter + 45), size=(55, 55), radius=[25])
            Color(0.3, 0.35, 0.38, 1)
            RoundedRectangle(pos=(layout.width * 0.125, y_charakter + 80), size=(60, 25), radius=[10, 10, 0, 0])
            
            # C. Trennlinie
            Line(points=[layout.width * 0.08, y_linie, layout.width * 0.92, y_linie], width=2)

            # D. Die leeren Slots
            Color(0.12, 0.18, 0.20, 1) 
            laufendes_x = start_x_bank
            sortierte_kacheln = sorted(self.kacheln, key=lambda k: k.start_index)
            for kachel in sortierte_kacheln:
                Line(rounded_rectangle=(laufendes_x, y_bank, kachel.width, self.hoehe, 8), width=2)
                laufendes_x += kachel.width + self.abstand

        self.sprechblase.pos = (layout.width * 0.26, y_charakter + 15)

        laufendes_x = start_x_bank
        for kachel in sortierte_kacheln:
            if not kachel.ist_oben:
                kachel.pos = (laufendes_x, y_bank)
            laufendes_x += kachel.width + self.abstand
            
        start_x_antwort = layout.width * 0.08
        aktuelles_x = start_x_antwort
        for kachel in self.gewaehlte_worte:
            kachel.pos = (aktuelles_x, y_linie + 15)
            aktuelles_x += kachel.width + self.abstand

    def kachel_geklickt(self, kachel):
        if not kachel.ist_oben:
            kachel.ist_oben = True
            self.gewaehlte_worte.append(kachel)
        else:
            kachel.ist_oben = False
            self.gewaehlte_worte.remove(kachel)

        y_linie = self.layout.height * 0.50
        y_bank = self.layout.height * 0.28
        
        gesamt_breite_bank = sum(k.width for k in self.kacheln) + (len(self.kacheln) - 1) * self.abstand
        start_x_bank = (self.layout.width / 2) - (gesamt_breite_bank / 2)
        start_x_antwort = self.layout.width * 0.08

        # 1. Animation nach oben
        aktuelles_x = start_x_antwort
        for k in self.gewaehlte_worte:
            Animation(x=aktuelles_x, y=y_linie + 15, duration=0.15, t='out_quad').start(k)
            aktuelles_x += k.width + self.abstand

        # 2. Animation nach unten
        if not kachel.ist_oben:
            sortierte_kacheln = sorted(self.kacheln, key=lambda k: k.start_index)
            ziel_x = start_x_bank
            for k in sortierte_kacheln:
                if k == kachel:
                    break
                ziel_x += k.width + self.abstand
            Animation(x=ziel_x, y=y_bank, duration=0.15, t='out_quad').start(kachel)

        self.pruefe_loesung()

    def pruefe_loesung(self):
        aktueller_satz = [kachel.text for kachel in self.gewaehlte_worte]
        if aktueller_satz == self.richtige_loesung:
            if self.ergebnis_anzeige.parent is None:
                self.layout.add_widget(self.ergebnis_anzeige)
        else:
            if self.ergebnis_anzeige.parent is not None:
                self.layout.remove_widget(self.ergebnis_anzeige)


class Main(App):
    def build(self):
        return LektionsScreen()


if __name__ == '__main__':
    Main().run()