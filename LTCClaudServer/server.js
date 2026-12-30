
import express from 'express';

const server = express('express');
const port = 3000;
const host = "0.0.0.0";

server.use(express.json());

server.get("/python-developer/lesson/1", (req, res) => {
    res.status(200).json({
        "screen_1_headline": "Willkommen in Python!",
        "screen_1_text_1": "Python ist die Weltdominierende Programmiersprache mit der wir",
        "screen_1_text_2": "Spiele, Server und Apps entwickeln können. Sie ist nicht schwer.",
        "screen_1_text_3": "Beginnen wir mit mit den Variablen.",
        "screen_2_text_1": "In Variablen speichern wir Werte für später.",
        "screen_2_text_2": "Um eine Variable zu erstellen, beginnen wir mit ihren Namen.",
        "screen_2_text_3": "Dann weisen wir ihr über = einen beliebigen Wert zu.",
        "screen_2_text_4": "Zuerst der Name, dann =, dann der Wert. Schau dir welche an:",
        "screen_2_code_bsp": "number = 14\ngreet = 'Hallo'",
        "screen_3_text_1": "Wir erstellen die Variable schedule und speichern 3 darin.",
        "screen_3_text_2": "Was ist die richtige Methode?",
        "screen_3_button_1_text": "3 = schedule",
        "screen_3_button_2_text": "schedule = 3",
        "screen_3_correct_button": "button_2",
        "screen_4_correct_row": "home",
        "screen_4_title": "Erstelle den 1. Teil der Variable!",
        "screen_4_speech_label_1": "Erstellen wir eine Variable.",
        "screen_4_speech_label_2": "Erstelle erstmal den ersten Teil.",
        "screen_5_title": "Erweitere den Variablenamen!",
        "screen_5_correct_row": "home _ city",
        "screen_6_correct_row": "home _ city _ population",
        "screen_6_title": "Was ist Snake Case? Wende an!",
        "screen_6_speech_label_1": "Sehr gut. Das mit den _ nennt sich Snake Case!",
        "screen_6_speech_label_2": "Füge mehr Snake Case hinzu.",
        "screen_7_correct_row": "home _ city _ population = 12000",
        "screen_7_title": "Variable mit Wert zuweisen!",
        "screen_7_speech_label_1": "Und jetzt weise der Variable eine Einwohnerzahl zu.",
        "screen_7_speech_label_2": "Erinnere dich, wie wir das machen!",
        "screen_8_text_1": "Welche Variable ist am besten geschrieben?",
        "screen_8_button_1_text": "weather_vienna_now = 'rainy'",
        "screen_8_button_2_text": "the_number = 45",
        "screen_8_button_3_text": "x = 1200",
        "screen_8_correct_button": "button_1",
        "screen_9_text_1": "Finde den Fehler im Code!",
        "screen_9_button_1_text": "Das sollte man so lassen",
        "screen_9_button_2_text": "Ungenaue Variablenamen",
        "screen_9_button_3_text": "Nicht mehr als 1 Zeile",
        "screen_9_correct_button": "button_2",
        "screen_10": true
    });
});

server.listen(port, host, () => {
    console.log("Express-Server is running!");
});



