# -*- coding: utf-8 -*-
"""
Created on Tue May  5 09:25:50 2026

@author: elija
"""

class Acteur:
    
    def __init__(self):
        
        self.dico_acteur= {
    "Kiernan Shipka": ["Olivia Holt", "Julie Bowen"],
    "Olivia Holt": ["Kiernan Shipka", "Julie Bowen"],
    "Julie Bowen": ["Kiernan Shipka", "Olivia Holt"],

    "Jake Gyllenhaal": ["Dar Salim", "Antony Starr"],
    "Dar Salim": ["Jake Gyllenhaal", "Antony Starr"],
    "Antony Starr": ["Jake Gyllenhaal", "Dar Salim"],

    "Michael Peña": ["Rosa Salazar"],
    "Rosa Salazar": ["Michael Peña"],

    "Jason Kelce": ["Travis Kelce", "Kylie Kelce", "Connor Barwin"],
    "Travis Kelce": ["Jason Kelce", "Kylie Kelce", "Connor Barwin"],
    "Kylie Kelce": ["Jason Kelce", "Travis Kelce", "Connor Barwin"],
    "Connor Barwin": ["Jason Kelce", "Travis Kelce", "Kylie Kelce"],

    "Steve Carell": ["Kristen Wiig", "Trey Parker"],
    "Kristen Wiig": ["Steve Carell", "Trey Parker", "Gal Gadot", "Chris Pine", "Pedro Pascal"],
    "Trey Parker": ["Steve Carell", "Kristen Wiig"],

    "Angelina Jolie": ["Nicholas Hoult", "Jon Bernthal"],
    "Nicholas Hoult": ["Angelina Jolie", "Jon Bernthal", "Nicolas Cage", "Awkwafina"],
    "Jon Bernthal": ["Angelina Jolie", "Nicholas Hoult"],
    "Nicolas Cage": ["Nicholas Hoult", "Awkwafina"],
    "Awkwafina": ["Nicholas Hoult", "Nicolas Cage"],

    "Betty White": ["Sandra Bullock", "Ryan Reynolds"],
    "Sandra Bullock": ["Betty White", "Ryan Reynolds"],
    "Ryan Reynolds": ["Betty White", "Sandra Bullock", "Justice Smith", "Kathryn Newton"],
    "Justice Smith": ["Ryan Reynolds", "Kathryn Newton"],
    "Kathryn Newton": ["Ryan Reynolds", "Justice Smith"],

    "Dwayne Johnson": ["Aldis Hodge", "Pierce Brosnan", "Kevin Hart", "Kate Mckinnon"],
    "Aldis Hodge": ["Dwayne Johnson", "Pierce Brosnan"],
    "Pierce Brosnan": ["Dwayne Johnson", "Aldis Hodge"],
    "Kevin Hart": ["Dwayne Johnson", "Kate Mckinnon"],
    "Kate Mckinnon": ["Dwayne Johnson", "Kevin Hart", "Mila Kunis", "Justin Theroux"],

    "Margot Robbie": ["Idris Elba", "John Cena", "Joel Kinnaman", "Ryan Gosling", "America Ferrera"],
    "Idris Elba": ["Margot Robbie", "John Cena", "Joel Kinnaman"],
    "John Cena": ["Margot Robbie", "Idris Elba", "Joel Kinnaman"],
    "Joel Kinnaman": ["Margot Robbie", "Idris Elba", "John Cena"],

    "Ryan Gosling": ["Margot Robbie", "America Ferrera"],
    "America Ferrera": ["Margot Robbie", "Ryan Gosling"],

    "Robert Pattinson": ["Zoë Kravitz", "Jeffrey Wright", "Kristen Stewart", "Billy Burke"],
    "Zoë Kravitz": ["Robert Pattinson", "Jeffrey Wright"],
    "Jeffrey Wright": ["Robert Pattinson", "Zoë Kravitz"],
    "Kristen Stewart": ["Robert Pattinson", "Billy Burke"],
    "Billy Burke": ["Kristen Stewart", "Robert Pattinson"],

    "Michelle Rodriguez": ["Chris Pine", "Regé-Jean Page", "Vin Diesel", "Tyrese Gibson"],
    "Chris Pine": ["Michelle Rodriguez", "Regé-Jean Page", "Gal Gadot", "Kristen Wiig", "Pedro Pascal"],
    "Regé-Jean Page": ["Chris Pine", "Michelle Rodriguez"],
    "Vin Diesel": ["Michelle Rodriguez", "Tyrese Gibson"],
    "Tyrese Gibson": ["Vin Diesel", "Michelle Rodriguez"],

    "Jason Statham": ["Jessica Alba", "Tommy Lee Jones", "Wu Jing", "Sophia Shuya Cai", "Page Kennedy", "Jennifer Lopez", "Michael Chiklis"],
    "Jessica Alba": ["Jason Statham", "Tommy Lee Jones"],
    "Tommy Lee Jones": ["Jason Statham", "Jessica Alba"],

    "Wu Jing": ["Jason Statham", "Sophia Shuya Cai", "Page Kennedy"],
    "Sophia Shuya Cai": ["Jason Statham", "Wu Jing", "Page Kennedy"],
    "Page Kennedy": ["Jason Statham", "Wu Jing", "Sophia Shuya Cai"],

    "Jennifer Lopez": ["Jason Statham", "Michael Chiklis", "Jim Caviezel", "Terrence Howard"],
    "Michael Chiklis": ["Jason Statham", "Jennifer Lopez"],

    "Jim Caviezel": ["Jennifer Lopez", "Terrence Howard"],
    "Terrence Howard": ["Jennifer Lopez", "Jim Caviezel"],

    "Anna Kendrick": ["Zac Efron", "Adam Devine", "Skylar Astin", "Rebel Wilson"],
    "Zac Efron": ["Anna Kendrick", "Adam Devine"],
    "Adam Devine": ["Anna Kendrick", "Zac Efron", "Skylar Astin", "Rebel Wilson"],
    "Skylar Astin": ["Anna Kendrick", "Adam Devine", "Rebel Wilson"],
    "Rebel Wilson": ["Anna Kendrick", "Adam Devine", "Skylar Astin"],

    "Chris Pratt": ["Bryce Dallas Howard", "Laura Dern", "Anya Taylor-Joy", "Charlie Day", "Jack Black"],
    "Bryce Dallas Howard": ["Chris Pratt", "Laura Dern"],
    "Laura Dern": ["Chris Pratt", "Bryce Dallas Howard"],

    "Anya Taylor-Joy": ["Chris Pratt", "Charlie Day", "Jack Black"],
    "Charlie Day": ["Chris Pratt", "Anya Taylor-Joy", "Jack Black"],
    "Jack Black": ["Chris Pratt", "Anya Taylor-Joy", "Charlie Day"],

    "Gal Gadot": ["Chris Pine", "Kristen Wiig", "Pedro Pascal", "Ben Affleck", "Amy Adams", "Ray Fisher"],
    "Pedro Pascal": ["Gal Gadot", "Chris Pine", "Kristen Wiig"],
    "Ben Affleck": ["Gal Gadot", "Amy Adams", "Ray Fisher"],
    "Amy Adams": ["Ben Affleck", "Gal Gadot", "Ray Fisher"],
    "Ray Fisher": ["Ben Affleck", "Amy Adams", "Gal Gadot"]
}