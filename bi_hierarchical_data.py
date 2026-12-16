"""
Hierarchical Source Data Model & PPGI Comparison Engine for BI Generator
Niveaus:
  Niveau 1: Bedrijf / Operator (DB Cargo Belgium)
  Niveau 2: Regio (West-Vlaanderen)
  Niveau 3: Zone / Hub (Zeebrugge, Brugge, Oostende, Kortrijk)
  Niveau 4: Deelzone / Moederbundel (Ramskapelle, Pelikaan, Zwankendamme, etc.)
  Niveau 5: Terminal / Private Aansluiting (CRO Brittaniadok, Wallenius Canadakaai, etc.)
"""

import os
import json

LEVEL_1_OPERATOR = {
    "id": "dbc_be",
    "naam": "DB Cargo Belgium",
    "logo_tekst": "DB Cargo",
    "autorisatie_functionaris": "Head of Cargo Management",
    "autorisatie_ingangsdatum": "Onmiddellijk",
    "goedkeuring_systeem": "Digitaal via Zenya",
    "doel": "Het beschrijven van een uniforme en veilige werkwijze voor bedieningen van private spooraansluitingen en bundels.",
    "gebruikersgroep": "Alle medewerkers buitendienst (Treinbestuurders & Rangeerders/Schouwers + omkadering + hulpondernemingen) die de bediening uitvoeren.",
    "contacten": [
        {"dienst": "NOC Shiftleader (Centraal Beheer)", "rol": "Real-time Operations 24/7", "telefoon": "+32 3 545 02 33"}
    ],
    "noodcontacten": [
        {"dienst": "Hulpdiensten (Calamiteiten)", "rol": "Algemeen noodnummer", "telefoon": "112"},
        {"dienst": "Brandweer", "rol": "Noodgeval", "telefoon": "112"},
        {"dienst": "Politie / Spoorwegpolitie", "rol": "Interventie", "telefoon": "101 of 112"},
        {"dienst": "Infrabel Rode Telefoon", "rol": "Noodcentrale Infrabel", "telefoon": "+32 2 525 91 40"},
        {"dienst": "Infrabel Oranje Telefoon", "rol": "RID Incidenten & Meldingen", "telefoon": "+32 2 528 81 50"}
    ],
    "algemene_veiligheidsregels": [
        "Persoonlijke beschermingsmiddelen (PBM): Fluohesje, veiligheidsschoenen S3, veiligheidsbril en werkhandschoenen zijn te allen tijde verplicht.",
        "Stormprotocol: Indien stormweer actief is of aangekondigd wordt, dient men rekening te houden met een minimum hellingswaarde van 6 ‰ voor het berekenen van de immobilisatiekracht. Alle voertuigen moeten onderling gekoppeld zijn.",
        "Kleine bewegingen: Alle bewegingen op aansluitingen en bundels gebeuren in 'kleine beweging' met maximale waakzaamheid.",
        "Wisselbediening: Steeds controleren van tongligging en vergrendeling van handwissels vóór overschrijding."
    ]
}

LEVEL_2_REGIO = {
    "west_vlaanderen": {
        "id": "west_vlaanderen",
        "naam": "West-Vlaanderen (Area North-West)",
        "infrabel_district": "Infrabel Operations Area North-West",
        "permanentie_ito": "+32 50 30 22 23",
        "traffic_officer_nw": "+32 9 241 28 68",
        "ssp_zone": "Zone Brugge / Kust / Kortrijk"
    },
    "oost_vlaanderen": {
        "id": "oost_vlaanderen",
        "naam": "Oost-Vlaanderen (Area North-West)",
        "infrabel_district": "Infrabel Operations Area North-West — Seinzaal Gent (FGSP)",
        "permanentie_ito": "+32 9 241 22 20 / +32 475 97 70 46",
        "traffic_officer_nw": "+32 9 241 28 68",
        "ssp_zone": "Zone Gent-Zeehaven / Gent / Dender / Waasland"
    }
}

LEVEL_3_ZONES = {
    "zeebrugge": {
        "id": "zeebrugge",
        "regio_id": "west_vlaanderen",
        "naam": "Haven Zeebrugge",
        "centraal_seinhuis": "Infrabel Blok 7 Zeebrugge",
        "local_dispatch": {"dienst": "NOC Dispatch Zeebrugge", "rol": "Lokale Rangeer Dispatcher", "telefoon": "+32 50 33 03 25"},
        "seinhuis_contacten": [
            {"dienst": "Traffic Controller (Blok 7)", "rol": "Trein- en rangeerdienst", "telefoon": "+32 50 30 25 11"},
            {"dienst": "Safety Controller (Blok 7)", "rol": "Veiligheid & Buitendienst", "telefoon": "+32 50 30 25 09"},
            {"dienst": "Safety Supervisor (Blok 7)", "rol": "Supervisie Zeebrugge", "telefoon": "+32 50 30 25 00"},
            {"dienst": "Traffic Officer (Blok 6)", "rol": "Bovenlokaal beheer Area NW", "telefoon": "+32 9 241 28 68"},
            {"dienst": "Mailbox Blok 7 Infrabel", "rol": "Schriftelijke overdrachten", "telefoon": "rdc.nw.blok7@infrabel.be"}
        ],
        "havenautoriteit": {
            "naam": "Havenkapiteinsdienst Port of Antwerp-Bruges",
            "telefoon": "+32 50 54 32 40",
            "vhf_kanalen": "VHF 71 (Havenoperaties) / VHF 74 (Sluis & Dokken)"
        },
        "zone_risicos": [
            "Transmigranten: Mogelijke aanwezigheid van transmigranten in het havengebied. Waakzaamheid bij stilstand en spoorpoorten.",
            "Havenverkeer: Intensief vrachtwagen- en terminalverkeer over spooroverwegen.",
            "Zeehavenwind: Verhoogde kans op zware windstoten; strikte controle van wielkeggen en handremmen."
        ],
        "zone_snelheden": {
            "havenlijnen": "Max 20 km/u op havenverbindingslijnen (L202, L202A, L202B)",
            "aansluitingen": "Max 10 km/u op private spooraansluitingen",
            "kaden": "Stapvoets (max 5 km/u) langs laadkaden en in loodsen"
        }
    },
    "brugge": {
        "id": "brugge",
        "regio_id": "west_vlaanderen",
        "naam": "Zone Brugge & Midden-WVL",
        "centraal_seinhuis": "Seinzaal Brugge (FR/B)",
        "local_dispatch": {"dienst": "NOC Dispatch Brugge / Kust", "rol": "Lokale Dispatcher", "telefoon": "+32 50 30 24 11"},
        "seinhuis_contacten": [
            {"dienst": "Traffic Controller Brugge (FR/B)", "rol": "Treindienst L50A / L51 / L66", "telefoon": "+32 50 30 24 11"},
            {"dienst": "Safety Controller Brugge", "rol": "Rangeerdienst & Spoorbezettingsbeheer", "telefoon": "+32 50 30 24 09"},
            {"dienst": "Traffic Officer Area NW", "rol": "Bovenlokaal beheer Area NW", "telefoon": "+32 9 241 28 68"},
            {"dienst": "Mailbox Seinzaal Brugge", "rol": "Schriftelijke overdrachten", "telefoon": "rdc.nw.brugge@infrabel.be"}
        ],
        "havenautoriteit": None,
        "zone_risicos": [
            "Druk reizigers- en goederenverkeer op hoofdlijnen L50A, L51 en L66.",
            "Handwisselbediening en spoorbezetting op verspreide industrieterreinen."
        ],
        "zone_snelheden": {
            "havenlijnen": "Max 20 km/u op bundelsporen",
            "aansluitingen": "Max 10 km/u op aansluitingen",
            "kaden": "Stapvoets"
        }
    },
    "oostende": {
        "id": "oostende",
        "regio_id": "west_vlaanderen",
        "naam": "Zone Oostende",
        "centraal_seinhuis": "Seinzaal Oostende (Blok 4)",
        "local_dispatch": {"dienst": "NOC Dispatch Oostende / Kust", "rol": "Lokale Dispatcher", "telefoon": "+32 59 56 24 11"},
        "seinhuis_contacten": [
            {"dienst": "Traffic Controller Oostende (Blok 4)", "rol": "Treinverkeer L50A Kust", "telefoon": "+32 59 56 24 11"},
            {"dienst": "Safety Controller Oostende", "rol": "Rangeer- en Bundeldienst", "telefoon": "+32 59 56 24 09"},
            {"dienst": "Traffic Officer Area NW", "rol": "Bovenlokaal beheer Area NW", "telefoon": "+32 9 241 28 68"},
            {"dienst": "Mailbox Seinzaal Oostende", "rol": "Schriftelijke overdrachten", "telefoon": "rdc.nw.oostende@infrabel.be"}
        ],
        "havenautoriteit": None,
        "zone_risicos": [
            "Kustwind en zoutafzetting op contactleiding en spoorinfrastructuur.",
            "Wegovergangen en havenbedieningen langs openbare wegen."
        ],
        "zone_snelheden": {
            "havenlijnen": "Max 20 km/u op bundelsporen",
            "aansluitingen": "Max 10 km/u op aansluitingen",
            "kaden": "Stapvoets"
        }
    },
    "kortrijk": {
        "id": "kortrijk",
        "regio_id": "west_vlaanderen",
        "naam": "Zone Kortrijk & Zuidwest-WVL",
        "centraal_seinhuis": "Seinzaal Kortrijk (FR/D)",
        "local_dispatch": {"dienst": "NOC Dispatch Kortrijk (Area Gent/Kortrijk)", "rol": "Lokale Dispatcher", "telefoon": "+32 56 24 24 11"},
        "seinhuis_contacten": [
            {"dienst": "Traffic Controller Kortrijk (FR/D)", "rol": "Treindienst L75 / L69", "telefoon": "+32 56 24 24 11"},
            {"dienst": "Safety Controller Kortrijk", "rol": "Rangeer- en Veiligheidsdienst", "telefoon": "+32 56 24 24 09"},
            {"dienst": "Traffic Officer Area NW", "rol": "Bovenlokaal beheer Area NW", "telefoon": "+32 9 241 28 68"},
            {"dienst": "Mailbox Seinzaal Kortrijk", "rol": "Schriftelijke overdrachten", "telefoon": "rdc.nw.kortrijk@infrabel.be"}
        ],
        "havenautoriteit": None,
        "zone_risicos": [
            "Grensregio verkeer L75 & exploitatie enkelsporig baanvak L69.",
            "Verhoogde waakzaamheid bij handwissels en stootblokken op goederensporen.",
            "Overwegen op enkelsporige baanvakken zonder automatische aankondiging bij rangeren."
        ],
        "zone_snelheden": {
            "havenlijnen": "Max 20 km/u op bundelsporen",
            "aansluitingen": "Max 10 km/u op aansluitingen",
            "kaden": "Stapvoets"
        }
    },
    "gent_zeehaven": {
        "id": "gent_zeehaven",
        "regio_id": "oost_vlaanderen",
        "naam": "Haven Gent-Zeehaven",
        "centraal_seinhuis": "Infrabel Blok 13 Gent-Zeehaven (FGSP/A-B-C)",
        "local_dispatch": {"dienst": "NOC Tafel België (Gent-Zeehaven)", "rol": "Lokale Rangeer Dispatcher", "telefoon": "+32 3 545 02 31"},
        "seinhuis_contacten": [
            {"dienst": "Traffic Controller Bundel/L204 (Blok 13)", "rol": "Trein- en rangeerdienst Gent-Zeehaven & L204", "telefoon": "+32 9 241 32 54"},
            {"dienst": "Traffic Controller L58/L59 (Blok 13)", "rol": "Treindienst L58/L59 & Linkeroever (2x8 N67)", "telefoon": "+32 9 241 32 51"},
            {"dienst": "Safety Controller FGZH (Blok 13)", "rol": "Veiligheid & Buitendienst (permanent)", "telefoon": "+32 9 241 32 52"},
            {"dienst": "Supervisor FDR/FGZH", "rol": "Supervisie Gent-Zeehaven / Dendermonde", "telefoon": "+32 9 242 62 90"},
            {"dienst": "Traffic Officer (Blok 6 Gent)", "rol": "Bovenlokaal beheer Area NW", "telefoon": "+32 9 241 28 68"},
            {"dienst": "Mailbox Blok 19 / FGZH Infrabel", "rol": "Schriftelijke overdrachten & bundelbezetting", "telefoon": "areanw.blok19.dendermonde@infrabel.be"}
        ],
        "havenautoriteit": {
            "naam": "Havenkapiteinsdienst North Sea Port (Gent)",
            "telefoon": "+32 9 251 05 50",
            "vhf_kanalen": "VHF 11 / VHF 12 (Kanaal Gent-Terneuzen & Dokken)"
        },
        "zone_risicos": [
            "Niet-geëlektrificeerde havenlijnen (L204, L55, L55A, L216, L217, L219): Enkel dieseltractie mogelijk buiten Gent-Zeehaven Vorming.",
            "VRG-zones (Bundel Zandeken & Bundel Mercator): Strikte VRG-coördinatie, geregistreerde mededelingen en 20 min vooraanmelding vereist.",
            "Intensief havenverkeer, beweegbare bruggen (Wiedauwkaai) en havenoverwegen (cat 2 t.e.m. cat 5, AP/BP-seinen).",
            "Seveso- en chemiesites (EVOS, AlcoBioFuel CO2, Taminco, Kronos): Strikt rookverbod en aandacht voor windrichting / alarmen."
        ],
        "zone_snelheden": {
            "havenlijnen": "Max 20 km/u op havenverbindingslijnen (L204, L55A, L216, L217, L219)",
            "aansluitingen": "Max 10 km/u op private spooraansluitingen",
            "kaden": "Stapvoets (max 5 km/u) op kaden (o.a. CBM Sifferdok) en in loodsen"
        }
    },
    "oost_vlaanderen_overig": {
        "id": "oost_vlaanderen_overig",
        "regio_id": "oost_vlaanderen",
        "naam": "Oost-Vlaanderen Overig (Gent / Dender / Waasland)",
        "centraal_seinhuis": "Seinzaal Gent — Blok 6 / Blok 2 / Blok 19 (FGSP/D-E-F)",
        "local_dispatch": {"dienst": "NOC Tafel België", "rol": "Dispatcher Overig België", "telefoon": "+32 3 545 02 31"},
        "seinhuis_contacten": [
            {"dienst": "Traffic Officer Seinzaal Gent (Blok 6)", "rol": "Bovenlokaal beheer Area NW", "telefoon": "+32 9 241 28 68"},
            {"dienst": "Traffic Controller Gent-Sint-Pieters / Merelbeke (Blok 6)", "rol": "Treindienst L50 / L50E / L50A / L75", "telefoon": "+32 9 241 28 62"},
            {"dienst": "Safety Controller Gent-Sint-Pieters (Blok 6)", "rol": "Veiligheid & Buitendienst Merelbeke/Melle", "telefoon": "+32 9 241 28 61"},
            {"dienst": "Supervisor / Safety Controller Blok 19 (Dendermonde)", "rol": "Dendermonde / Lokeren / Sint-Niklaas", "telefoon": "+32 9 242 62 90 / +32 9 242 62 40"},
            {"dienst": "Permanentie I-O.1 Dender (FDD)", "rol": "Denderleeuw / Aalst / Ninove / Geraardsbergen", "telefoon": "+32 9 242 66 20"}
        ],
        "havenautoriteit": None,
        "zone_risicos": [
            "Druk reizigers- en goederenverkeer op hoofdlijnen L50, L50A, L50E, L59 en L90.",
            "Strikt slotbeheer bij private aansluitingen (o.a. Tereos Aalst-Oost sloten 183/184/185 binnen 2 min, Melle slot TS 518).",
            "Specifieke hellingen (o.a. Oudenaarde spoor 781: 14,7 mm/m) en verplichte immobilisatie (3% te PW Melle, geen stopblokken)."
        ],
        "zone_snelheden": {
            "havenlijnen": "Max 20 km/u op bundelsporen",
            "aansluitingen": "Max 10 km/u op aansluitingen en werkplaatsen (PW Melle)",
            "kaden": "Stapvoets"
        }
    }
}

LEVEL_4_MOEDERBUNDELS = {
    "ramskapelle": {
        "id": "ramskapelle",
        "zone_id": "zeebrugge",
        "naam": "Bundel Ramskapelle",
        "ppgi_referentie": "PP-321-Brugge (Actiezone Zeebrugge Zuidelijk Insteekdok, Versie 37.0 - 17/10/2025)",
        "ssp_referentie": "SSP Zone Brugge blz. 16 & 17",
        "beseind": True,
        "seinen_info": "Beseinde bundel uitgerust met grote stopseinen (o.a. ND-R.7) en rangeerpaaltjes.",
        "bovenleiding_info": "Hoofdzakelijk uitgerust met volledige bovenleiding. Spoor 844 (Lijn 202B) is maar gedeeltelijk uitgerust met bovenleiding (einde aangeduid met bord).",
        "tankinstallatie": "Spoorfuelinstallatie G&V op spoor 899 (beveiligd door ontspoortong 91AR).",
        "parkeergelegenheid": [
            "Aan de tankinstallatie G&V",
            "Aan de Alfred Ronsestraat",
            "Aan het voormalige kantoor van Lineas",
            "Langs de bundelsporen"
        ],
        "cameras": "24/7 camerabewaking beheerd door Infrabel.",
        "schuifrangering": "Toegelaten richting Brugge via spoor 880 (doodspoor) mits toelating van Blok 7.",
        "bundel_sporen": [
            {"spoor": "Sporen 881 t.e.m. 897", "type": "Beseinde bundelsporen", "beveiliging": "Seinen ND-R"},
            {"spoor": "Spoor 842 & 844", "type": "Verbindingssporen L202B", "beveiliging": "Seinen"},
            {"spoor": "Spoor 880", "type": "Doodspoor schuifrangering", "beveiliging": "Stootjuk"},
            {"spoor": "Spoor 899", "type": "G&V Spoorfuelinstallatie", "beveiliging": "Ontspoortong 91AR"},
            {"spoor": "Spoor 898", "type": "Los- en laadkaaien CdMZ", "beveiliging": "Stuitklamp"},
            {"spoor": "Spoor 843", "type": "Toegang Bundel Cast (Canadakaai)", "beveiliging": "Stuitklamp"},
            {"spoor": "Spoor 872", "type": "Toegang SA C-RO Brittaniadok", "beveiliging": "Stuitklamp 321 + Ontspoortong 10R"},
            {"spoor": "Spoor 879", "type": "Toegang Bundel Toyota", "beveiliging": "Elektrische stuitklamp"}
        ],
        "spooroverzicht": [
            {"spoor": "881", "bovenleiding": "Ja", "ltl": "660 m", "lol": "640 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Ontvangst- & vertrekspoor"},
            {"spoor": "882", "bovenleiding": "Ja", "ltl": "660 m", "lol": "640 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Ontvangst- & vertrekspoor"},
            {"spoor": "883", "bovenleiding": "Ja", "ltl": "719 m", "lol": "709 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Ontvangst- & vertrekspoor"},
            {"spoor": "884", "bovenleiding": "Ja", "ltl": "719 m", "lol": "709 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Ontvangst- & vertrekspoor"},
            {"spoor": "885", "bovenleiding": "Ja", "ltl": "724 m", "lol": "704 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Ontvangst- & vertrekspoor"},
            {"spoor": "886", "bovenleiding": "Ja", "ltl": "724 m", "lol": "704 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Ontvangst- & vertrekspoor"},
            {"spoor": "887", "bovenleiding": "Ja", "ltl": "724 m", "lol": "704 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Ontvangst- & vertrekspoor"},
            {"spoor": "888", "bovenleiding": "Ja", "ltl": "746 m", "lol": "726 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Ontvangst- & vertrekspoor (max. lengte)"},
            {"spoor": "889", "bovenleiding": "Ja", "ltl": "463 m", "lol": "443 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Opstelspoor wagens"},
            {"spoor": "890", "bovenleiding": "Ja", "ltl": "425 m", "lol": "405 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Opstelspoor wagens"},
            {"spoor": "891", "bovenleiding": "Ja", "ltl": "466 m", "lol": "446 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Opstelspoor wagens"},
            {"spoor": "892", "bovenleiding": "Ja", "ltl": "477 m", "lol": "457 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Opstelspoor wagens"},
            {"spoor": "893", "bovenleiding": "Ja", "ltl": "442 m", "lol": "422 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Opstelspoor wagens"},
            {"spoor": "894", "bovenleiding": "Ja", "ltl": "469 m", "lol": "449 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Opstelspoor wagens"},
            {"spoor": "895", "bovenleiding": "Ja", "ltl": "519 m", "lol": "499 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Opstelspoor wagens"},
            {"spoor": "896", "bovenleiding": "Nee", "ltl": "164 m", "lol": "144 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Rangeerspoor (zonder BL)"},
            {"spoor": "897", "bovenleiding": "Nee", "ltl": "255 m", "lol": "235 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Uitwijkspoor beschadigde wagens"},
            {"spoor": "880", "bovenleiding": "Ja", "ltl": "105 m", "lol": "85 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Schuifrangering kant Brugge"},
            {"spoor": "842", "bovenleiding": "Nee", "ltl": "41 m", "lol": "21 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Kort verbindingsspoor L202B"},
            {"spoor": "844", "bovenleiding": "Deels (55m)", "ltl": "897 m", "lol": "877 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "L202B n. CRO (let op BL-grens!)"},
            {"spoor": "899", "bovenleiding": "Nee", "ltl": "130 m", "lol": "110 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Tankspoor G&V (ontspoortong 91AR)"}
        ],
        "overwegen_tracé": [
            {"naam": "Overweg 15", "lijn": "L202B", "type": "Automatische overweg", "beveiliging": "Ontspoortong 10R opwaarts"},
            {"naam": "Overweg 17 (Sas)", "lijn": "L202B", "type": "Manueel bediend via slotkast", "beveiliging": "Stuitklamp 321"}
        ]
    },
    "pelikaan": {
        "id": "pelikaan",
        "zone_id": "zeebrugge",
        "naam": "Bundel Pelikaan",
        "ppgi_referentie": "PP-321-Brugge (Actiezone Zeebrugge Zuidelijk Insteekdok, Versie 37.0 - 17/10/2025)",
        "ssp_referentie": "SSP Zone Brugge",
        "beseind": True,
        "seinen_info": "Beseinde bundel sporen 861 t.e.m. 871.",
        "bovenleiding_info": "Volledig uitgerust met bovenleiding.",
        "tankinstallatie": "Geen eigen tankinstallatie; gebruik tankspoor Ramskapelle.",
        "parkeergelegenheid": ["Parkeerzone Pelikaanstraat / Kaai 100-reeks"],
        "cameras": "Infrabel camerabewaking.",
        "schuifrangering": "Rangeerbewegingen via spoor 860 en 875 (doodsporen).",
        "bundel_sporen": [
            {"spoor": "Sporen 861 t.e.m. 871", "type": "Bundelsporen (verlengd v36.0)", "beveiliging": "Seinen"},
            {"spoor": "Spoor 860 & 875", "type": "Doodsporen", "beveiliging": "Stootjuk"},
            {"spoor": "Wissel 521", "type": "Aansluiting SA ICO 1", "beveiliging": "Stuitklamp"},
            {"spoor": "Wissel 502", "type": "Aansluiting SA ICO 2", "beveiliging": "Stuitklamp (koppelslot verplaatst v36.0)"},
            {"spoor": "Wissel 551 & 552", "type": "Aansluiting SA Efico & SA NDQ", "beveiliging": "Stuitklamp"}
        ],
        "spooroverzicht": [
            {"spoor": "861", "bovenleiding": "Deels (390m)", "ltl": "980 m", "lol": "960 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Nee", "functie": "Bundelspoor Pelikaan (lengte 960m)"},
            {"spoor": "862", "bovenleiding": "Deels (333m)", "ltl": "822 m", "lol": "802 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Nee", "functie": "Bundelspoor Pelikaan (lengte 802m)"},
            {"spoor": "863", "bovenleiding": "Ja", "ltl": "435 m", "lol": "415 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Nee", "functie": "Bundelspoor Pelikaan"},
            {"spoor": "864", "bovenleiding": "Ja", "ltl": "502 m", "lol": "482 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Nee", "functie": "Bundelspoor Pelikaan"},
            {"spoor": "865", "bovenleiding": "Ja", "ltl": "870 m", "lol": "850 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Nee", "functie": "Verlengd bundelspoor v36.0"},
            {"spoor": "866", "bovenleiding": "Ja", "ltl": "915 m", "lol": "895 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Nee", "functie": "Verlengd bundelspoor v36.0"},
            {"spoor": "867", "bovenleiding": "Ja", "ltl": "885 m", "lol": "865 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Nee", "functie": "Verlengd bundelspoor v36.0"},
            {"spoor": "868", "bovenleiding": "Ja", "ltl": "845 m", "lol": "825 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Nee", "functie": "Verlengd bundelspoor v36.0"},
            {"spoor": "869", "bovenleiding": "Ja", "ltl": "825 m", "lol": "805 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Nee", "functie": "Verlengd bundelspoor v36.0"},
            {"spoor": "870", "bovenleiding": "Ja", "ltl": "852 m", "lol": "832 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Nee", "functie": "Verlengd bundelspoor v36.0"},
            {"spoor": "871", "bovenleiding": "Ja", "ltl": "500 m", "lol": "480 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Nee", "functie": "Bundelspoor Pelikaan"},
            {"spoor": "875", "bovenleiding": "Ja", "ltl": "883 m", "lol": "863 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Ja", "functie": "Doodspoor (via wissel 521L)"}
        ],
        "overwegen_tracé": []
    },
    "zwankendamme": {
        "id": "zwankendamme",
        "zone_id": "zeebrugge",
        "naam": "Bundel Zwankendamme",
        "ppgi_referentie": "PP-311-Brugge (Actiezone Zeebrugge, Deel 1)",
        "ssp_referentie": "SSP Zeebrugge",
        "beseind": True,
        "seinen_info": "Vormings- en vertrekbundel Zeebrugge.",
        "bovenleiding_info": "Volledig geëlektrificeerd.",
        "tankinstallatie": "Aanwezig in vorming.",
        "parkeergelegenheid": ["Loods Zwankendamme / Stationsomgeving"],
        "cameras": "Infrabel cameratoezicht.",
        "schuifrangering": "Uitgebreide heuvel- en rangeerinstallaties.",
        "bundel_sporen": [],
        "spooroverzicht": [
            {"spoor": "521", "bovenleiding": "Ja", "ltl": "800 m", "lol": "780 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Lange bundelspoor Bundel A"},
            {"spoor": "522", "bovenleiding": "Ja", "ltl": "750 m", "lol": "730 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Lange bundelspoor Bundel A"},
            {"spoor": "523", "bovenleiding": "Ja", "ltl": "700 m", "lol": "680 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Lange bundelspoor Bundel A"},
            {"spoor": "524", "bovenleiding": "Ja", "ltl": "610 m", "lol": "590 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Omloop- & bedieningsspoor ECS 1 (BML)"},
            {"spoor": "525", "bovenleiding": "Nee", "ltl": "365 m", "lol": "345 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Doodspoor Bundel A"},
            {"spoor": "526", "bovenleiding": "Nee", "ltl": "320 m", "lol": "300 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Doodspoor Bundel A"},
            {"spoor": "527", "bovenleiding": "Nee", "ltl": "320 m", "lol": "300 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Doodspoor Bundel A"},
            {"spoor": "101-110", "bovenleiding": "Ja", "ltl": "680-740 m", "lol": "660-720 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Vormings- en vertreksporen Zwankendamme"},
            {"spoor": "135", "bovenleiding": "Nee", "ltl": "360 m", "lol": "340 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Sasspoor Blauwe Loods (ontsp. 96G)"}
        ],
        "overwegen_tracé": []
    },
    "voorhaven_west": {
        "id": "voorhaven_west",
        "zone_id": "zeebrugge",
        "naam": "Bundel Voorhaven-West",
        "ppgi_referentie": "PP-311-Brugge (Actiezone Zeebrugge Voorhaven)",
        "ssp_referentie": "SSP Zeebrugge",
        "beseind": True,
        "seinen_info": "Seinen Voorhaven L202.",
        "bovenleiding_info": "Grotendeels geëlektrificeerd.",
        "tankinstallatie": "Geen.",
        "parkeergelegenheid": ["Kielbankstraat / Kustlaan"],
        "cameras": "Haven- en Infrabel camera's.",
        "schuifrangering": "Rangeerbewegingen via bundelhals.",
        "bundel_sporen": [],
        "spooroverzicht": [
            {"spoor": "Dartline 1", "bovenleiding": "Nee", "ltl": "637 m", "lol": "617 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Opstel- en herstelspoor Dartline"},
            {"spoor": "Dartline 2", "bovenleiding": "Nee", "ltl": "632 m", "lol": "612 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Opstel- en herstelspoor Dartline"},
            {"spoor": "Dartline 3", "bovenleiding": "Nee", "ltl": "643 m", "lol": "623 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Opstel- en herstelspoor Dartline"},
            {"spoor": "Stora 1", "bovenleiding": "Nee", "ltl": "320 m", "lol": "300 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Plaatsingsspoor binnen in loods"},
            {"spoor": "Stora 2", "bovenleiding": "Nee", "ltl": "320 m", "lol": "300 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Uithaalspoor getrokken beweging"},
            {"spoor": "Bundel Voorhaven", "bovenleiding": "Deels", "ltl": "500-600 m", "lol": "480-580 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Kaaibedieningssporen Voorhaven L202"}
        ],
        "overwegen_tracé": []
    },
    "nid": {
        "id": "nid",
        "zone_id": "zeebrugge",
        "naam": "Bundel NID (Noordelijk Insteekdok)",
        "ppgi_referentie": "PP-311-Brugge (Actiezone Zeebrugge, Deel 1)",
        "ssp_referentie": "SSP Zeebrugge",
        "beseind": True,
        "seinen_info": "Beseinde bundel sporen 1 t.e.m. 5.",
        "bovenleiding_info": "Gedeeltelijke bovenleiding.",
        "tankinstallatie": "Geen.",
        "parkeergelegenheid": ["NID Kaaiweg"],
        "cameras": "Havenbewaking.",
        "schuifrangering": "Kleine beweging via Zwankendamme.",
        "bundel_sporen": [
            {"spoor": "Spoor 1", "type": "NID Spoor", "lengte": "354m"},
            {"spoor": "Spoor 2", "type": "NID Spoor", "lengte": "537m"},
            {"spoor": "Spoor 3", "type": "NID Spoor", "lengte": "598m"},
            {"spoor": "Spoor 4", "type": "NID Spoor", "lengte": "507m"},
            {"spoor": "Spoor 5", "type": "NID Spoor", "lengte": "540m"}
        ],
        "spooroverzicht": [
            {"spoor": "1", "bovenleiding": "Nee", "ltl": "374 m", "lol": "354 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Achterkaaibundel NID"},
            {"spoor": "2", "bovenleiding": "Nee", "ltl": "557 m", "lol": "537 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Achterkaaibundel NID"},
            {"spoor": "3", "bovenleiding": "Nee", "ltl": "618 m", "lol": "598 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Achterkaaibundel NID"},
            {"spoor": "4", "bovenleiding": "Nee", "ltl": "527 m", "lol": "507 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Achterkaaibundel NID"},
            {"spoor": "5", "bovenleiding": "Nee", "ltl": "527 m", "lol": "507 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Achterkaaibundel NID"},
            {"spoor": "6", "bovenleiding": "Nee", "ltl": "530 m", "lol": "510 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Achterkaaibundel NID"},
            {"spoor": "7", "bovenleiding": "Nee", "ltl": "498 m", "lol": "478 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Achterkaaibundel NID"},
            {"spoor": "8", "bovenleiding": "Nee", "ltl": "521 m", "lol": "501 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Achterkaaibundel NID"},
            {"spoor": "9", "bovenleiding": "Nee", "ltl": "567 m", "lol": "547 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Achterkaaibundel NID"},
            {"spoor": "10", "bovenleiding": "Nee", "ltl": "644 m", "lol": "624 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Doorgangsspoor naar sporen 11 & 12"},
            {"spoor": "11", "bovenleiding": "Nee", "ltl": "340 m", "lol": "320 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "functie": "ICO 3 Laadhelling auto's"},
            {"spoor": "12", "bovenleiding": "Nee", "ltl": "340 m", "lol": "320 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "functie": "ICO 3 Laadhelling auto's"},
            {"spoor": "Westerover 4", "bovenleiding": "Nee", "ltl": "574 m", "lol": "554 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "functie": "NID Westerover achterkaaispoor"},
            {"spoor": "Westerover 5", "bovenleiding": "Nee", "ltl": "574 m", "lol": "554 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "functie": "NID Westerover achterkaaispoor"}
        ],
        "overwegen_tracé": []
    },
    "brugge_vorming": {
        "id": "brugge_vorming",
        "zone_id": "brugge",
        "naam": "Bundels Brugge (Vorming & Bundel M)",
        "ppgi_referentie": "PPGI_1_FR_B_Brugge (Versie 1.0 - 12/06/2026)",
        "ssp_referentie": "SSP Brugge",
        "beseind": True,
        "seinen_info": "Beseinde rangeerbundels L50A / L51.",
        "bovenleiding_info": "Volledig geëlektrificeerd.",
        "tankinstallatie": "Aanwezig te Brugge.",
        "parkeergelegenheid": ["Stationsomgeving Brugge / Spoorwegstraat"],
        "cameras": "Infrabel cameratoezicht.",
        "schuifrangering": "Toegelaten conform seinzaal Brugge.",
        "bundel_sporen": [],
        "spooroverzicht": [
            {"spoor": "651-657", "bovenleiding": "Ja", "ltl": "180-280 m", "lol": "160-260 m", "helling": "0-1 mm/m naar Gent", "doodspoor": "Nee", "functie": "Bundel A Brugge (Reizigers/Vorming)"},
            {"spoor": "681-687", "bovenleiding": "Ja", "ltl": "164-318 m", "lol": "144-298 m", "helling": "0-1 mm/m naar Gent", "doodspoor": "Nee", "functie": "Bundel B Brugge"},
            {"spoor": "661-664", "bovenleiding": "Ja", "ltl": "625-755 m", "lol": "605-735 m", "helling": "2-3 mm/m (naar het midden van de sporen)", "doodspoor": "Nee", "functie": "Bundel U • Goederen- & vormingsbundel"},
            {"spoor": "665-667", "bovenleiding": "Ja", "ltl": "670 m", "lol": "650 m", "helling": "2-3 mm/m (naar het midden van de sporen)", "doodspoor": "Nee", "functie": "Bundel V • Goederenbundel"},
            {"spoor": "675 / 676", "bovenleiding": "Nee", "ltl": "ca. 200 m", "lol": "ca. 180 m", "helling": "Sterke daling naar station Brugge (schaats verplicht!)", "doodspoor": "Ja", "functie": "Aansluiting SA Alstom"}
        ],
        "overwegen_tracé": []
    },
    "plassendale": {
        "id": "plassendale",
        "zone_id": "oostende",
        "naam": "Bundel Plassendale 1",
        "ppgi_referentie": "PP-341-Brugge (Actiezone Oostende, Versie 25.0)",
        "ssp_referentie": "SSP Oostende",
        "beseind": True,
        "seinen_info": "Beseinde bundel L50A.",
        "bovenleiding_info": "Bovenleiding aanwezig.",
        "tankinstallatie": "Oostende.",
        "parkeergelegenheid": ["Industrieterrein Plassendale"],
        "cameras": "Toezicht aanwezig.",
        "schuifrangering": "Kleine beweging.",
        "bundel_sporen": [],
        "spooroverzicht": [
            {"spoor": "3", "bovenleiding": "Nee", "ltl": "498 m", "lol": "478 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Laad- en losspoor goederen Plassendale"},
            {"spoor": "4", "bovenleiding": "Nee", "ltl": "498 m", "lol": "478 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Laad- en losspoor goederen Plassendale"},
            {"spoor": "Tilbury 1 & 2", "bovenleiding": "Nee", "ltl": "330 m", "lol": "310 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Laad- en losspoor goederenoverslag"},
            {"spoor": "Proviron", "bovenleiding": "Nee", "ltl": "300 m", "lol": "280 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Spooraansluiting Chemie Proviron"}
        ],
        "overwegen_tracé": []
    },
    "kortrijk_vorming": {
        "id": "kortrijk_vorming",
        "zone_id": "kortrijk",
        "naam": "Bundels Kortrijk (Vorming, Goederen & Lauwe)",
        "ppgi_referentie": "PPGI_1_FR_D_Kortrijk (Versie 2.0 - 18/09/2026)",
        "ssp_referentie": "SSP Kortrijk",
        "beseind": True,
        "seinen_info": "Seinzaal Kortrijk.",
        "bovenleiding_info": "Geëlektrificeerd L75.",
        "tankinstallatie": "Kortrijk.",
        "parkeergelegenheid": ["Kortrijk Goederenkoer / Stationsomgeving"],
        "cameras": "Infrabel toezicht.",
        "schuifrangering": "Rangeerregels Kortrijk.",
        "bundel_sporen": [],
        "spooroverzicht": [
            {"spoor": "Spoor 357", "bovenleiding": "Nee", "ltl": "541 m", "lol": "521 m", "helling": "5,1 mm/m (r. Kortrijk)", "doodspoor": "Ja", "functie": "Kopspoor Bundel A"},
            {"spoor": "Spoor 358", "bovenleiding": "Nee", "ltl": "475 m", "lol": "455 m", "helling": "5,1 mm/m (r. Kortrijk)", "doodspoor": "Ja", "functie": "Kopspoor Bundel A"},
            {"spoor": "Spoor 359", "bovenleiding": "Ja", "ltl": "460 m", "lol": "440 m", "helling": "5,1 mm/m (r. Kortrijk)", "doodspoor": "Ja", "functie": "Kopspoor Bundel A"},
            {"spoor": "Spoor 360", "bovenleiding": "Nee", "ltl": "604 m", "lol": "584 m", "helling": "5,1 mm/m (r. Kortrijk)", "doodspoor": "Ja", "functie": "Kopspoor Bundel A"},
            {"spoor": "Spoor 227", "bovenleiding": "Ja", "ltl": "566 m", "lol": "546 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 228", "bovenleiding": "Ja", "ltl": "527 m", "lol": "507 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 229", "bovenleiding": "Ja", "ltl": "469 m", "lol": "449 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 230", "bovenleiding": "Ja", "ltl": "469 m", "lol": "449 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 231", "bovenleiding": "Ja", "ltl": "672 m", "lol": "652 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 232", "bovenleiding": "Ja", "ltl": "672 m", "lol": "652 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 233", "bovenleiding": "Ja", "ltl": "611 m", "lol": "591 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 234", "bovenleiding": "Ja", "ltl": "548 m", "lol": "528 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 235", "bovenleiding": "Ja", "ltl": "546 m", "lol": "526 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 236", "bovenleiding": "Ja", "ltl": "594 m", "lol": "574 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 237", "bovenleiding": "Nee", "ltl": "604 m", "lol": "584 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 238", "bovenleiding": "Nee", "ltl": "492 m", "lol": "472 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 239", "bovenleiding": "Nee", "ltl": "491 m", "lol": "471 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 379", "bovenleiding": "Ja", "ltl": "85 m", "lol": "65 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Ja", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 380", "bovenleiding": "Ja", "ltl": "166 m", "lol": "146 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Ja", "functie": "Vormingsspoor Bundel B"},
            {"spoor": "Spoor 221 WART", "bovenleiding": "Nee", "ltl": "420 m", "lol": "400 m", "helling": "1,7 mm/m (r. Kortrijk)", "doodspoor": "Ja", "functie": "Vormingsspoor Bundel C"},
            {"spoor": "Spoor 222", "bovenleiding": "Ja", "ltl": "724 m", "lol": "704 m", "helling": "1,7 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel C"},
            {"spoor": "Spoor 223", "bovenleiding": "Ja", "ltl": "679 m", "lol": "659 m", "helling": "1,7 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel C"},
            {"spoor": "Spoor 224", "bovenleiding": "Ja", "ltl": "500 m", "lol": "480 m", "helling": "1,7 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel C"},
            {"spoor": "Spoor 225", "bovenleiding": "Ja", "ltl": "465 m", "lol": "445 m", "helling": "1,7 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel C"},
            {"spoor": "Spoor 226", "bovenleiding": "Ja", "ltl": "505 m", "lol": "485 m", "helling": "1,7 mm/m (r. Kortrijk)", "doodspoor": "Nee", "functie": "Vormingsspoor Bundel C"},
            {"spoor": "Spoor 356", "bovenleiding": "Ja", "ltl": "491 m", "lol": "471 m", "helling": "5,1 mm/m (r. Kortrijk)", "doodspoor": "Ja", "functie": "Vormingsspoor Bundel C"},
            {"spoor": "Spoor 242", "bovenleiding": "Ja", "ltl": "843 m", "lol": "823 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 246", "bovenleiding": "Ja", "ltl": "417 m", "lol": "397 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 247", "bovenleiding": "Ja", "ltl": "447 m", "lol": "427 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 248", "bovenleiding": "Ja", "ltl": "405 m", "lol": "385 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 249", "bovenleiding": "Ja", "ltl": "405 m", "lol": "385 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 250", "bovenleiding": "Ja", "ltl": "144 m", "lol": "124 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 251", "bovenleiding": "Ja", "ltl": "286 m", "lol": "266 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 252", "bovenleiding": "Ja", "ltl": "276 m", "lol": "256 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 253", "bovenleiding": "Ja", "ltl": "348 m", "lol": "328 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 254", "bovenleiding": "Ja", "ltl": "325 m", "lol": "305 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 255", "bovenleiding": "Ja", "ltl": "335 m", "lol": "315 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 256", "bovenleiding": "Ja", "ltl": "355 m", "lol": "335 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 257", "bovenleiding": "Ja", "ltl": "344 m", "lol": "324 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 258", "bovenleiding": "Ja", "ltl": "364 m", "lol": "344 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 259", "bovenleiding": "Ja", "ltl": "330 m", "lol": "310 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Spoor 260", "bovenleiding": "Ja", "ltl": "330 m", "lol": "310 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "NMBS-Technics / Opstel"},
            {"spoor": "Lauwe 1 & 2", "bovenleiding": "Ja", "ltl": "500 m", "lol": "480 m", "helling": "0-1 mm/m", "doodspoor": "Nee", "functie": "Vormingsspoor Lauwe"},
            {"spoor": "Aansluiting I-O.3", "bovenleiding": "Ja", "ltl": "380 m", "lol": "360 m", "helling": "0-1 mm/m", "doodspoor": "Ja", "functie": "Industriespoor Kortrijk"}
        ],
        "overwegen_tracé": []
    },
    "lijn69_poperinge": {
        "id": "lijn69_poperinge",
        "zone_id": "kortrijk",
        "naam": "Lijn 69 (Kortrijk – Ieper – Poperinge)",
        "ppgi_referentie": "PPGI_1_FR_D (Spoorlijn 69, Blz. 30 & 38)",
        "ssp_referentie": "SSP Zone Kortrijk / Lijn 69",
        "beseind": False,
        "seinen_info": "Enkelsporig baanvak met goederensporen te Poperinge.",
        "bovenleiding_info": "Volledig geëlektrificeerd (3kV DC).",
        "tankinstallatie": "Kortrijk Vorming.",
        "parkeergelegenheid": ["Europalaan / Stationsomgeving Poperinge"],
        "cameras": "Toezicht Infrabel / NMBS.",
        "schuifrangering": "Bedieningsbeweging op spoor 4 & 5 mits toelating Seinzaal Kortrijk (FR/D).",
        "bundel_sporen": [
            {"spoor": "Spoor 4 (654)", "type": "Goederenspoor Poperinge", "beveiliging": "Stootblok"},
            {"spoor": "Spoor 5 (655)", "type": "Goederenspoor Poperinge", "beveiliging": "Stootblok"}
        ],
        "spooroverzicht": [
            {"spoor": "4 (654)", "bovenleiding": "Ja", "ltl": "322 m", "lol": "302 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Goederenspoor Poperinge"},
            {"spoor": "5 (655)", "bovenleiding": "Ja", "ltl": "322 m", "lol": "302 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Goederenspoor Poperinge"},
            {"spoor": "681", "bovenleiding": "Ja", "ltl": "94 m", "lol": "74 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Doodspoor Poperinge"},
            {"spoor": "121", "bovenleiding": "Ja", "ltl": "308 m", "lol": "288 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Rangeersas L.69 tussen P-O.3 en stopbord"}
        ],
        "overwegen_tracé": []
    },
    "roeselare_bundel": {
        "id": "roeselare_bundel",
        "zone_id": "brugge",
        "naam": "Bundels Roeselare & Lichtervelde (L66)",
        "ppgi_referentie": "PPGI_1_FR_B (Lijn 66 / L73)",
        "ssp_referentie": "SSP Midden-West-Vlaanderen",
        "beseind": True,
        "seinen_info": "Seinzaal Brugge (FR/B).",
        "bovenleiding_info": "Geëlektrificeerd L66.",
        "tankinstallatie": "Brugge Vorming.",
        "parkeergelegenheid": ["Goederenkoer Roeselare"],
        "cameras": "Infrabel cameratoezicht.",
        "schuifrangering": "Conform Seinzaal Brugge.",
        "bundel_sporen": [],
        "spooroverzicht": [
            {"spoor": "Sporen 1-4", "bovenleiding": "Ja", "ltl": "480-550 m", "lol": "460-530 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Goederenbundel Roeselare (L66)"},
            {"spoor": "LCI Lichtervelde", "bovenleiding": "Nee", "ltl": "200 m", "lol": "180 m", "helling": "0-1 mm/m", "doodspoor": "Ja", "functie": "Infrabel Logistiek spoor"}
        ],
        "overwegen_tracé": []
    },
    "kust_bundels": {
        "id": "kust_bundels",
        "zone_id": "brugge",
        "naam": "Bundels Blankenberge & De Panne",
        "ppgi_referentie": "PPGI_1_FR_B (Lijn 51 & Lijn 73)",
        "ssp_referentie": "SSP Zone Kust",
        "beseind": True,
        "seinen_info": "Seinzaal Brugge (FR/B).",
        "bovenleiding_info": "Geëlektrificeerd (L51) / Deels diesel (L73).",
        "tankinstallatie": "Brugge Vorming.",
        "parkeergelegenheid": ["Stationsomgeving"],
        "cameras": "Infrabel toezicht.",
        "schuifrangering": "Conform Seinzaal Brugge.",
        "bundel_sporen": [],
        "spooroverzicht": [
            {"spoor": "Blankenberge Bundel M", "bovenleiding": "Ja", "ltl": "340 m", "lol": "320 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Opstelbundel M Blankenberge"},
            {"spoor": "De Panne Sporen 1-2", "bovenleiding": "Nee", "ltl": "270 m", "lol": "250 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Grenssporen De Panne (L73)"}
        ],
        "overwegen_tracé": []
    },
    "oostende_vorming": {
        "id": "oostende_vorming",
        "zone_id": "oostende",
        "naam": "Bundels Oostende (Vorming, Handelsdok & Tractie)",
        "ppgi_referentie": "PP-341-Brugge (Actiezone Oostende, Versie 25.0)",
        "ssp_referentie": "SSP Zone Oostende",
        "beseind": True,
        "seinen_info": "Seinzaal Oostende (Blok 4).",
        "bovenleiding_info": "Geëlektrificeerd L50A.",
        "tankinstallatie": "Aanwezig te Oostende Tractie.",
        "parkeergelegenheid": ["Oostende Spoorwegcomplex"],
        "cameras": "Infrabel cameratoezicht.",
        "schuifrangering": "Rangeerbewegingen via Seinzaal Oostende.",
        "bundel_sporen": [],
        "spooroverzicht": [
            {"spoor": "114", "bovenleiding": "Ja", "ltl": "600 m", "lol": "580 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Ontvangstspoor goederentreinen Oostende"},
            {"spoor": "117-118", "bovenleiding": "Nee", "ltl": "360 m", "lol": "340 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Laad- en losspoor I-O.3 Oostende Vorming"},
            {"spoor": "Bundel A (400-418)", "bovenleiding": "Ja", "ltl": "270-380 m", "lol": "250-360 m", "helling": "1 mm/m", "doodspoor": "Deels", "functie": "Vormingsbundel Oostende"}
        ],
        "overwegen_tracé": []
    },
    "zeebrugge_kaai": {
        "id": "zeebrugge_kaai",
        "zone_id": "zeebrugge",
        "naam": "Bundels Zeebrugge Kaai (Voorhaven & CHZ)",
        "ppgi_referentie": "PP-311-Brugge (Actiezone Zeebrugge Voorhaven)",
        "ssp_referentie": "SSP Zeebrugge",
        "beseind": True,
        "seinen_info": "Blok 7 Zeebrugge.",
        "bovenleiding_info": "Grotendeels geëlektrificeerd.",
        "tankinstallatie": "Ramskapelle G&V.",
        "parkeergelegenheid": ["Zeebrugge Kaaiweg / CHZ"],
        "cameras": "Haven- en Infrabel camera's.",
        "schuifrangering": "Kleine beweging.",
        "bundel_sporen": [],
        "spooroverzicht": [
            {"spoor": "Zeebrugge Kaai (851)", "bovenleiding": "Nee", "ltl": "340 m", "lol": "320 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Havenkaaispoor Zeebrugge (via spoor 851)"},
            {"spoor": "Zweedse Kaai 1-2", "bovenleiding": "Nee", "ltl": "320 m", "lol": "300 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Kaaibediening Zweedse Kaai"}
        ],
        "overwegen_tracé": []
    },
    # --- OOST-VLAANDEREN MOEDERBUNDELS (FGSP/A, B, C, D, E, F) ---
    "gent_zeehaven_vorming": {
        "id": "gent_zeehaven_vorming",
        "zone_id": "gent_zeehaven",
        "naam": "Gent-Zeehaven Vorming (FGZH)",
        "ppgi_referentie": "PPGI_1_FGSP_C_Gent-Zeehaven Vorming (Versie 2.0 - 13/12/2026)",
        "ssp_referentie": "SSP Zone Gent (Gent-Zeehaven Vorming)",
        "beseind": True,
        "seinen_info": "Centraal vormingsstation beheerd door Blok 13 Gent-Zeehaven (EBP TRI kant Lokeren).",
        "bovenleiding_info": "Bundel D (221-232) volledig onder bovenleiding; Bundel E (265-272), Bundel G & Groene Banaan niet onder bovenleiding.",
        "tankinstallatie": "Tankinstallatie aanwezig te Gent-Zeehaven Vorming (L59).",
        "parkeergelegenheid": ["Parking Gent-Zeehaven Vorming (zie bijlage 1.10.3 PPGI FGSP/C)"],
        "cameras": "CCTV-camera's Infrabel Blok 13.",
        "schuifrangering": "Rangeerdienst onder leiding van Blok 13; schriftelijke bundelbezetting via areanw.blok19.dendermonde@infrabel.be.",
        "bundel_sporen": [
            {"spoor": "Bundel D (221 t.e.m. 232)", "type": "Beseinde ontvangst-/vertreksporen", "beveiliging": "Seinen Blok 13"},
            {"spoor": "Bundel E (265 t.e.m. 272)", "type": "Overgedragen aan I-O.3 (SA)", "beveiliging": "Wissel 74D / 65F / 27F"},
            {"spoor": "Bundel G & Groene Banaan (273-276)", "type": "Overgedragen aan I-O.3 (SA)", "beveiliging": "Seinen G-D.13 / J-F.13 / N-F.13"},
            {"spoor": "Tankinstallatie FGZH", "type": "Dieseltankstation", "beveiliging": "Specifieke tankprocedure"}
        ],
        "spooroverzicht": [
            {"spoor": "221", "bovenleiding": "Ja", "ltl": "498 m", "lol": "498 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundel D ontvangst/vertrek"},
            {"spoor": "222-223", "bovenleiding": "Ja", "ltl": "476-483 m", "lol": "476-483 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundel D ontvangst/vertrek"},
            {"spoor": "224-225", "bovenleiding": "Ja", "ltl": "525 m", "lol": "525 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundel D ontvangst/vertrek"},
            {"spoor": "226-228", "bovenleiding": "Ja", "ltl": "531-565 m", "lol": "531-565 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundel D ontvangst/vertrek"},
            {"spoor": "229-231", "bovenleiding": "Ja", "ltl": "464-547 m", "lol": "464-547 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundel D ontvangst/vertrek"},
            {"spoor": "232", "bovenleiding": "Ja", "ltl": "656 m", "lol": "656 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundel D langste spoor"}
        ],
        "overwegen_tracé": [
            {"naam": "Wiedauwkaaispoorbrug", "lijn": "L58", "type": "Beweegbare spoorbrug tussen FGZH en Wondelgem", "beveiliging": "Beseind Blok 13"}
        ]
    },
    "bundel_wondelgem": {
        "id": "bundel_wondelgem",
        "zone_id": "gent_zeehaven",
        "naam": "Bundel Wondelgem",
        "ppgi_referentie": "PPGI_1_FGSP_A_Gent-Zeehaven Linkeroever (Versie 2.0 - 13/12/2026)",
        "ssp_referentie": "SSP Zone Gent (Wondelgem L58/L55)",
        "beseind": True,
        "seinen_info": "Beheerd door Blok 13 Gent-Zeehaven (TC L58/L59).",
        "bovenleiding_info": "Niet geëlektrificeerd (enkel dieseltractie).",
        "tankinstallatie": "Geen (gebruik FGZH Vorming).",
        "parkeergelegenheid": ["Omgeving station Wondelgem / Pantserschipstraat"],
        "cameras": "Infrabel toezicht.",
        "schuifrangering": "Toegang tot SA Taminco via L55 wissel 14N (koppelslot).",
        "bundel_sporen": [
            {"spoor": "Sporen 621 t.e.m. 623", "type": "Bundelsporen (280m)", "beveiliging": "Seinen Blok 13"},
            {"spoor": "Spoor 641", "type": "Doodspoor (230m)", "beveiliging": "Stootjuk"},
            {"spoor": "Wissel 14N (L55)", "type": "Aansluiting SA Taminco", "beveiliging": "Koppelslot"}
        ],
        "spooroverzicht": [
            {"spoor": "621", "bovenleiding": "Nee", "ltl": "280 m", "lol": "280 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundelspoor Wondelgem"},
            {"spoor": "622", "bovenleiding": "Nee", "ltl": "280 m", "lol": "280 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundelspoor Wondelgem"},
            {"spoor": "623", "bovenleiding": "Nee", "ltl": "280 m", "lol": "280 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundelspoor Wondelgem"},
            {"spoor": "641", "bovenleiding": "Nee", "ltl": "230 m", "lol": "230 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Doodspoor Wondelgem"}
        ],
        "overwegen_tracé": []
    },
    "langerbrugge": {
        "id": "langerbrugge",
        "zone_id": "gent_zeehaven",
        "naam": "Dienstvoorziening Langerbrugge",
        "ppgi_referentie": "PPGI_1_FGSP_A_Gent-Zeehaven Linkeroever (Versie 2.0 - 13/12/2026)",
        "ssp_referentie": "SSP Zone Gent (L55A / L216 / L217)",
        "beseind": False,
        "seinen_info": "L55A, L216 en L217: exploitatiewijze 'Eén krachtvoertuig toegelaten'; IG bedient toestellen.",
        "bovenleiding_info": "Niet geëlektrificeerd (enkel dieseltractie).",
        "tankinstallatie": "Geen (gebruik FGZH Vorming).",
        "parkeergelegenheid": ["Langerbruggekaai / Wondelgemkaai"],
        "cameras": "Geen permanente IB-camera's.",
        "schuifrangering": "Voorbehouden aan bedieningen van Kronos, Stora Enso, Taminco, Disteel en CPU Polymers II (EOC).",
        "bundel_sporen": [
            {"spoor": "L55A wissel 223", "type": "SA Stora Enso", "beveiliging": "Slot 112 & doodspoor"},
            {"spoor": "L55A wissel 226", "type": "SA Kronos Europe", "beveiliging": "Slot 413 & ontspoortong (straal 108m)"},
            {"spoor": "L216", "type": "SA Disteel", "beveiliging": "Slot 234 & stuitklamp"},
            {"spoor": "L217", "type": "SA CPU Polymers II (EOC)", "beveiliging": "Slot 412 & stuitklamp"}
        ],
        "spooroverzicht": [
            {"spoor": "L55A Spoor 1", "bovenleiding": "Nee", "ltl": "860 m", "lol": "860 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bedieningsspoor Langerbrugge"},
            {"spoor": "Kaaisporen 1 & 2", "bovenleiding": "Nee", "ltl": "215 m", "lol": "215 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Opstel-/rangeersporen"}
        ],
        "overwegen_tracé": [
            {"naam": "OW 8 & OW 10", "lijn": "L55A", "type": "Bedieningskast", "beveiliging": "Manuele activatie"},
            {"naam": "OW 39, 39a & 40", "lijn": "L216", "type": "AP-BP-seinen", "beveiliging": "Disteel"},
            {"naam": "OW 1 & OW 2", "lijn": "L217", "type": "AP-BP-seinen", "beveiliging": "CPU Polymers II"}
        ]
    },
    "bundel_zandeken": {
        "id": "bundel_zandeken",
        "zone_id": "gent_zeehaven",
        "naam": "Bundel Zandeken (Kluizendok)",
        "ppgi_referentie": "PPGI_1_FGSP_A_Gent-Zeehaven Linkeroever (Versie 2.0 - 13/12/2026)",
        "ssp_referentie": "SSP Zone Gent (Bundel Zandeken / Kluizendok)",
        "beseind": False,
        "seinen_info": "VRG-zone (sporen 771-781 & doodsporen 17-18). Omloopspoor 781 vrij bij einde VRG. 20 min vooraanmelding.",
        "bovenleiding_info": "Niet geëlektrificeerd (enkel dieseltractie).",
        "tankinstallatie": "Geen (gebruik FGZH Vorming).",
        "parkeergelegenheid": ["Kluizendok-Noord / Zandeken"],
        "cameras": "Haven- en terminalcamera's.",
        "schuifrangering": "Opgeduwde bediening naar L219 (SA ITG) via spoor 791 en wissel 701Q; toelating VRG + Blok 13.",
        "bundel_sporen": [
            {"spoor": "Sporen 771 t.e.m. 778", "type": "Bundelsporen VRG (720-752m)", "beveiliging": "VRG + Blok 13"},
            {"spoor": "Spoor 781", "type": "Omloopspoor (862m)", "beveiliging": "Vrij bij einde VRG"},
            {"spoor": "Spoor 770 & Doodsporen 17-18", "type": "Doodsporen (348-400m)", "beveiliging": "Stootjuk"},
            {"spoor": "L219 wissel 701Q", "type": "SA Interface Terminal Gent (ITG)", "beveiliging": "Stuitklamp & slot 433"}
        ],
        "spooroverzicht": [
            {"spoor": "770", "bovenleiding": "Nee", "ltl": "400 m", "lol": "400 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Doodspoor Zandeken"},
            {"spoor": "771-774", "bovenleiding": "Nee", "ltl": "720-735 m", "lol": "720-735 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundelsporen Zandeken (VRG)"},
            {"spoor": "775-778", "bovenleiding": "Nee", "ltl": "741-752 m", "lol": "741-752 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundelsporen Zandeken (VRG)"},
            {"spoor": "781", "bovenleiding": "Nee", "ltl": "862 m", "lol": "862 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Omloopspoor (vrij bij einde VRG)"},
            {"spoor": "17 & 18", "bovenleiding": "Nee", "ltl": "348 m", "lol": "348 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Doodsporen Kluizendok-Noord"}
        ],
        "overwegen_tracé": [
            {"naam": "OW 1 (L219)", "lijn": "L219", "type": "Cat 3 — AP-BP-seinen / te sleutelen", "beveiliging": "Stoppen vóór overschrijding"},
            {"naam": "OW 2 (L219)", "lijn": "L219", "type": "Cat 4", "beveiliging": "Verbod op voettrede bij opduwen"}
        ]
    },
    "darsen_noorddok": {
        "id": "darsen_noorddok",
        "zone_id": "gent_zeehaven",
        "naam": "Bundel Darsen / Noorddok",
        "ppgi_referentie": "PPGI_1_FGSP_B_Gent-Zeehaven Rechteroever (Versie 3.0 - 13/12/2026)",
        "ssp_referentie": "SSP Zone Gent (Darsen / Noorddok L204)",
        "beseind": False,
        "seinen_info": "Exploitatiewijze 'Eén spoorwegonderneming toegelaten'; IG bedient alle toestellen ter plaatse.",
        "bovenleiding_info": "Niet geëlektrificeerd (L204 dieseltractie).",
        "tankinstallatie": "Geen (gebruik FGZH Vorming).",
        "parkeergelegenheid": ["Farmanstraat / Port Arthurlaan"],
        "cameras": "Haven- en terminalcamera's.",
        "schuifrangering": "Bediening Sea-Tank (wissel 218G), CBM-Middendok (wissel 279G) en Galloo NV (wissel 304G).",
        "bundel_sporen": [
            {"spoor": "Sporen 1, 5, 8 (Darsen)", "type": "Bundelsporen (232-335m)", "beveiliging": "Eén SO toegelaten"},
            {"spoor": "Noorddok sporen 2 & 3", "type": "Doodsporen (306m)", "beveiliging": "Stootjuk"},
            {"spoor": "Wissel 218G / 279G / 304G", "type": "SA Sea-Tank / CBM Middendok / Galloo", "beveiliging": "Stuitklampen & Slot 363G (Galloo)"}
        ],
        "spooroverzicht": [
            {"spoor": "Darsen 1", "bovenleiding": "Nee", "ltl": "250 m", "lol": "250 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundelspoor Darsen"},
            {"spoor": "Darsen 5", "bovenleiding": "Nee", "ltl": "335 m", "lol": "335 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundelspoor Darsen"},
            {"spoor": "Noorddok 2 & 3", "bovenleiding": "Nee", "ltl": "306 m", "lol": "306 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Doodsporen Noorddok"}
        ],
        "overwegen_tracé": []
    },
    "sifferdok": {
        "id": "sifferdok",
        "zone_id": "gent_zeehaven",
        "naam": "Bundel Sifferdok (LO & RO)",
        "ppgi_referentie": "PPGI_1_FGSP_B_Gent-Zeehaven Rechteroever (Versie 3.0 - 13/12/2026)",
        "ssp_referentie": "SSP Zone Gent (Sifferdok L204)",
        "beseind": False,
        "seinen_info": "Sifferdok-Linkeroever & Sifferdok-Rechteroever: telkens 'Eén spoorwegonderneming toegelaten'.",
        "bovenleiding_info": "Niet geëlektrificeerd (L204 dieseltractie).",
        "tankinstallatie": "Geen (gebruik FGZH Vorming).",
        "parkeergelegenheid": ["John F. Kennedylaan / Kaai 96-105 / Port Arthurlaan"],
        "cameras": "Terminalcamera's CBM / Ghent Coal.",
        "schuifrangering": "Opgeduwde bediening Bundel Linkeroever (CBM); getrokken/opgeduwde bediening Sifferdok RO (Ghent Coal).",
        "bundel_sporen": [
            {"spoor": "Spoor 360 (Sifferdok LO)", "type": "Bundel Linkeroever / CBM (395m)", "beveiliging": "AP/BP seinen & OW cat 2"},
            {"spoor": "Sporen 2 & 3 (Sifferdok RO)", "type": "Kaaisporen 96-105 (1885m)", "beveiliging": "Eén SO toegelaten"},
            {"spoor": "Sporen 5 t.e.m. 8 (Sifferdok RO)", "type": "Bundel Ghent Coal (525-635m)", "beveiliging": "OW cat 5"}
        ],
        "spooroverzicht": [
            {"spoor": "360 (LO)", "bovenleiding": "Nee", "ltl": "395 m", "lol": "395 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Bundel Linkeroever (CBM)"},
            {"spoor": "323", "bovenleiding": "Nee", "ltl": "620 m", "lol": "620 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Verbindingsspoor Sifferdok"},
            {"spoor": "RO 5-6", "bovenleiding": "Nee", "ltl": "525 m", "lol": "525 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Sifferdok RO (Ghent Coal)"},
            {"spoor": "RO 7-8", "bovenleiding": "Nee", "ltl": "595-635 m", "lol": "595-635 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Sifferdok RO (Ghent Coal)"}
        ],
        "overwegen_tracé": [
            {"naam": "OW Cat 2 Bundel Linkeroever", "lijn": "L204", "type": "AP/BP-seinen", "beveiliging": "Te voet begeleiden + BI-Flash"}
        ]
    },
    "bundel_mercator": {
        "id": "bundel_mercator",
        "zone_id": "gent_zeehaven",
        "naam": "Bundel Mercator (Mercatordok)",
        "ppgi_referentie": "PPGI_1_FGSP_B_Gent-Zeehaven Rechteroever (Versie 3.0 - 13/12/2026)",
        "ssp_referentie": "SSP Zone Gent (Mercatordok L204)",
        "beseind": False,
        "seinen_info": "VRG-zone (sporen 1-12). Omloopspoor 8 vrij bij einde VRG. 20 min vooraanmelding bij Blok 13.",
        "bovenleiding_info": "Niet geëlektrificeerd (L204 dieseltractie).",
        "tankinstallatie": "Geen (gebruik FGZH Vorming).",
        "parkeergelegenheid": ["Skaldenstraat / Mercatordok"],
        "cameras": "Terminalcamera's Stukwerkers / Volvo.",
        "schuifrangering": "Sleutels SA CBM (442) en Site Stukwerkers (123) moeten terug op slot bij einde VRG.",
        "bundel_sporen": [
            {"spoor": "Sporen 1 t.e.m. 6", "type": "Bundelsporen VRG (746-807m)", "beveiliging": "VRG + Blok 13"},
            {"spoor": "Spoor 8", "type": "Omloopspoor (536m)", "beveiliging": "Vrij bij einde VRG"},
            {"spoor": "Wissel 171K", "type": "Site Stukwerkers (sporen 1-2, 640m)", "beveiliging": "Slot 173K-AW172 (sleutel 123) & stuitklamp 173K"},
            {"spoor": "Engelse wissel CBM", "type": "SA CBM Mercatordok (Volvo)", "beveiliging": "Slot 302K-AW106 (sleutel 442) & stuitklamp 302K"}
        ],
        "spooroverzicht": [
            {"spoor": "1-3", "bovenleiding": "Nee", "ltl": "746-780 m", "lol": "746-780 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundel Mercator (VRG)"},
            {"spoor": "4-6", "bovenleiding": "Nee", "ltl": "749-807 m", "lol": "749-807 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundel Mercator (VRG)"},
            {"spoor": "7-8", "bovenleiding": "Nee", "ltl": "536-572 m", "lol": "536-572 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Spoor 8 = omloopspoor"},
            {"spoor": "12", "bovenleiding": "Nee", "ltl": "638 m", "lol": "638 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundel Mercator"}
        ],
        "overwegen_tracé": [
            {"naam": "Private OW VOLVO", "lijn": "SA CBM Mercator", "type": "Private overweg", "beveiliging": "Waakzaamheid bij overschrijding"}
        ]
    },
    "bundel_moervaart_kanaal": {
        "id": "bundel_moervaart_kanaal",
        "zone_id": "gent_zeehaven",
        "naam": "Bundel Moervaart & Kanaal (Rodenhuizedok)",
        "ppgi_referentie": "PPGI_1_FGSP_B_Gent-Zeehaven Rechteroever (Versie 3.0 - 13/12/2026)",
        "ssp_referentie": "SSP Zone Gent (Rodenhuizedok L204)",
        "beseind": False,
        "seinen_info": "Exploitatiewijze 'Eén spoorwegonderneming toegelaten'; groot stopsein R-K.13 in bocht bij buitenrijden.",
        "bovenleiding_info": "Niet geëlektrificeerd (L204 dieseltractie).",
        "tankinstallatie": "Geen (gebruik FGZH Vorming).",
        "parkeergelegenheid": ["Moervaartkaai"],
        "cameras": "Terminalcamera's EVOS / AlcoBioFuel.",
        "schuifrangering": "Handbediende wissels aan beide zijden; loc rondzetten mogelijk. Sterke helling >12 mm/m naar L204!",
        "bundel_sporen": [
            {"spoor": "Bundel Kanaal (sporen 1-4)", "type": "Bedieningssporen EVOS (356-426m)", "beveiliging": "Handwissels, 2 OW'en cat 5"},
            {"spoor": "Bundel Moervaart (sporen 6-8)", "type": "Opstel-/schadewagens (310-335m)", "beveiliging": "CO2-gevarenzone AlcoBioFuel"},
            {"spoor": "Wissel 221K", "type": "SA EVOS", "beveiliging": "Slot 234K-AW221K (sleutel 223) & stuitklamp 234K"}
        ],
        "spooroverzicht": [
            {"spoor": "Kanaal 1", "bovenleiding": "Nee", "ltl": "440 m", "lol": "426 m", "helling": "2 mm/m", "doodspoor": "Nee", "functie": "Voorkeursspoor EVOS"},
            {"spoor": "Kanaal 2", "bovenleiding": "Nee", "ltl": "400 m", "lol": "380 m", "helling": "2 mm/m", "doodspoor": "Nee", "functie": "Uitwijkspoor EVOS"},
            {"spoor": "Kanaal 3-4", "bovenleiding": "Nee", "ltl": "375 m", "lol": "356-357 m", "helling": "2 mm/m", "doodspoor": "Nee", "functie": "Bundel Kanaal"},
            {"spoor": "Moervaart 6-8", "bovenleiding": "Nee", "ltl": "310-335 m", "lol": "310-335 m", "helling": "2 mm/m", "doodspoor": "Ja", "functie": "Opstel / schadewagens"}
        ],
        "overwegen_tracé": [
            {"naam": "2x OW Cat 5 Bundel Kanaal", "lijn": "Rodenhuizedok", "type": "Cat 5", "beveiliging": "Geen wagens op OW achterlaten"},
            {"naam": "2x OW Cat 5 Bundel Moervaart", "lijn": "Rodenhuizedok", "type": "Cat 5", "beveiliging": "BI-Flash / knipperlichten verplicht"}
        ]
    },
    "bundel_kennedy": {
        "id": "bundel_kennedy",
        "zone_id": "gent_zeehaven",
        "naam": "Bundel Kennedy (Gent-Noord)",
        "ppgi_referentie": "PPGI_1_FGSP_B_Gent-Zeehaven Rechteroever (Versie 3.0 - 13/12/2026)",
        "ssp_referentie": "SSP Zone Gent (Gent-Noord L204)",
        "beseind": True,
        "seinen_info": "Beseind door Blok 13 (seinen N-L.13 / S-L.13 naar ArcelorMittal). LET OP: uitzonderlijk rechts geplaatst uitritsein F-L.13!",
        "bovenleiding_info": "Niet geëlektrificeerd (L204 en volledige site Gent-Noord zonder bovenleiding).",
        "tankinstallatie": "Geen (gebruik FGZH Vorming).",
        "parkeergelegenheid": ["John F. Kennedylaan / Gent-Noord"],
        "cameras": "Infrabel & ArcelorMittal cameratoezicht.",
        "schuifrangering": "Rangeersas C-L.13 – PK115L; ArcelorMittal haalt/brengt wagens met eigen locs op Bundel Kennedy.",
        "bundel_sporen": [
            {"spoor": "Sporen 523 t.e.m. 528", "type": "Bundel Kennedy (515-625m)", "beveiliging": "Seinen Blok 13"},
            {"spoor": "Sporen 501 & 502", "type": "Hoofdsporen Gent-Noord (887m)", "beveiliging": "Seinen Blok 13"},
            {"spoor": "Sporen 541 & 542", "type": "Doodsporen (412m / 578m tijdelijk)", "beveiliging": "Stootjuk"},
            {"spoor": "Sporen 531 & 532", "type": "Verbindingssporen SA ArcelorMittal", "beveiliging": "Seinen N-L.13 / S-L.13"}
        ],
        "spooroverzicht": [
            {"spoor": "501-502", "bovenleiding": "Nee", "ltl": "887 m", "lol": "887 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundelsporen Gent-Noord"},
            {"spoor": "523-525", "bovenleiding": "Nee", "ltl": "515-570 m", "lol": "515-570 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundel Kennedy (overgave Arcelor)"},
            {"spoor": "526-528", "bovenleiding": "Nee", "ltl": "595-625 m", "lol": "595-625 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundel Kennedy (overgave Arcelor)"},
            {"spoor": "541", "bovenleiding": "Nee", "ltl": "412 m", "lol": "412 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Doodspoor Gent-Noord"},
            {"spoor": "542", "bovenleiding": "Nee", "ltl": "640 m", "lol": "578 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Tijdelijk ingekort wegens werken t.e.m. feb 2030"}
        ],
        "overwegen_tracé": []
    },
    "merelbeke_centraal": {
        "id": "merelbeke_centraal",
        "zone_id": "oost_vlaanderen_overig",
        "naam": "Merelbeke Bundel Centraal",
        "ppgi_referentie": "PPGI_1_FGSP_E_Gent-Sint-Pieters (Versie 3.0 - 29/11/2026)",
        "ssp_referentie": "SSP Zone Gent (Merelbeke / Melle L50 / L50E)",
        "beseind": True,
        "seinen_info": "Beheerd door Blok 6 Gent-Sint-Pieters; grens met blokpost B-TC (NMBS-Technics) aan seinen N-S.6 en K-T.6.",
        "bovenleiding_info": "Sporen 555-559 onder bovenleiding; bovenleiding op sporen 552-554 verwijderd sinds PPGI v3.0 (29/11/2026).",
        "tankinstallatie": "Tankinstallatie aanwezig op site Merelbeke / TW Melle.",
        "parkeergelegenheid": ["Merelbeke station / PW Melle"],
        "cameras": "Infrabel & NMBS-Technics toezicht.",
        "schuifrangering": "Lijnkennis L50E vereist; schouwingen toegelaten op sporen 552-559.",
        "bundel_sporen": [
            {"spoor": "Bundel Centraal 552-559", "type": "Goederen-/schouwsporen", "beveiliging": "Blok 6 Gent-Sint-Pieters"},
            {"spoor": "Spoor 518 (Melle)", "type": "Aansluiting Melle sporen 4-5", "beveiliging": "Slot TS 518 (sleutel 432)"},
            {"spoor": "Bundels B-TC (MA/MB/GC/GD/GE)", "type": "PW Melle (NMBS-Technics)", "beveiliging": "Koerdienst B-TC (09/241 34 56)"}
        ],
        "spooroverzicht": [
            {"spoor": "552-554", "bovenleiding": "Nee", "ltl": "Variabel", "lol": "Variabel", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundel Centraal (BL verwijderd v3.0)"},
            {"spoor": "555-559", "bovenleiding": "Ja", "ltl": "Variabel", "lol": "Variabel", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundel Centraal"},
            {"spoor": "518 (Melle)", "bovenleiding": "Ja", "ltl": "300 m", "lol": "280 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Aansluiting Melle (Slot TS 518)"}
        ],
        "overwegen_tracé": []
    },
    "denderleeuw_bundel_n": {
        "id": "denderleeuw_bundel_n",
        "zone_id": "oost_vlaanderen_overig",
        "naam": "Denderleeuw Bundel N",
        "ppgi_referentie": "PPGI_1_FGSP_F_Denderleeuw (Versie 3.0 - 13/12/2026)",
        "ssp_referentie": "SSP Zone Gent (Denderleeuw / Aalst / Ninove)",
        "beseind": True,
        "seinen_info": "Beheerd door Blok 2 Denderleeuw (Seinzaal Gent).",
        "bovenleiding_info": "Geëlektrificeerd L50 / L90; private aansluitingen Remitrans & Tereos zonder bovenleiding.",
        "tankinstallatie": "Geen.",
        "parkeergelegenheid": ["Station Denderleeuw / Aalst-Oost"],
        "cameras": "Infrabel toezicht.",
        "schuifrangering": "Bundel N (Siemensslot sleutel 344 / 232); bediening Aalst-Oost (Tereos) & Ninove (Remitrans).",
        "bundel_sporen": [
            {"spoor": "Bundel N (Denderleeuw)", "type": "Goederen-/uitwijkbundel", "beveiliging": "Blok 2 & Siemensslot"},
            {"spoor": "Aalst-Oost (183-186 & 5-13)", "type": "Dienstvoorziening / SA Tereos", "beveiliging": "Sloten 183, 184 & 185 (binnen 2 min)"},
            {"spoor": "Ninove spoor 512 (via 503)", "type": "SA Remitrans (L90)", "beveiliging": "Seinen G-O.2 & F-O.2"}
        ],
        "spooroverzicht": [
            {"spoor": "Bundel N", "bovenleiding": "Ja", "ltl": "Variabel", "lol": "Variabel", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Vormingsbundel Denderleeuw"},
            {"spoor": "Aalst-Oost 183-184", "bovenleiding": "Nee", "ltl": "Variabel", "lol": "Variabel", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Overgave Tereos (Sloten 183/184)"},
            {"spoor": "Ninove 512", "bovenleiding": "Nee", "ltl": "Variabel", "lol": "Variabel", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "SA Remitrans (L90)"}
        ],
        "overwegen_tracé": [
            {"naam": "Dienstovergang 20 (Cat 4)", "lijn": "Bundel N", "type": "Dienstovergang", "beveiliging": "Strikte voorzichtigheid"}
        ]
    },
    "dendermonde_bundels": {
        "id": "dendermonde_bundels",
        "zone_id": "oost_vlaanderen_overig",
        "naam": "Dendermonde / Lokeren / Sint-Niklaas",
        "ppgi_referentie": "PPGI_1_FGSP_D_Dendermonde (Versie 2.0 - 31/10/2026)",
        "ssp_referentie": "SSP Zone Gent (L53 / L57 / L59)",
        "beseind": True,
        "seinen_info": "Beheerd door Blok 19 Dendermonde (Seinzaal Gent).",
        "bovenleiding_info": "Geëlektrificeerd L53 / L57 / L59.",
        "tankinstallatie": "Geen.",
        "parkeergelegenheid": ["Stations Dendermonde, Lokeren & Sint-Niklaas"],
        "cameras": "Infrabel toezicht.",
        "schuifrangering": "Bundels G/S/U/M Dendermonde (laden/lossen op doodspoor 114), Lokeren-Oost (333), Sint-Niklaas Oost (504-514).",
        "bundel_sporen": [
            {"spoor": "Dendermonde G/S/U/M (100-124)", "type": "Bundelsporen", "beveiliging": "Blok 19"},
            {"spoor": "Lokeren-Oost (333)", "type": "Bundelspoor", "beveiliging": "Blok 19"},
            {"spoor": "Sint-Niklaas Oost (504-514)", "type": "Goederenbundel", "beveiliging": "Blok 19 (POC Weegbrug Belsele L59)"}
        ],
        "spooroverzicht": [
            {"spoor": "Dendermonde 100-124", "bovenleiding": "Ja", "ltl": "Variabel", "lol": "Variabel", "helling": "0-1 mm/m (vlak)", "doodspoor": "Deels", "functie": "Bundels G/S/U/M (114 laden/lossen)"},
            {"spoor": "Sint-Niklaas Oost 504-514", "bovenleiding": "Ja", "ltl": "Variabel", "lol": "Variabel", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Goederenbundel Waasland"}
        ],
        "overwegen_tracé": []
    },
    "oudenaarde_bundel_l": {
        "id": "oudenaarde_bundel_l",
        "zone_id": "oost_vlaanderen_overig",
        "naam": "Oudenaarde Bundel L",
        "ppgi_referentie": "PPGI_1_FGSP_F_Denderleeuw (Versie 3.0 - 13/12/2026)",
        "ssp_referentie": "SSP Zone Gent (Oudenaarde L86 / L89)",
        "beseind": True,
        "seinen_info": "Beheerd door Blok 2 (Permanentie Kortrijk voor Anzegem/Oudenaarde/Ronse/Zingem).",
        "bovenleiding_info": "Sporen 766-769 en 781 onder bovenleiding; 783 zonder bovenleiding. Externe bron 400V aanwezig.",
        "tankinstallatie": "Geen.",
        "parkeergelegenheid": ["Station Oudenaarde"],
        "cameras": "Infrabel toezicht.",
        "schuifrangering": "LET OP: Spoor 781 heeft een sterke helling van 14,7 mm/m!",
        "bundel_sporen": [
            {"spoor": "Sporen 766 t.e.m. 769", "type": "Bundelsporen (299-376m)", "beveiliging": "Blok 2"},
            {"spoor": "Spoor 781 & 783", "type": "Doodsporen (253m / 221m)", "beveiliging": "Spoor 781 helling 14,7 mm/m"}
        ],
        "spooroverzicht": [
            {"spoor": "766-769", "bovenleiding": "Ja", "ltl": "299-376 m", "lol": "299-376 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "functie": "Bundel L kant Kortrijk"},
            {"spoor": "781", "bovenleiding": "Ja", "ltl": "253 m", "lol": "253 m", "helling": "14,7 mm/m", "doodspoor": "Ja", "functie": "Doodspoor (STERKE HELLING!)"},
            {"spoor": "783", "bovenleiding": "Nee", "ltl": "221 m", "lol": "221 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "functie": "Doodspoor zonder BL"}
        ],
        "overwegen_tracé": []
    }
}

# Detailed terminal definitions
LEVEL_5_DETAILED_TERMINALS = {
    "cro_brit": {
        "id": "cro_brit",
        "moederbundel_id": "ramskapelle",
        "naam": "C.RO Brittaniadok (SEA-RO)",
        "klant": "C.RO Ports Zeebrugge / SEA-RO",
        "documentcode": "DB Cargo/België/Bedieningsinstructie CRO Brittaniadok Ramskapelle",
        "huidige_versie": "2.2",
        "versie_datum": "08-05-2026",
        "vorige_versies": [
            {"versie": "2.0", "datum": "19-05-2021", "wijziging": "Eerste publicatie van het document conform uniforme lay-out."},
            {"versie": "2.1", "datum": "31-01-2022", "wijziging": "Wijzigen werkwijze poortbediening en aanpassen nieuwe lay-out."},
            {"versie": "2.2", "datum": "08-05-2026", "wijziging": "Inhoudelijke aanpassing na RI&E punten 4.2.2.4 en 7.3.3. Toevoeging: Punt 3 Wat te doen bij calamiteiten."}
        ],
        "auteurs": "Krist Verstraete; Maikel Vanzieleghem / Bart Vercaempst",
        "bron_referentie": "PP-321-Brugge (Zeebrugge Zuidelijk Insteekdok, Versie 37.0) & SSP Zone Brugge",
        "adres": "Gustave Van Nieuwenhuysestraat, Zeebrugge (Kaai 500-reeks)",
        "bereikbaarheid": {
            "trein": "Bereikbaar via L202B, Bundel Ramskapelle, spoor 872",
            "auto": "Gustave Van Nieuwenhuysestraat, Zeebrugge (parkeren aan Ramskapelle of kade)"
        },
        "contacten_klant": [
            {"dienst": "CRO Security / Poort 24/7", "rol": "Poortbediening & Nood sweep", "telefoon": "+32 50 55 78 35"},
            {"dienst": "CRO Kaaiverantwoordelijke", "rol": "Operationeel toezicht", "telefoon": "+32 50 55 78 11"}
        ],
        "infrastructuur": {
            "toegangsspoor": "Spoor 872 via wissel 321 vanaf L202B",
            "terminal_sporen": "Sporen 1 & 2 op kaai Brittaniadok",
            "beveiliging_infrabel": "Stuitklamp 321 met Siemensslot 321FR (Siemenskast nabij OW 17 afgesloten met Wilka G*) + Ontspoortong 10R bij sein ND-R.7",
            "laadkade": "Automotive Ro-Ro kade SEA-RO",
            "richting_lading": "Auto's op treinen moeten volgens order van dispatcher staan (standaard: autolichten kant kust bij plaatsing)."
        },
        "specifieke_risicos": [
            "Bovenleidingsgrens: Spoor 844 L202B is slechts deels geëlektrificeerd. Let op uitschakelbord.",
            "Overweg 17 (Sas): Manueel te bedienen overweg nabij de poort. Steeds stoppen voor bord 'STOP'.",
            "Stuitklamp: Stuitklamp 321 ligt tussen OW 17 en de poort. Vergewis je dat deze ontgrendeld en opengelegd is vóór binnenrijden.",
            "Poortalarm: Poort sluit automatisch na doorgang met voorafgaande zoemer (ongeveer 10 seconden)."
        ],
        "bedieningstijden": "24/7, niet gespecificeerd, op verzoek van de klant.",
        "procedures": {
            "procedure_1_toegang": [
                {"stap": 1, "titel": "Rit aanvragen", "beschrijving": "De bediende DB vraagt bij Infrabel Blok 7 toelating voor een rit van bundel Ramskapelle naar SA C-RO (spoor 872)."},
                {"stap": 2, "titel": "Stilstand voor STOP", "beschrijving": "De beweging rijdt via L202B en stopt vóór het bord 'STOP' opwaarts van overweg 17."},
                {"stap": 3, "titel": "Siemensslot & Stuitklamp", "beschrijving": "Bediende DB begeeft zich naar de slotkast (50m verder), vraagt slot 321FR via de telefoondoorgave aan Blok 7, neemt sleutel 321 uit het Siemensslot en legt stuitklamp 321 open."},
                {"stap": 4, "titel": "Overweg 17 bedienen", "beschrijving": "Bediende activeert manueel overweg 17 via de sleutelkast."},
                {"stap": 5, "titel": "Poort openen", "beschrijving": "Bediende neemt telefonisch contact op met CRO Security (+32 50 55 78 35) om de spoorpoort te openen."},
                {"stap": 6, "titel": "Binnenrijden & Beveiligen", "beschrijving": "Beweging rijdt de terminal binnen. Na binnenkomst stuitklamp 321 terug dichtleggen en vergrendelen. Sleutel 321 terug in het Siemensslot steken en naar rechts draaien om te vergrendelen. Overweg manueel deactiveren. Poort sluit met geluidssignaal."}
            ],
            "procedure_2_rangering_spoor_872": [
                {"stap": 1, "titel": "Toelating & Poort", "beschrijving": "Voor rangeringen van SA C-RO tot op spoor 872 laat de bediende de poort openen door CRO Security."},
                {"stap": 2, "titel": "Slot aanvragen Blok 7", "beschrijving": "Meld je via de slottelefoon aan bij Blok 7 en vraag slot 321FR om rangeringen uit te voeren tussen de terminal en spoor 872. OPGELET: Tijdens rangeringen zijn ritten naar Ramskapelle verboden!"},
                {"stap": 3, "titel": "OW 17 & Stuitklamp", "beschrijving": "Activeer OW 17 en leg stuitklamp 321 open met sleutel 321."},
                {"stap": 4, "titel": "Rangering uitvoeren", "beschrijving": "Voer de rangering uit. Beëindig de rangering ALTIJD op de spooraansluiting C-RO, nooit op spoor 872."},
                {"stap": 5, "titel": "Vergrendeling herstellen", "beschrijving": "Sluit de stuitklamp, vergrendel sleutel 321 in het Siemensslot (naar rechts draaien) en geef slot 321FR terug aan Blok 7."}
            ],
            "procedure_3_verlaten": [
                {"stap": 1, "titel": "Poort laten openen", "beschrijving": "Bediende DB laat de spoorpoort openen door de security van CRO."},
                {"stap": 2, "titel": "Stuitklamp openleggen", "beschrijving": "Vraag slot 321FR bij Blok 7, neem sleutel 321 en leg de stuitklamp open. Activeer OW 17."},
                {"stap": 3, "titel": "Buitenrijden & Hervergrendelen", "beschrijving": "De beweging rijdt de aansluiting buiten. Sluit stuitklamp 321, steek sleutel 321 terug in Siemensslot en draai naar rechts. Deactiveer OW 17."},
                {"stap": 4, "titel": "Aanmelden aan sein ND-R.7", "beschrijving": "Bediende meldt de trein aan bij Blok 7 aan groot stopsein ND-R.7 voor de terugrit naar bundel Ramskapelle."}
            ]
        }
    },
    "wal_can": {
        "id": "wal_can",
        "moederbundel_id": "ramskapelle",
        "naam": "Wallenius Canadakaai (CAST)",
        "klant": "Wallenius Wilhelmsen Solutions / CAST",
        "documentcode": "DB Cargo/België/Cast (Canadakaai/Wallenius)",
        "huidige_versie": "2.2",
        "versie_datum": "05-03-2025",
        "vorige_versies": [
            {"versie": "1.0", "datum": "28-10-2021", "wijziging": "Eerste publicatie van het document."},
            {"versie": "1.1", "datum": "29-10-2021", "wijziging": "Redactionele aanpassingen."},
            {"versie": "2.0", "datum": "01-10-2022", "wijziging": "Plaatsen elektrische stuitklamp bundel Cast."},
            {"versie": "2.1", "datum": "06-09-2023", "wijziging": "Aanpassen spoorbezetting en contactgegevens."},
            {"versie": "2.2", "datum": "05-03-2025", "wijziging": "Update veiligheidsmaatregelen en poortprocedure Canadakaai."}
        ],
        "auteurs": "Bart VERCAEMPST Teamleader DBC.BE",
        "bron_referentie": "PP-321-Brugge (Zeebrugge Zuidelijk Insteekdok) & SSP Zone Brugge",
        "adres": "Canadakaai, Zeebrugge (Kaai 100-reeks)",
        "bereikbaarheid": {
            "trein": "Bereikbaar via L202B, Bundel Ramskapelle, spoor 843",
            "auto": "Canadakaai, Zeebrugge"
        },
        "contacten_klant": [
            {"dienst": "Wallenius Dispatch / Terminal", "rol": "Kaaiplanning", "telefoon": "+32 50 54 22 11"},
            {"dienst": "Wallenius Security", "rol": "Poort & Bewaking", "telefoon": "+32 50 54 22 22"}
        ],
        "infrastructuur": {
            "toegangsspoor": "Spoor 843 (Bundel Cast)",
            "terminal_sporen": "Sporen 1 t.e.m. 4",
            "beveiliging_infrabel": "Stuitklamp spoor 843",
            "laadkade": "Automotive terminal Wallenius",
            "richting_lading": "Auto's conform opgave van dispatcher."
        },
        "specifieke_risicos": [
            "Aanrijden poort Canadakaai: Poort moet visueel gecontroleerd worden op volledige opening.",
            "Gevaar ontsporing einde bediening op kop van de bundel.",
            "Autoverkeer tussen sporen 2 & 3: Veelvuldige verplaatsing van auto's over de sporen door kade-arbeiders."
        ],
        "bedieningstijden": "24/7 op aanvraag van klant.",
        "procedures": {
            "procedure_1_toegang": [
                {"stap": 1, "titel": "Rit aanvragen", "beschrijving": "Rit aanvragen bij Blok 7 van Ramskapelle naar spoor 843."},
                {"stap": 2, "titel": "Stuitklamp & Poort", "beschrijving": "Stuitklamp ontgrendelen en poort openen in samenspraak met Wallenius security."},
                {"stap": 3, "titel": "Plaatsen wagens", "beschrijving": "Wagens plaatsen op aangewezen spoor (1 t.e.m. 4), ontkoppelen en immobiliseren."}
            ]
        }
    },
    "dartline": {
        "id": "dartline",
        "moederbundel_id": "voorhaven_west",
        "naam": "Herstelspoor Dartline",
        "klant": "CLDN / Dartline Herstelsporen",
        "documentcode": "DB Cargo/België/Bedieningsinstructie Herstelsporen Dartline v1.1",
        "huidige_versie": "1.1",
        "versie_datum": "14-04-2026",
        "vorige_versies": [
            {"versie": "1.0", "datum": "20-01-2020", "wijziging": "Aanmaak bedieningsinstructie."},
            {"versie": "1.1", "datum": "14-04-2026", "wijziging": "Nieuwe opmaak + volledige herinventarisering van de risico's."}
        ],
        "auteurs": "Stephane VERSCHUEREN; Bart VERCAEMPST; Maikel VANZIELEGHEM",
        "bron_referentie": "Plaatselijk Protocol 311 - Deel 1 - Zeebrugge (NID)",
        "adres": "Kielbankstraat / Kustlaan, Zeebrugge",
        "bereikbaarheid": {
            "trein": "Bereikbaar via L202, Bundel Voorhaven-West",
            "auto": "Kielbankstraat, Zeebrugge"
        },
        "contacten_klant": [
            {"dienst": "CLDN Werkplaats / Dartline", "rol": "Herstelspoor Verantwoordelijke", "telefoon": "+32 50 55 92 11"}
        ],
        "infrastructuur": {
            "toegangsspoor": "Spoor Voorhaven-West",
            "terminal_sporen": "Herstelsporen 1 & 2",
            "beveiliging_infrabel": "Handwissels en stopblokken",
            "laadkade": "Wagonherstelplaats met mobiele hefvijzels",
            "richting_lading": "NVT (Wagonherstellingen)"
        },
        "specifieke_risicos": [
            "Einde van het spoor: Let op stootblokken.",
            "Overweg 3de categorie: Verplicht beveiligen.",
            "Mobiele hefvijzels: Vergewis je van vrije doorgang en profielruimte.",
            "Mogelijke aanwezigheid van transmigranten rond de werkplaats."
        ],
        "bedieningstijden": "Dagdienst / op afroep.",
        "procedures": {
            "procedure_1_toegang": [
                {"stap": 1, "titel": "Toegang & Vrijgave", "beschrijving": "Afstemmen met werkleider Dartline en spoorprofiel controleren."},
                {"stap": 2, "titel": "Plaatsen defecte wagens", "beschrijving": "Wagens voorzichtig opduwen, klemmen plaatsen en ontkoppelen."}
            ]
        }
    },
    "nid_ico": {
        "id": "nid_ico",
        "moederbundel_id": "nid",
        "naam": "NID ICO Northern Inlet Terminal",
        "klant": "International Car Operators (ICO)",
        "documentcode": "DB Cargo/België/Bedieningsinstructie Zeebrugge NID ICO Northern Inlet Terminal V2.0",
        "huidige_versie": "2.0",
        "versie_datum": "19-02-2026",
        "vorige_versies": [
            {"versie": "1.0", "datum": "12-04-2021", "wijziging": "Aanmaak bedieningsinstructie."},
            {"versie": "2.0", "datum": "19-02-2026", "wijziging": "Aanpassing 5.4.1 t.e.m. 5.4.3 op basis van wijzigingen PPGI v29.0."}
        ],
        "auteurs": "Bart VERCAEMPST Teamleader DBC.BE",
        "bron_referentie": "PP-311-Brugge (Actiezone Zeebrugge NID)",
        "adres": "Westeroever / NID, Zeebrugge",
        "bereikbaarheid": {
            "trein": "Bereikbaar vanaf Bundel Zwankendamme via spoor 382 naar Bundel NID",
            "auto": "Kaai 100-reeks, Zeebrugge"
        },
        "contacten_klant": [
            {"dienst": "ICO Dispatch NID", "rol": "Kaaiplanning", "telefoon": "+32 50 54 39 11"},
            {"dienst": "ICO Security Poort NID", "rol": "Toegangscontrole", "telefoon": "+32 50 54 39 20"}
        ],
        "infrastructuur": {
            "toegangsspoor": "Spoor 382 vanaf Zwankendamme",
            "terminal_sporen": "Sporen 4 & 5 (lengte 507m en 540m) of 11 & 12",
            "beveiliging_infrabel": "Ontspoortong en beweegbare brug",
            "laadkade": "Automotive Terminal Westeroever",
            "richting_lading": "Autolichten dienen kant KUST te staan bij vertrek vanuit Zwankendamme!"
        },
        "specifieke_risicos": [
            "Druk bereden overweg NID.",
            "Ontspoortong en beweegbare brug.",
            "Vertrek ALTIJD vanuit bundel Zwankendamme, NOOIT vanuit de vorming!"
        ],
        "bedieningstijden": "24/7 volgens dispatcher planning.",
        "procedures": {
            "procedure_1_toegang": [
                {"stap": 1, "titel": "Vertrek Zwankendamme", "beschrijving": "Elke beweging voor NID vertrekt vanuit bundel Zwankendamme. Autolichten controleren: moeten kant KUST staan."},
                {"stap": 2, "titel": "Spoorverificatie", "beschrijving": "Vergewis je op welke sporen de trein geplaatst moet worden (sporen 4&5 of 11&12)."},
                {"stap": 3, "titel": "Beweegbare brug & Ontspoortong", "beschrijving": "Controleer de seinstand en brugvergrendeling alvorens op te rijden."}
            ]
        }
    },
    # --- OOST-VLAANDEREN GEDETAILLEERDE BI's (UIT ZONE GENT RECENTSTE VERSIES) ---
    "arcelor_gent": {
        "id": "arcelor_gent",
        "moederbundel_id": "bundel_kennedy",
        "naam": "ArcelorMittal Gent Noord",
        "klant": "ArcelorMittal Belgium (Gent Noord)",
        "documentcode": "DB Cargo/België/Bedieningsinstructie Arcelor Mittal Gent Noord v3.0",
        "huidige_versie": "3.0",
        "versie_datum": "25-11-2025",
        "vorige_versies": [
            {"versie": "1.0", "datum": "15-10-2020", "wijziging": "Aanmaak bedieningsinstructie."},
            {"versie": "2.0", "datum": "17-09-2025", "wijziging": "Aanpassing spoorlengtes, naamswijzigingen IB, toevoeging spoor 115, digitale goedkeuring."},
            {"versie": "3.0", "datum": "25-11-2025", "wijziging": "Tijdelijke aanpassing spoorlengte spoor 542 (590m / 578m PPGI) wegens infrastructuurwerken t.e.m. februari 2030."}
        ],
        "auteurs": "Stephane Verschueren",
        "bron_referentie": "PPGI_1_FGSP_B_Gent-Zeehaven Rechteroever (v3.0 - 13/12/2026) & BI ArcelorMittal Gent Noord v3.0",
        "adres": "John F. Kennedylaan 51, 9042 Gent (Gent-Noord)",
        "bereikbaarheid": {
            "trein": "Bereikbaar via L204 vanuit Gent-Zeehaven Vorming tot Bundel Kennedy (Gent-Noord)",
            "auto": "John F. Kennedylaan (R4 Oost), 9042 Gent"
        },
        "contacten_klant": [
            {"dienst": "ArcelorMittal Dispatching", "rol": "Operationele coördinatie & afhaling wagens", "telefoon": "+32 9 347 32 96"}
        ],
        "infrastructuur": {
            "toegangsspoor": "L204 (niet geëlektrificeerd) -> Bundel Kennedy (sporen 523-528) -> SA via sporen 531 & 532",
            "terminal_sporen": "Bundel Kennedy sporen 523-528 (515-625m), 501-502 (887m), doodsporen 541 (412m) & 542 (578m tijdelijk)",
            "beveiliging_infrabel": "Beseind door Blok 13 (seinen N-L.13 / S-L.13); rangeersas C-L.13 – PK115L",
            "laadkade": "Overgavebundel Kennedy; ArcelorMittal haalt/brengt wagens met 2 eigen locomotieven",
            "richting_lading": "Treinen aangebracht in Bundel Kennedy immobiliseren aan 2% kant spoorpoort ArcelorMittal; buitengezette treinen zijn geïmmobiliseerd kant Gent-Zeehaven (met TOD Lineas)."
        },
        "specifieke_risicos": [
            "Uitzonderlijk rechts geplaatst sein: Het gemeenschappelijk uitritsein F-L.13 staat rechts van het spoor — verhoogde waakzaamheid!",
            "Geen bovenleiding: De volledige L204 en site Gent-Noord zijn niet geëlektrificeerd.",
            "Tijdelijke inkorting spoor 542: Operationele lengte tijdelijk beperkt (578m PPGI / 590m BI) wegens werken t.e.m. februari 2030.",
            "PBM verplicht: Helm, handschoenen, gele fluo kledij, gehoorbescherming, veiligheidsschoenen en veiligheidsbril."
        ],
        "bedieningstijden": "24/7 plaatsen en uithalen mits samenspraak NOC.",
        "procedures": {
            "procedure_1_toegang": [
                {"stap": 1, "titel": "Aanrijden via L204", "beschrijving": "Rijd via L204 (dieseltractie) vanuit Gent-Zeehaven Vorming naar Gent-Noord / Bundel Kennedy onder leiding van Blok 13."},
                {"stap": 2, "titel": "Plaatsen op Bundel Kennedy", "beschrijving": "Plaats de wagens op het toegewezen spoor (523 t.e.m. 528) van Bundel Kennedy."},
                {"stap": 3, "titel": "Immobilisatie & Melding", "beschrijving": "Immobiliseer het konvooi aan 2% aan de kant van de spoorpoort van ArcelorMittal en meld klaar aan ArcelorMittal Dispatching (+32 9 347 32 96) en Blok 13."}
            ],
            "procedure_3_verlaten": [
                {"stap": 1, "titel": "Controle TOD & Schouwing", "beschrijving": "Controleer de buitengezette wagens (geïmmobiliseerd kant Gent-Zeehaven met TOD Lineas), koppel, schouw en voer remproef uit."},
                {"stap": 2, "titel": "Vertrek aanmelden (let op sein F-L.13!)", "beschrijving": "Meld vertrekkensklaar aan Blok 13 (+32 9 241 32 54 / SC +32 9 241 32 52) en respecteer het uitzonderlijk rechts geplaatste gemeenschappelijk uitritsein F-L.13."}
            ]
        }
    },
    "evos_gent": {
        "id": "evos_gent",
        "moederbundel_id": "bundel_moervaart_kanaal",
        "naam": "EVOS Gent (ex Oiltanking)",
        "klant": "EVOS Gent (voormalig Ghent Oiltanking)",
        "documentcode": "DB Cargo/België/Bedieningsinstructie Evos (ex Ghent Oiltanking) terminal v1.3",
        "huidige_versie": "1.3",
        "versie_datum": "26-06-2025",
        "vorige_versies": [
            {"versie": "1.0", "datum": "25-03-2019", "wijziging": "Aanmaken bedieningsinstructie Ghent Oiltanking."},
            {"versie": "1.2", "datum": "07-07-2022", "wijziging": "Wijziging benaming bundel Kanaal naar Moervaart."},
            {"versie": "1.3", "datum": "26-06-2025", "wijziging": "Naamsverandering Oiltanking naar EVOS; toevoeging CO2-risico AlcoBioFuel, valgevaar, windrichting zonder windsock, immobilisatie & rangeringen Moervaart."}
        ],
        "auteurs": "Stephane Verschueren, Teamleader",
        "bron_referentie": "PPGI_1_FGSP_B_Gent-Zeehaven Rechteroever (v3.0 - 13/12/2026) & BI EVOS v1.3",
        "adres": "Moervaartkaai 12, 9042 Gent (Rodenhuizedok)",
        "bereikbaarheid": {
            "trein": "Getrokken beweging via L204 vanuit Gent-Zeehaven naar Rodenhuizedok (Bundel Kanaal / Moervaart)",
            "auto": "John F. Kennedylaan / Moervaartkaai, 9042 Gent"
        },
        "contacten_klant": [
            {"dienst": "Controlekamer EVOS Gent", "rol": "Aanmelding plaatsen & uithalen", "telefoon": "+32 9 342 27 34"}
        ],
        "infrastructuur": {
            "toegangsspoor": "L204 -> Rodenhuizedok -> Bundel Kanaal (wissel 221K naar SA EVOS)",
            "terminal_sporen": "Bundel Kanaal sporen 1 (426m), 2 (380m), 3 (357m), 4 (356m); Bundel Moervaart sporen 6-8 (schadewagens)",
            "beveiliging_infrabel": "Siemensslot 234K-AW221K (sleutel 223) & stuitklamp 234K; handwissels aan beide zijden; groot stopsein R-K.13 in bocht",
            "laadkade": "Tankwagen laad- en losinstallatie EVOS (algemeen rookverbod)",
            "richting_lading": "Altijd plaatsen op spoor 1 (indien bezet: spoor 2). Geen wagens op de 2 OW'en cat 5 achterlaten; splitsen indien te lang."
        },
        "specifieke_risicos": [
            "Sterke helling (>12 mm/m): Sterke daling naar Bundel Kanaal en sterke klim bij vertrek naar L204 — pas snelheid tijdig aan (vettige sporen, verminderde adhesie)!",
            "CO2-gevaar (AlcoBioFuel, UN 1013): Bij zwaailicht (1% CO2) of sirene (2% CO2) de gevarenzone onmiddellijk tegen de windrichting in verlaten (geen windsock aanwezig — vooraf windrichting bepalen!).",
            "Overwegen cat 5: 2 OW'en cat 5 in Bundel Kanaal en 2 OW'en cat 5 in Bundel Moervaart (BI-Flash / knipperlichten gebruiken).",
            "Groot stopsein R-K.13 in bocht: Pas laat zichtbaar bij buitenrijden; uiterst links aanhouden voor toegang L204.",
            "Valgevaar & Rookverbod: Losliggende leidingen nabij het spoor in de laad-/losinstallatie; algemeen rookverbod."
        ],
        "bedieningstijden": "24/7 plaatsen en uithalen mits samenspraak EVOS controlekamer.",
        "procedures": {
            "procedure_1_toegang": [
                {"stap": 1, "titel": "Vooraanmelding EVOS & Blok 13", "beschrijving": "Bel vóór vertrek uit FGZH naar Controlekamer EVOS (+32 9 342 27 34) met treinnummer en aantal wagens. Meld klaar bij Blok 13 (+32 9 241 32 54). Rijpad vereist."},
                {"stap": 2, "titel": "Afdaling naar Bundel Kanaal", "beschrijving": "Rijd getrokken via L204 naar Rodenhuizedok. Anticipeer op de sterke daling (>12 mm/m) en mogelijk vettige sporen."},
                {"stap": 3, "titel": "Plaatsen & Immobilisatie (2‰)", "beschrijving": "Plaats op spoor 1 (of spoor 2 indien bezet). Laat nooit wagens achter op de 2 OW'en cat 5 (splits indien nodig). Immobiliseer met schroefremmen/rolstoppers op min. 2‰. Loc rondzetten in de bundel."}
            ],
            "procedure_3_verlaten": [
                {"stap": 1, "titel": "Melding EVOS & Blok 13", "beschrijving": "Meld vertrek (losse loc of trein) aan Controlekamer EVOS (+32 9 342 27 34) en Blok 13 (+32 9 241 32 54)."},
                {"stap": 2, "titel": "Buitenrijden & Sein R-K.13", "beschrijving": "Houd uiterst links aan richting L204 (3 rechtse sporen = Moervaart). Let op het laat zichtbare stopsein R-K.13 in de bocht en de sterke klim (>12 mm/m)."}
            ]
        }
    },
    "cbm_sifferdok": {
        "id": "cbm_sifferdok",
        "moederbundel_id": "sifferdok",
        "naam": "CBM Terminal Sifferdok / Middendok",
        "klant": "CBM Terminal (Sifferdok / Middendok)",
        "documentcode": "DB Cargo/België/Bedieningsinstructie CBM Sifferdok Gent",
        "huidige_versie": "2.0 (08/06/2026)",
        "versie_datum": "08-06-2026",
        "vorige_versies": [
            {"versie": "1.0", "datum": "26-03-2025", "wijziging": "Eerste versie Gent Zeehaven - Middendok / Sifferdok CBM."},
            {"versie": "2.0", "datum": "08-06-2026", "wijziging": "Laatste versie CBM Sifferdok Gent (Bundel Linkeroever, AP/BP, metaalscrap, ontsnappingsroute)."}
        ],
        "auteurs": "Morad Taie; Maikel Vanzieleghem",
        "bron_referentie": "PPGI_1_FGSP_B_Gent-Zeehaven Rechteroever (v3.0 - 13/12/2026) & BI CBM Sifferdok (08/06/2026)",
        "adres": "Port Arthurlaan / Sifferdok-Middendok, 9000 Gent",
        "bereikbaarheid": {
            "trein": "Opgeduwde beweging vanuit Gent-Zeehaven via L204 naar Bundel Linkeroever (Sifferdok)",
            "auto": "Port Arthurlaan / John F. Kennedylaan, 9000 Gent"
        },
        "contacten_klant": [
            {"dienst": "CBM Terminal Kaaiverantwoordelijke", "rol": "Kaanvrijgave & kraanstilstand", "telefoon": "Ter plaatse / via NOC (+32 3 545 02 31)"}
        ],
        "infrastructuur": {
            "toegangsspoor": "L204 -> Bundel Linkeroever (spoor 360, 395m) & SA CBM-Middendok (wissel 279G)",
            "terminal_sporen": "Bundel Linkeroever (bestraat kaaispoor met fluo markering op beton; handwissel permanent links geleidend)",
            "beveiliging_infrabel": "OW cat 2 met AP/BP-seinen (bij niet-openen: procedure E-flare / SF05); één SO toegelaten op Sifferdok-LO",
            "laadkade": "Metaalscrap laad- en loskade met grote beweegbare havenkraan",
            "richting_lading": "Trein volledig binnenplaatsen tot voorbij de fluo markering op het beton. Immobilisatie 2% enkel indien expliciet gevraagd door terminal."
        },
        "specifieke_risicos": [
            "Metaalscrap op sporen: Ontsporingsgevaar op de bestrate kaaisporen — ga het spoor bij voorkeur eerst te voet af vóór binnenrijden!",
            "Beweegbare havenkraan: Verifieer vooraf dat de havenkraan stilstaat en het profiel vrij is.",
            "OW cat 2 met AP/BP-seinen: Druk havenverkeer — begeleid de beweging te voet met BI-Flash lampen; bij storing AP/BP geldt procedure E-flare / SF05.",
            "Maximumsnelheid: Max 5 km/u op de volledige site (zowel getrokken als opgeduwd).",
            "Geen ontsnappingsroute: Bij calamiteiten de site verlaten door het spoor te volgen richting L204."
        ],
        "bedieningstijden": "24/7 op vraag van de klant (Certificaat CBM terminal in RailCube vereist).",
        "procedures": {
            "procedure_1_toegang": [
                {"stap": 1, "titel": "Opduwbeweging vanaf FGZH", "beschrijving": "Rijd in opgeduwde beweging vanuit Gent-Zeehaven via L204 richting Bundel Linkeroever (Blok 13 TC +32 9 241 32 54)."},
                {"stap": 2, "titel": "OW cat 2 & AP/BP-seinen", "beschrijving": "Begeleid de beweging te voet over de OW cat 2 met BI-Flash. Komen de AP/BP-seinen niet open, pas dan procedure E-flare / SF05 toe."},
                {"stap": 3, "titel": "Spoorinspectie & Plaatsen (max 5 km/u)", "beschrijving": "Controleer het bestrate kaaispoor op metaalscrap en verifieer dat de havenkraan stilstaat. Plaats volledig binnen tot voorbij de fluo markering op het beton."}
            ],
            "procedure_3_verlaten": [
                {"stap": 1, "titel": "Koppelen & Controle", "beschrijving": "Koppel, schouw en voer remproef uit. Controleer vrij profiel langs kade en kraan."},
                {"stap": 2, "titel": "Terugrit naar FGZH", "beschrijving": "Begeleid over OW cat 2 (BI-Flash) en meld vertrek aan Blok 13 richting Gent-Zeehaven."}
            ]
        }
    },
    "itg_gent": {
        "id": "itg_gent",
        "moederbundel_id": "bundel_zandeken",
        "naam": "Interface Terminal Gent (ITG)",
        "klant": "Interface Terminal Gent (Kluizendok)",
        "documentcode": "DB Cargo/België/Bedieningsinstructie Interface Terminal Gent v1.0",
        "huidige_versie": "1.0",
        "versie_datum": "30-03-2020",
        "vorige_versies": [
            {"versie": "1.0", "datum": "15-03-2020", "wijziging": "Opmaak bedieningsinstructie Interface Terminal Gent (ingangsdatum 30-03-2020)."}
        ],
        "auteurs": "Stephane Verschueren, Teamleader",
        "bron_referentie": "PPGI_1_FGSP_A_Gent-Zeehaven Linkeroever (v2.0 - 13/12/2026) & BI ITG v1.0",
        "adres": "Kluizendok (L219), 9940 Evergem / Gent-Zeehaven",
        "bereikbaarheid": {
            "trein": "Getrokken via L55 naar Bundel Zandeken (VRG), daarna opgeduwd via L219 naar ITG",
            "auto": "R4 West / Kluizendok, 9940 Evergem"
        },
        "contacten_klant": [
            {"dienst": "Security & Operator ITG", "rol": "Spooraanwijzing & toegang", "telefoon": "+32 9 377 44 10"}
        ],
        "infrastructuur": {
            "toegangsspoor": "Bundel Zandeken (spoor 771/781) -> spoor 791 (L219) -> wissel 701Q (voorheen 371) naar SA ITG",
            "terminal_sporen": "Spoor 1 (waterzijde, voorkeursspoor), spoor 2, spoor 3 (containergebouwzijde) — alle met stootbokken",
            "beveiliging_infrabel": "Gekoppeld slot 433 (slotkast sein G-Q.13) + stuitklamp & wissel 701Q; toegangspoort cijfercode 4260",
            "laadkade": "Intermodale containerterminal Kluizendok",
            "richting_lading": "Plaatsen op spoor 1 (indien bezet: bel +32 9 377 44 10). Indien te lang: splitsen op de overweg achteraan bij de stootbokken. Immobilisatie 2%."
        },
        "specifieke_risicos": [
            "Opduwbeweging over 2 OW'en op L219: Verbod om op de voettrede van het opgedrukte treindeel te staan!",
            "OW 1 (cat 3, AP-BP) dient te worden gesleuteld vóór overschrijding; OW 2 is cat 4; extra OW cat 4 aan begin terminalbundel.",
            "VRG-zone Bundel Zandeken: Strikte VRG-coördinatie verplicht; lijnkennis L55, L58 en L219 op AB vereist.",
            "PBM uitgebreid: Inclusief brandvertragende kledij, helm, veiligheidsbril, gehoorbescherming, handschoenen, fluo kledij & S3-schoenen."
        ],
        "bedieningstijden": "Plaatsen: ma 20:00 t.e.m. vr 22:00. Openingsuren terminal: ma–vr 06:15–21:15, za 08:00–11:15.",
        "procedures": {
            "procedure_1_toegang": [
                {"stap": 1, "titel": "Aankomst Bundel Zandeken (VRG)", "beschrijving": "Rijd getrokken via L55 vanuit FGZH naar Bundel Zandeken (Blok 13 +32 9 241 32 54)."},
                {"stap": 2, "titel": "Sleutel 433 & VRG-toelating L219", "beschrijving": "Vraag slot 433 aan Blok 13 via slotkast bij sein G-Q.13. Vraag VRG-toelating voor rit van spoor 771 naar spoor 791 (L219)."},
                {"stap": 3, "titel": "Opduwen via L219 & OW 1 sleutelen", "beschrijving": "Duw op via L219 (niet op voettrede staan!). Stop vóór OW 1 (cat 3) om te sleutelen."},
                {"stap": 4, "titel": "Wissel 701Q & Plaatsen", "beschrijving": "Open stuitklamp met sleutel 433, leg wissel linksleidend naar ITG (poortcode 4260). Plaats op spoor 1 (of bel +32 9 377 44 10) en immobiliseer aan 2%."}
            ],
            "procedure_3_verlaten": [
                {"stap": 1, "titel": "Koppelen & Vertrek tot sein G-Q.13", "beschrijving": "Koppel, schouw en voer remproef uit. Rijd naar sein G-Q.13 en vraag VRG-toelating van spoor 791 naar spoor 771/781."},
                {"stap": 2, "titel": "Sleutel 433 terugplaatsen & Terugrit", "beschrijving": "Plaats sleutel 433 terug in slotkast zodra L219 vrij is. Maak kop in Zandeken en rijd getrokken naar FGZH (Blok 13 +32 9 241 32 51)."}
            ]
        }
    },
    "douglas_gent": {
        "id": "douglas_gent",
        "moederbundel_id": "bundel_zandeken",
        "naam": "Douglas Terminals (GTS — Kluizendok-Noord)",
        "klant": "Douglas Terminals / Ghent Transport & Storage (GTS)",
        "documentcode": "DB Cargo/België/Bedieningsinstructie Douglas Terminals Kluizendok-Noord v0.9 (Draft)",
        "huidige_versie": "0.9 (Draft)",
        "versie_datum": "16-12-2026",
        "vorige_versies": [
            {"versie": "0.1 (Draft)", "datum": "16-12-2026", "wijziging": "Eerste opzet op basis van PPGI_1_FGSP_A."},
            {"versie": "0.9 (Draft)", "datum": "16-12-2026", "wijziging": "Volledig uitgewerkt met PPGI_1_FGSP_A v2.0 (VRG Kluizendok-Noord, L55L/1 Verb.GTS, Kaaisporen 1 & 2 710m, OW 5P SF05, MOBE E 829, RID/Merl In) en GTS-contactgegevens (+32 9 235 47 50). Enkel terreinverificatie laadsporen/poort bij GTS nog open."}
        ],
        "auteurs": "Bart Vercaempst (Teamleader DBC.BE)",
        "bron_referentie": "PPGI_1_FGSP_A_Gent-Zeehaven Linkeroever (v2.0 - 13/12/2026, blz. 13-16, 28-31, 34, 45, 50-56, 58) & GTS Liquid Bulk",
        "adres": "Christoffel Columbuslaan 35 (Kluizendok-Noord / Verb.GTS), 9042 Gent",
        "bereikbaarheid": {
            "trein": "Getrokken via L58 (Wiedauwkaaispoorbrug) & L55 naar Bundel Zandeken (VRG), daarna via L55L/1 (Verb.GTS) naar Kaaisporen 1 & 2 (Kluizendok-Noord). Volledig zonder bovenleiding (dieseltractie).",
            "auto": "R4 West → Christoffel Columbuslaan 35, 9042 Gent (GPS: 51.16415, 3.76732)"
        },
        "contacten_klant": [
            {"dienst": "Ghent Transport & Storage (GTS) / Douglas Terminals (HQ & Liquid Bulk)", "rol": "Aanmelding, laad-/loscoördinatie & toegang", "telefoon": "+32 9 235 47 50"},
            {"dienst": "Ghent Renewables (buursite Christoffel Columbuslaan 35C)", "rol": "Nood- / buurcontact Kluizendok-Noord", "telefoon": "+32 9 241 50 00"},
            {"dienst": "Controlekamer / Security Douglas Terminals (24/7 rechtstreeks)", "rol": "Poortbediening & lokale vrijgave", "telefoon": "[Ter plaatse verifiëren bij GTS]"}
        ],
        "infrastructuur": {
            "toegangsspoor": "Bundel Zandeken (VRG, sporen 771-781) → L55L/1 (Verb.GTS) → Kaaispoor 1 (Noord, 710 m) & Kaaispoor 2 (Noord, 710 m)",
            "terminal_sporen": "Kaaispoor 1 (Noord): 710 m (vlak, geen BL, geen doodspoor) | Kaaispoor 2 (Noord): 710 m (vlak, geen BL, geen doodspoor) — in bevloering gelegen, publiek toegankelijk. Schouwen toegelaten op alle sporen in Bundel Zandeken én op de kaaisporen.",
            "beveiliging_infrabel": "VRG-zone Site Kluizendok-Noord (Bundel Zandeken + doodsporen 17-18 + kaaisporen Noord); OW 5P (L55*, AP 21.375) altijd met toepassing van SF05. Persoonsbeveiliging (MOBE): beseinde kant via E 829 (Blok 13), niet-beseinde kant via klauwen wissel in afwijkende stand.",
            "laadkade": "Hogedrempel Seveso tankterminal (GTS / Douglas Terminals) — vloeibare bulk: schone petroleumproducten, biobrandstoffen & SAF (ketelwagens).",
            "richting_lading": "Enkel gewone rangering (getrokken/opgeduwd) of rangering zonder locomotief toegelaten (FGSP/A blz. 45). Immobilisatie min. 2% (vlak spoor). [Voorkeursspoor 1/2 & specifieke aardings-/laadarmprocedure te verifiëren bij GTS]."
        },
        "specifieke_risicos": [
            "OW 5P (L55*, AP 21.375 — Kluizendok-Noord): De overschrijding van deze private overweg gebeurt ALTIJD met toepassing van SF05 (PPGI FGSP/A blz. 34)!",
            "Hogedrempel Seveso-site (Douglas Terminals / GTS): Vloeibare brandstoffen, biobrandstoffen en SAF (RID). Strikt rook- en vuurverbod, verplichte brandvertragende/ATEX PBM's (helm, bril, handschoenen, fluo kledij, S3-schoenen, gehoorbescherming), aandacht voor windrichting en noodalarmen. Bij RID-incident: Oranje Telefoon Infrabel +32 2 528 81 50.",
            "VRG-zone Site Kluizendok-Noord: De VRG van Bundel Zandeken is unieke gesprekspartner voor Blok 13 en coördineert alle bewegingen op de kaaisporen Kluizendok-Noord. Rechtstreekse overdracht van VRG tussen twee IG's is VERBODEN (IB neemt VRG steeds terug). Omloopspoor 781 MOET vrij zijn bij einde VRG.",
            "Bevloerde, publiek toegankelijke kaaisporen: Intensief vrachtwagen- en havenverkeer langs de kade en mogelijke vervuiling in groefrails — controleer het vrije profiel vóór binnenrijden (max 5 km/u op kade).",
            "Doodspoor 770 (Bundel Zandeken): Het is VERBODEN wagens of locomotieven op doodspoor 770 te stallen (FGSP/A blz. 29).",
            "RID & Merl In fallback: Indien Merl In faalt, vóór vertrek verplicht een gedetailleerde lijst van gevaarlijke goederen mailen naar areanw.blok19.dendermonde@infrabel.be (FGSP/A blz. 56)."
        ],
        "bedieningstijden": "Op aanvraag / volgens planning NOC (+32 3 545 02 31) en GTS (+32 9 235 47 50). [Exacte 24/7- of venstertijden te bevestigen bij GTS].",
        "procedures": {
            "procedure_1_toegang": [
                {"stap": 1, "titel": "Vooraanmelding (20 min) & Rit via L55 naar Bundel Zandeken", "beschrijving": "Geef ten laatste 20 minuten vóór vertrek prognose aan Blok 13 (+32 9 241 32 54). Rijd getrokken met dieseltractie via L58 (Wiedauwkaaispoorbrug) en L55 naar Bundel Zandeken."},
                {"stap": 2, "titel": "VRG-beheer Site Kluizendok-Noord opnemen/afstemmen", "beschrijving": "Vraag bij Blok 13 naar de aangeduide VRG. Is er nog geen VRG, dan stelt Blok 13 jou aan via genummerd telegram ('Nr… IG DB Cargo [naam, tel] is vanaf .. om ..u.. VRG in de installatie site Kluizendok Noord…') en geeft vrije/beveiligde sporen door. Is er al een VRG, stem dan alle bewegingen met deze VRG af. Houd steeds 2 sporen vrij voor ontvangst/frontwissel."},
                {"stap": 3, "titel": "Aanmelding GTS / Douglas Terminals", "beschrijving": "Meld aankomst en trein-/wagenaantal aan bij GTS / Douglas Terminals (+32 9 235 47 50) en verifieer op welk kaaispoor (Kaaispoor 1 of 2 Noord, 710 m) de ketelwagens geplaatst mogen worden."},
                {"stap": 4, "titel": "Rit via L55L/1 (Verb.GTS) & OW 5P met SF05", "beschrijving": "Rijd via L55L/1 richting Verb.GTS / Kluizendok-Noord. Overschrijd private overweg OW 5P (AP 21.375) ALTIJD met toepassing van SF05. Controleer het vrije profiel op de bevloerde, publiek toegankelijke kaaisporen."},
                {"stap": 5, "titel": "Plaatsen, Immobiliseren & Melden", "beschrijving": "Plaats de ketelwagens stapvoets (max 5 km/u) op het aangewezen kaaispoor (Kaaispoor 1 of 2 Noord). Immobiliseer met schroefremmen/rolstoppers aan min. 2% (rekening houdend met stormprotocol min. 6‰ bij stormweer) en meld plaatsing aan GTS (+32 9 235 47 50)."}
            ],
            "procedure_2_rangering_en_beveiliging": [
                {"stap": 1, "titel": "Toegelaten rangeringen & Communicatie", "beschrijving": "Enkel gewone rangering (getrokken/opgeduwd) en rangering zonder locomotief zijn toegelaten (FGSP/A blz. 45). Bundelstatus (normaal / in overleg / volzet) tijdig doorgeven aan Blok 13."},
                {"stap": 2, "titel": "Persoonsbeveiliging (MOBE) Kluizendok-Noord", "beschrijving": "Informeer Safety Controller Blok 13 (+32 9 241 32 52). Beseinde kant: beveiliging aanvragen bij Blok 13 via procedure E 829 (IB licht VRG-IG in). Niet-beseinde kant: MOBE klauwt zelf de betrokken wissel in afwijkende stand. Binnen private zone steeds in samenspraak met GTS."},
                {"stap": 3, "titel": "Schouwen & Remproeven", "beschrijving": "Schouwen is toegelaten op alle sporen van Bundel Zandeken én op de kaaisporen Kluizendok-Noord (FGSP/A blz. 30). Doodspoor 770 nooit gebruiken om wagens of locs te stallen."}
            ],
            "procedure_3_verlaten": [
                {"stap": 1, "titel": "Vrijgave GTS, Koppelen & Schouwen", "beschrijving": "Verifieer volledige vrijgave van laadarmen, slangen en aarding door Douglas Terminals / GTS. Koppel, schouw, voer remproef uit en verwijder alle immobilisatiemiddelen."},
                {"stap": 2, "titel": "Terugrit via OW 5P (SF05) naar Bundel Zandeken", "beschrijving": "Stem de terugrit af met de VRG van Bundel Zandeken. Overschrijd OW 5P (AP 21.375) ALTIJD met toepassing van SF05 tot op het toegewezen spoor in Bundel Zandeken."},
                {"stap": 3, "titel": "Treinsamenstelling, RID (Merl In) & VRG beëindigen", "beschrijving": "Verzeker dat de treinsamenstelling in de informaticatoepassing staat (vereist voor vertreksein). Bij storing Merl In: mail RID-lijst naar areanw.blok19.dendermonde@infrabel.be. Verzeker dat omloopspoor 781 vrij is en alle kruisingen vrij zijn; beëindig VRG-schap via genummerd telegram aan Blok 13 (overdracht aan andere IG is verboden)."},
                {"stap": 4, "titel": "Vertrek naar Gent-Zeehaven Vorming (FGZH)", "beschrijving": "Meld 20 min op voorhand vertrekprognose en vraag vertrek richting FGZH aan bij Blok 13 (+32 9 241 32 51 / +32 9 241 32 54)."}
            ]
        }
    },
    "tw_melle": {
        "id": "tw_melle",
        "moederbundel_id": "merelbeke_centraal",
        "naam": "PW / TW Melle (NMBS-Technics)",
        "klant": "NMBS-Technics (Polyvalente Werkplaats Melle)",
        "documentcode": "DB Cargo/België/PW Melle v1.0",
        "huidige_versie": "1.0 (Draft)",
        "versie_datum": "10-08-2020",
        "vorige_versies": [
            {"versie": "1.0", "datum": "10-08-2020", "wijziging": "Basisdocument / draft PW Melle (Merelbeke / B-TC / Spoor 518)."}
        ],
        "auteurs": "Bart Gladines",
        "bron_referentie": "PPGI_1_FGSP_E_Gent-Sint-Pieters (v3.0 - 29/11/2026) & TW Melle Basisdoc.docx",
        "adres": "Hundelgemsesteenweg / Merelbeke-Melle, 9820 Merelbeke",
        "bereikbaarheid": {
            "trein": "Bereikbaar via L50 / L50E (lijnkennis L50E vereist!) naar Merelbeke Bundel Centraal / PW Melle",
            "auto": "R4 / Hundelgemsesteenweg, 9820 Merelbeke"
        },
        "contacten_klant": [
            {"dienst": "NMBS-Technics Koerdienst B-TC", "rol": "Beheer sporen/seinen/wissels PW Melle", "telefoon": "+32 9 241 34 56"}
        ],
        "infrastructuur": {
            "toegangsspoor": "Grens Blok 6 / B-TC aan seinen N-S.6 (kant FGSP) en K-T.6 (kant Schellebelle); Spoor 518 via slot TS 518",
            "terminal_sporen": "Bundel Centraal (552-559), PW Melle (MA/MB/ME/GC/GD/GE), Aansluiting Melle sporen 4-5 (via doodspoor 518)",
            "beveiliging_infrabel": "Blok 6 Gent-Sint-Pieters + Blokpost B-TC; Slot TS 518 (sleutel 432) voor spoor 518",
            "laadkade": "Tractiewerkplaats (TW), Centrale Wagenwerkplaats (CHW) & WGM",
            "richting_lading": "Immobilisatie verplicht met schroefremmen aan 3%! Gebruik van stopblokken is VERBODEN."
        },
        "specifieke_risicos": [
            "Lijnkennis L50E vereist! Sein LS6 werkaansluiting en omloopspoor dekt twee sporen af.",
            "Immobilisatie 3% & Stopblokken VERBODEN: Altijd immobiliseren met schroefremmen aan 3%.",
            "Bovenleiding gewijzigd (PPGI v3.0): Bovenleiding op sporen 552 t.e.m. 554 in Bundel Centraal is verwijderd.",
            "Maximumsnelheid: Max 10 km/u op bundelsporen en in wisselzones van PW Melle."
        ],
        "bedieningstijden": "Volgens afspraak met Koerdienst B-TC (+32 9 241 34 56) en Blok 6.",
        "procedures": {
            "procedure_1_toegang": [
                {"stap": 1, "titel": "Aanmelding Blok 6 & B-TC", "beschrijving": "Meld aan bij Blok 6 Gent-Sint-Pieters (TC +32 9 241 28 62 / SC +32 9 241 28 61) en Koerdienst B-TC (+32 9 241 34 56)."},
                {"stap": 2, "titel": "Overgang grens B-TC / Slot TS 518", "beschrijving": "Respecteer de borden verandering vaste seininrichting (N-S.6 / K-T.6). Voor spoor 518 (Melle): vraag slot TS 518 (sleutel 432) aan Blok 6."},
                {"stap": 3, "titel": "Plaatsen & Immobilisatie (3%)", "beschrijving": "Rijd max 10 km/u in de werkplaatszone en immobiliseer met schroefremmen aan 3% (stopblokken verboden)."}
            ],
            "procedure_3_verlaten": [
                {"stap": 1, "titel": "Vertrek via B-TC & Blok 6", "beschrijving": "Vraag uitrit aan bij Koerdienst B-TC (+32 9 241 34 56) en Blok 6. Plaats sleutel 432 terug indien spoor 518 gebruikt werd."}
            ]
        }
    }
}



# ============================================================
# LEVEL 5 TERMINAL TRACK OVERVIEWS (SPOOROVERZICHT, LENGTES, HELLING)
# ============================================================
LEVEL_5_TERMINAL_TRACK_OVERVIEWS = {
    "cro_brit": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 1", "bestemming": "Containers SEA-RO", "bovenleiding": "Nee (diesel)", "ltl": "540 m", "lol": "520 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Stootjuk aan kadezijde"},
            {"spoor": "Spoor 2", "bestemming": "Containers SEA-RO", "bovenleiding": "Nee (diesel)", "ltl": "540 m", "lol": "520 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Stootjuk aan kadezijde"},
            {"spoor": "Spoor 3", "bestemming": "Containers SEA-RO", "bovenleiding": "Nee (diesel)", "ltl": "585 m", "lol": "565 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Stootjuk aan kadezijde"},
            {"spoor": "Spoor 4", "bestemming": "Containers SEA-RO", "bovenleiding": "Nee (diesel)", "ltl": "585 m", "lol": "565 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Stootjuk aan kadezijde"},
            {"spoor": "Spoor 5", "bestemming": "Automotive (Auto's)", "bovenleiding": "Nee (diesel)", "ltl": "335 m", "lol": "315 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Neuzen kant zee bij plaatsing"},
            {"spoor": "Spoor 6", "bestemming": "Automotive (Auto's)", "bovenleiding": "Nee (diesel)", "ltl": "335 m", "lol": "315 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Neuzen kant zee bij plaatsing"},
            {"spoor": "Spoor 7", "bestemming": "Automotive (Auto's)", "bovenleiding": "Nee (diesel)", "ltl": "392 m", "lol": "372 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Neuzen kant zee bij plaatsing"},
            {"spoor": "Spoor 8", "bestemming": "Automotive (Auto's)", "bovenleiding": "Nee (diesel)", "ltl": "444 m", "lol": "424 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Neuzen kant zee bij plaatsing"}
        ]
    },
    "wal_can": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 1", "bestemming": "Automotive / Ro-Ro", "bovenleiding": "Nee", "ltl": "438 m", "lol": "418 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Kaai 107-108"},
            {"spoor": "Spoor 2", "bestemming": "Automotive / Ro-Ro", "bovenleiding": "Nee", "ltl": "400 m", "lol": "380 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Kaai 107-108"},
            {"spoor": "Spoor 3", "bestemming": "Automotive / Ro-Ro", "bovenleiding": "Nee", "ltl": "370 m", "lol": "350 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Kaai 107-108"},
            {"spoor": "Spoor 4", "bestemming": "Automotive / Ro-Ro", "bovenleiding": "Nee", "ltl": "370 m", "lol": "350 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Kaai 107-108"}
        ]
    },
    "cdmz": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 1", "bestemming": "Car Delivery & Maintenance", "bovenleiding": "Nee", "ltl": "380 m", "lol": "360 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Toegang via spoor 898"},
            {"spoor": "Spoor 2", "bestemming": "Car Delivery & Maintenance", "bovenleiding": "Nee", "ltl": "380 m", "lol": "360 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Toegang via spoor 898"}
        ]
    },
    "ico_toy": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 1", "bestemming": "Hanze Toyota Automotive", "bovenleiding": "Nee", "ltl": "345 m", "lol": "325 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Hanze Kaai 100-reeks"},
            {"spoor": "Spoor 2", "bestemming": "Hanze Toyota Automotive", "bovenleiding": "Nee", "ltl": "345 m", "lol": "325 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Hanze Kaai 100-reeks"},
            {"spoor": "Spoor 3", "bestemming": "Hanze Toyota Automotive", "bovenleiding": "Nee", "ltl": "345 m", "lol": "325 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Hanze Kaai 100-reeks"},
            {"spoor": "Spoor 879", "bestemming": "Aansluitingsspoor Toyota", "bovenleiding": "Deels", "ltl": "292 m", "lol": "272 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Elektrische stuitklamp"}
        ]
    },
    "ico1": {
        "hellingsgraad": "0-1 ‰ (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 21", "bestemming": "Automotive Bastenakenkaai 1", "bovenleiding": "Nee", "ltl": "340 m", "lol": "320 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Ja", "opmerkingen": "Toegang via wissel 521"},
            {"spoor": "Spoor 22", "bestemming": "Automotive Bastenakenkaai 1", "bovenleiding": "Nee", "ltl": "340 m", "lol": "320 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Ja", "opmerkingen": "Toegang via wissel 521"},
            {"spoor": "Spoor 23", "bestemming": "Automotive Bastenakenkaai 1", "bovenleiding": "Nee", "ltl": "340 m", "lol": "320 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Ja", "opmerkingen": "Toegang via wissel 521"},
            {"spoor": "Spoor 24", "bestemming": "Automotive Bastenakenkaai 1", "bovenleiding": "Nee", "ltl": "340 m", "lol": "320 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Ja", "opmerkingen": "Toegang via wissel 521"}
        ]
    },
    "ico2": {
        "hellingsgraad": "0-1 ‰ (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor A", "bestemming": "Automotive Bastenakenkaai 2", "bovenleiding": "Nee", "ltl": "620 m", "lol": "600 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Ja", "opmerkingen": "Toegang via wissel 502"},
            {"spoor": "Spoor B", "bestemming": "Automotive Bastenakenkaai 2", "bovenleiding": "Nee", "ltl": "580 m", "lol": "560 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Ja", "opmerkingen": "Toegang via wissel 502"},
            {"spoor": "Spoor C", "bestemming": "Automotive Bastenakenkaai 2", "bovenleiding": "Nee", "ltl": "520 m", "lol": "500 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Ja", "opmerkingen": "Toegang via wissel 502"},
            {"spoor": "Spoor D", "bestemming": "Automotive Bastenakenkaai 2", "bovenleiding": "Nee", "ltl": "450 m", "lol": "430 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Ja", "opmerkingen": "Toegang via wissel 502"}
        ]
    },
    "efico": {
        "hellingsgraad": "0-1 ‰ (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 1", "bestemming": "Koffieterminal Efico", "bovenleiding": "Nee", "ltl": "260 m", "lol": "240 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Ja", "opmerkingen": "Wissel 551"},
            {"spoor": "Spoor 2", "bestemming": "Koffieterminal Efico", "bovenleiding": "Nee", "ltl": "260 m", "lol": "240 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Ja", "opmerkingen": "Wissel 551"}
        ]
    },
    "ndq": {
        "hellingsgraad": "0-1 ‰ (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 1", "bestemming": "NDQ Logistics", "bovenleiding": "Nee", "ltl": "280 m", "lol": "260 m", "helling": "0-1 ‰ (vlak)", "doodspoor": "Ja", "opmerkingen": "Wissel 552"}
        ]
    },
    "spoorfuel": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 899", "bestemming": "G&V Spoorfuel Tankinstallatie", "bovenleiding": "Nee", "ltl": "130 m", "lol": "110 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Beveiligd met ontspoortong 91AR"}
        ]
    },
    "ecs_bl": {
        "hellingsgraad": "<1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 358", "bestemming": "ECS 2XL Blauwe Loods", "bovenleiding": "Nee", "ltl": "360 m", "lol": "340 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Binnenbediening loods"},
            {"spoor": "Spoor 135", "bestemming": "Sasspoor naar Blauwe Loods", "bovenleiding": "Nee", "ltl": "360 m", "lol": "340 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Ontspoortong 96G"}
        ]
    },
    "2xl_bml": {
        "hellingsgraad": "<1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 460", "bestemming": "2XL BML / ECS 1", "bovenleiding": "Nee", "ltl": "380 m", "lol": "360 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Stootjuk"},
            {"spoor": "Wissel 524", "bestemming": "Omloopspoor ECS 1", "bovenleiding": "Ja", "ltl": "610 m", "lol": "590 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Omlooplocomotief"}
        ]
    },
    "nid_ico": {
        "hellingsgraad": "<1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 10", "bestemming": "Aanvoerspoor NID", "bovenleiding": "Nee", "ltl": "644 m", "lol": "624 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Doorgang naar kophelling"},
            {"spoor": "Spoor 11", "bestemming": "ICO 3 Laadhelling", "bovenleiding": "Nee", "ltl": "340 m", "lol": "320 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Laadhelling auto's"},
            {"spoor": "Spoor 12", "bestemming": "ICO 3 Laadhelling", "bovenleiding": "Nee", "ltl": "340 m", "lol": "320 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Laadhelling auto's"}
        ]
    },
    "stora": {
        "hellingsgraad": "<1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 1", "bestemming": "Stora Enso / PSA Breakbulk (binnen)", "bovenleiding": "Nee", "ltl": "320 m", "lol": "300 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Plaatsingsspoor binnen loods"},
            {"spoor": "Spoor 2", "bestemming": "Stora Enso (buiten)", "bovenleiding": "Nee", "ltl": "320 m", "lol": "300 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Uithaalspoor getrokken beweging"}
        ]
    },
    "dartline": {
        "hellingsgraad": "<1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Dartline 1", "bestemming": "Herstelspoor Dartline", "bovenleiding": "Nee", "ltl": "637 m", "lol": "617 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Herstelling en opstelling"},
            {"spoor": "Dartline 2", "bestemming": "Herstelspoor Dartline", "bovenleiding": "Nee", "ltl": "632 m", "lol": "612 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Herstelling en opstelling"},
            {"spoor": "Dartline 3", "bestemming": "Herstelspoor Dartline", "bovenleiding": "Nee", "ltl": "643 m", "lol": "623 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Herstelling en opstelling"}
        ]
    },
    "alstom": {
        "hellingsgraad": "Sterke daling naar station Brugge (ca. 4-5 mm/m)",
        "helling_waarschuwing": "⚠️ KRITIEK VEILIGHEIDSVOORSCHRIFT: De aansluitingssporen van Alstom hellen sterk af in de richting van het reizigersstation Brugge! Bij het ontkoppelen en plaatsen van spoorvoertuigen moeten de schroefremmen krachtig worden aangedraaid én is het plaatsen van een wielblockschaats (schaats) aan de afwaartse zijde WETTELIJK VERPLICHT om ontlopen van materieel te verhinderen!",
        "sporen": [
            {"spoor": "Spoor 675", "bestemming": "SA Alstom Fabrieksspoor", "bovenleiding": "Nee", "ltl": "ca. 200 m", "lol": "ca. 180 m", "helling": "Sterke daling naar station Brugge", "doodspoor": "Ja", "opmerkingen": "Schaats & handremmen verplicht!"},
            {"spoor": "Spoor 676", "bestemming": "SA Alstom Testspoor", "bovenleiding": "Nee", "ltl": "ca. 180 m", "lol": "ca. 160 m", "helling": "Sterke daling naar station Brugge", "doodspoor": "Ja", "opmerkingen": "Schaats verplicht"}
        ]
    },
    "poperinge": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 4 (654)", "bestemming": "Goederenoverslag Poperinge", "bovenleiding": "Ja (3kV)", "ltl": "322 m", "lol": "302 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Vrije laadkoer"},
            {"spoor": "Spoor 5 (655)", "bestemming": "Goederenoverslag Poperinge", "bovenleiding": "Ja (3kV)", "ltl": "322 m", "lol": "302 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Vrije laadkoer"},
            {"spoor": "Spoor 681", "bestemming": "Kopspoor Poperinge", "bovenleiding": "Ja (3kV)", "ltl": "94 m", "lol": "74 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Stootjuk"},
            {"spoor": "Spoor 121", "bestemming": "Rangeersas L69", "bovenleiding": "Ja (3kV)", "ltl": "308 m", "lol": "288 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Sas tussen P-O.3 en stopbord"}
        ]
    },
    "plassendale": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 3", "bestemming": "Laad- en losspoor Plassendale", "bovenleiding": "Nee", "ltl": "498 m", "lol": "478 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Industrieterrein"},
            {"spoor": "Spoor 4", "bestemming": "Laad- en losspoor Plassendale", "bovenleiding": "Nee", "ltl": "498 m", "lol": "478 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Industrieterrein"}
        ]
    },
    "tilbury": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 1", "bestemming": "Tilbury Goederenoverslag", "bovenleiding": "Nee", "ltl": "330 m", "lol": "310 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Stootblok"},
            {"spoor": "Spoor 2", "bestemming": "Tilbury Goederenoverslag", "bovenleiding": "Nee", "ltl": "330 m", "lol": "310 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Stootblok"}
        ]
    },
    "proviron": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Proviron Spoor", "bestemming": "Chemicaliën overslag Proviron", "bovenleiding": "Nee", "ltl": "300 m", "lol": "280 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Veiligheidsafsluiting chemie"}
        ]
    },
    "bundel_roeselare": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 1", "bestemming": "Vorming Roeselare", "bovenleiding": "Ja", "ltl": "520 m", "lol": "500 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Seinzaal Brugge"},
            {"spoor": "Spoor 2", "bestemming": "Vorming Roeselare", "bovenleiding": "Ja", "ltl": "500 m", "lol": "480 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Seinzaal Brugge"},
            {"spoor": "Spoor 3", "bestemming": "Vorming Roeselare", "bovenleiding": "Ja", "ltl": "480 m", "lol": "460 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Seinzaal Brugge"},
            {"spoor": "Spoor 4", "bestemming": "Vorming Roeselare", "bovenleiding": "Ja", "ltl": "480 m", "lol": "460 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Seinzaal Brugge"}
        ]
    },
    "bundel_blankenberge": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Bundel M", "bestemming": "Opstelbundel M Blankenberge", "bovenleiding": "Ja", "ltl": "340 m", "lol": "320 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "L51"}
        ]
    },
    "bundel_depanne": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 1 & 2", "bestemming": "Grenssporen De Panne", "bovenleiding": "Nee", "ltl": "270 m", "lol": "250 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "L73"}
        ]
    },
    "lauwe": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 1 & 2", "bestemming": "Vormingsspoor Lauwe", "bovenleiding": "Ja", "ltl": "500 m", "lol": "480 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "L75"}
        ]
    },
    "io3_kortrijk": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor I-O.3", "bestemming": "Bedieningsspoor I-O.3 Kortrijk", "bovenleiding": "Ja", "ltl": "380 m", "lol": "360 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Industriespoor"}
        ]
    },
    "kortrijk_vorming": {
        "hellingsgraad": "0,8 - 5,1 mm/m (afhankelijk van bundel)",
        "helling_waarschuwing": "Let op helling: Bundel A (5,1 mm/m), Bundel B (0,8 mm/m), Bundel C (1,7 mm/m). Voertuigen strikt immobiliseren!",
        "sporen": [
            {"bundel": "Bundel A (Kopsporen)", "spoor": "Spoor 357", "bestemming": "Kopspoor Bundel A", "bovenleiding": "Nee", "ltl": "541 m", "lol": "521 m", "helling": "5,1 mm/m (r. Kortrijk)", "doodspoor": "Ja", "opmerkingen": "Kopspoor Bundel A"},
            {"bundel": "Bundel A (Kopsporen)", "spoor": "Spoor 358", "bestemming": "Kopspoor Bundel A", "bovenleiding": "Nee", "ltl": "475 m", "lol": "455 m", "helling": "5,1 mm/m (r. Kortrijk)", "doodspoor": "Ja", "opmerkingen": "Kopspoor Bundel A"},
            {"bundel": "Bundel A (Kopsporen)", "spoor": "Spoor 359", "bestemming": "Kopspoor Bundel A", "bovenleiding": "Ja", "ltl": "460 m", "lol": "440 m", "helling": "5,1 mm/m (r. Kortrijk)", "doodspoor": "Ja", "opmerkingen": "Geëlektrificeerd kopspoor"},
            {"bundel": "Bundel A (Kopsporen)", "spoor": "Spoor 360", "bestemming": "Kopspoor Bundel A", "bovenleiding": "Nee", "ltl": "604 m", "lol": "584 m", "helling": "5,1 mm/m (r. Kortrijk)", "doodspoor": "Ja", "opmerkingen": "Langste kopspoor Bundel A"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 227", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Ja", "ltl": "566 m", "lol": "546 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Bundelplaatje aanwezig"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 228", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Ja", "ltl": "527 m", "lol": "507 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Vormingsspoor Bundel B"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 229", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Ja", "ltl": "469 m", "lol": "449 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Vormingsspoor Bundel B"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 230", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Ja", "ltl": "469 m", "lol": "449 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Vormingsspoor Bundel B"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 231", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Ja", "ltl": "672 m", "lol": "652 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Lang vormingsspoor Bundel B"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 232", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Ja", "ltl": "672 m", "lol": "652 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Lang vormingsspoor Bundel B"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 233", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Ja", "ltl": "611 m", "lol": "591 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Vormingsspoor Bundel B"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 234", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Ja", "ltl": "548 m", "lol": "528 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Vormingsspoor Bundel B"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 235", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Ja", "ltl": "546 m", "lol": "526 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Vormingsspoor Bundel B"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 236", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Ja", "ltl": "594 m", "lol": "574 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Vormingsspoor Bundel B"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 237", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Nee", "ltl": "604 m", "lol": "584 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Niet-geëlektrificeerd vormingsspoor"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 238", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Nee", "ltl": "492 m", "lol": "472 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Niet-geëlektrificeerd vormingsspoor"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 239", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Nee", "ltl": "491 m", "lol": "471 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Niet-geëlektrificeerd vormingsspoor"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 379", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Ja", "ltl": "85 m", "lol": "65 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Ja", "opmerkingen": "Wachtspoor Bundel B"},
            {"bundel": "Bundel B (Vormingssporen)", "spoor": "Spoor 380", "bestemming": "Vormingsspoor Bundel B", "bovenleiding": "Ja", "ltl": "166 m", "lol": "146 m", "helling": "0,8 mm/m (r. Kortrijk)", "doodspoor": "Ja", "opmerkingen": "Wachtspoor Bundel B"},
            {"bundel": "Bundel C (Lange Vormingssporen)", "spoor": "Spoor 221 WART", "bestemming": "Vormingsspoor Bundel C", "bovenleiding": "Nee", "ltl": "420 m", "lol": "400 m", "helling": "1,7 mm/m (r. Kortrijk)", "doodspoor": "Ja", "opmerkingen": "Stuitklamp / WART spoor"},
            {"bundel": "Bundel C (Lange Vormingssporen)", "spoor": "Spoor 222", "bestemming": "Vormingsspoor Bundel C", "bovenleiding": "Ja", "ltl": "724 m", "lol": "704 m", "helling": "1,7 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Langste spoor Bundel C (704m)"},
            {"bundel": "Bundel C (Lange Vormingssporen)", "spoor": "Spoor 223", "bestemming": "Vormingsspoor Bundel C", "bovenleiding": "Ja", "ltl": "679 m", "lol": "659 m", "helling": "1,7 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Vormingsspoor Bundel C"},
            {"bundel": "Bundel C (Lange Vormingssporen)", "spoor": "Spoor 224", "bestemming": "Vormingsspoor Bundel C", "bovenleiding": "Ja", "ltl": "500 m", "lol": "480 m", "helling": "1,7 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Vormingsspoor Bundel C"},
            {"bundel": "Bundel C (Lange Vormingssporen)", "spoor": "Spoor 225", "bestemming": "Vormingsspoor Bundel C", "bovenleiding": "Ja", "ltl": "465 m", "lol": "445 m", "helling": "1,7 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Vormingsspoor Bundel C"},
            {"bundel": "Bundel C (Lange Vormingssporen)", "spoor": "Spoor 226", "bestemming": "Vormingsspoor Bundel C", "bovenleiding": "Ja", "ltl": "505 m", "lol": "485 m", "helling": "1,7 mm/m (r. Kortrijk)", "doodspoor": "Nee", "opmerkingen": "Vormingsspoor Bundel C"},
            {"bundel": "Bundel C (Lange Vormingssporen)", "spoor": "Spoor 356", "bestemming": "Vormingsspoor Bundel C", "bovenleiding": "Ja", "ltl": "491 m", "lol": "471 m", "helling": "5,1 mm/m (r. Kortrijk)", "doodspoor": "Ja", "opmerkingen": "Kopspoor Bundel C"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 242", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "843 m", "lol": "823 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Doorgangsspoor / Carwash (823m)"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 246", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "417 m", "lol": "397 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Reinigingsplatform 246.1-246.4"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 247", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "447 m", "lol": "427 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Reinigingsplatform 247"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 248", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "405 m", "lol": "385 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Reinigingsplatform 248"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 249", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "405 m", "lol": "385 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Reinigingsplatform 249"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 250", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "144 m", "lol": "124 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Reinigingsspoor (stuitklamp)"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 251", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "286 m", "lol": "266 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Schouwput NMBS-Technics (slot 251)"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 252", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "276 m", "lol": "256 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Werkplaats NMBS-Technics"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 253", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "348 m", "lol": "328 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Werkplaats NMBS-Technics"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 254", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "325 m", "lol": "305 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Werkplaats NMBS-Technics"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 255", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "335 m", "lol": "315 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Werkplaats NMBS-Technics"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 256", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "355 m", "lol": "335 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Werkplaats NMBS-Technics"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 257", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "344 m", "lol": "324 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Kopspoor NMBS-Technics"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 258", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "364 m", "lol": "344 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Werkplaats NMBS-Technics"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 259", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "330 m", "lol": "310 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Werkplaats NMBS-Technics"},
            {"bundel": "Bundel D (NMBS-Technics)", "spoor": "Spoor 260", "bestemming": "Bundelspoor NMBS-Technics", "bovenleiding": "Ja", "ltl": "330 m", "lol": "310 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Werkplaats NMBS-Technics"}
        ]
    },
    "oostende_vorming": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 114", "bestemming": "Ontvangstspoor goederen", "bovenleiding": "Ja", "ltl": "600 m", "lol": "580 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Ontvangst treinen"},
            {"spoor": "Spoor 117-118", "bestemming": "I-O.3 Oostende Vorming", "bovenleiding": "Nee", "ltl": "360 m", "lol": "340 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Laad- en losspoor"}
        ]
    },
    "whv_oostende": {
        "hellingsgraad": "1 mm/m",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Bundel WET", "bestemming": "WHV Oostende & Bundel WET", "bovenleiding": "Ja", "ltl": "280-350 m", "lol": "260-330 m", "helling": "1 mm/m", "doodspoor": "Deels", "opmerkingen": "Werkplaatssporen"}
        ]
    },
    "cro_albert": {
        "hellingsgraad": "<1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Kaaisporen Albert II Dok", "bestemming": "C.RO Albert II Dok Ro-Ro", "bovenleiding": "Nee", "ltl": "450 m", "lol": "430 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Haven Zeebrugge"}
        ]
    },
    "csp_term": {
        "hellingsgraad": "<1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Cosco Sporen", "bestemming": "CSP Terminal Containerkade", "bovenleiding": "Nee", "ltl": "600 m", "lol": "580 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Haven Zeebrugge"}
        ]
    },
    "psa_zb": {
        "hellingsgraad": "<1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "PSA Sporen", "bestemming": "PSA Zeebrugge Containertracks", "bovenleiding": "Nee", "ltl": "550 m", "lol": "530 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Haven Zeebrugge"}
        ]
    },
    "psa_hnn": {
        "hellingsgraad": "<1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "PSA HNN Sporen", "bestemming": "PSA HNN Kaaisporen", "bovenleiding": "Nee", "ltl": "500 m", "lol": "480 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Haven Zeebrugge"}
        ]
    },
    "po_ferries": {
        "hellingsgraad": "<1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "P&O Sporen", "bestemming": "P&O Ferries (501 / Zuid)", "bovenleiding": "Nee", "ltl": "380 m", "lol": "360 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Voorhaven Kaai 501"}
        ]
    },
    "po_nsf": {
        "hellingsgraad": "<1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "NSF Sporen", "bestemming": "North Sea Ferries Kade", "bovenleiding": "Nee", "ltl": "350 m", "lol": "330 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Haven Zeebrugge"}
        ]
    },
    "zb_kaai": {
        "hellingsgraad": "<1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 851", "bestemming": "Zeebrugge Kaai (Infrabel)", "bovenleiding": "Nee", "ltl": "340 m", "lol": "320 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Nee", "opmerkingen": "Havenkaaispoor"}
        ]
    },
    "zweedse_kaai": {
        "hellingsgraad": "<1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "Spoor 1 & 2", "bestemming": "Zweedse Kaai", "bovenleiding": "Nee", "ltl": "320 m", "lol": "300 m", "helling": "<1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Kaaibediening"}
        ]
    },
    "lci_brugge": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "LCI Sporen 1-2", "bestemming": "Infrabel Logistiek Centrum Brugge", "bovenleiding": "Nee", "ltl": "220 m", "lol": "200 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Infrabel logistiek materieel"}
        ]
    },
    "otwd_brugge": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "OTWD Werkplaatssporen", "bestemming": "Infrabel Werkplaats Brugge", "bovenleiding": "Deels", "ltl": "250 m", "lol": "230 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "Werkplaats"}
        ]
    },
    "lci_lichtervelde": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "LCI Spoor", "bestemming": "Infrabel Logistiek Lichtervelde", "bovenleiding": "Nee", "ltl": "200 m", "lol": "180 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "L66"}
        ]
    },
    "lci_kortrijk": {
        "hellingsgraad": "0-1 mm/m (vlak)",
        "helling_waarschuwing": None,
        "sporen": [
            {"spoor": "LCI Spoor", "bestemming": "Infrabel Logistiek Kortrijk", "bovenleiding": "Nee", "ltl": "220 m", "lol": "200 m", "helling": "0-1 mm/m (vlak)", "doodspoor": "Ja", "opmerkingen": "L75"}
        ]
    }
}


def get_all_terminal_summaries():
    """Load all 39 locations from locs_gps.json and enrich them with hierarchical mappings."""
    workspace_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(workspace_dir, "locs_gps.json")
    if not os.path.exists(json_path):
        json_path = os.path.expandvars(r"%TEMP%\locs_gps.json")
    
    with open(json_path, encoding="utf-8") as f:
        locs_data = json.load(f)

    terminals = []
    for loc in locs_data["locations"]:
        lid = loc["id"]
        zone_code = loc.get("zone", "")
        cluster = (loc.get("cluster") or "").lower()
        mb_name = (loc.get("moederbundel") or "").lower()

        # Strict zonal and mother bundle classification
        if zone_code.startswith("FGSP/A") or zone_code.startswith("FGSP/B") or zone_code.startswith("FGSP/C") or cluster == "gent_zeehaven":
            if "zandeken" in mb_name or "kluizendok" in mb_name:
                mb_key = "bundel_zandeken"
            elif "wondelgem" in mb_name:
                mb_key = "bundel_wondelgem"
            elif "langerbrugge" in mb_name:
                mb_key = "langerbrugge"
            elif "darsen" in mb_name or "noorddok" in mb_name:
                mb_key = "darsen_noorddok"
            elif "sifferdok" in mb_name:
                mb_key = "sifferdok"
            elif "mercator" in mb_name:
                mb_key = "bundel_mercator"
            elif "moervaart" in mb_name or "kanaal" in mb_name or "rodenhuize" in mb_name:
                mb_key = "bundel_moervaart_kanaal"
            elif "kennedy" in mb_name or "gent-noord" in mb_name:
                mb_key = "bundel_kennedy"
            else:
                mb_key = "gent_zeehaven_vorming"
        elif zone_code.startswith("FGSP/D") or zone_code.startswith("FGSP/E") or zone_code.startswith("FGSP/F") or cluster == "ovl_overig":
            if "merelbeke" in mb_name or "melle" in mb_name:
                mb_key = "merelbeke_centraal"
            elif "dendermonde" in mb_name or "lokeren" in mb_name or "sint-niklaas" in mb_name:
                mb_key = "dendermonde_bundels"
            elif "oudenaarde" in mb_name:
                mb_key = "oudenaarde_bundel_l"
            else:
                mb_key = "denderleeuw_bundel_n"
        elif zone_code == "FR/D" or cluster in ["kortrijk", "zuidwest"]:
            if "poperinge" in lid or "69" in mb_name:
                mb_key = "lijn69_poperinge"
            else:
                mb_key = "kortrijk_vorming"
        elif zone_code == "FR/B" or cluster in ["brugge", "centraal", "kust"]:
            if "roeselare" in mb_name or "lichtervelde" in mb_name:
                mb_key = "roeselare_bundel"
            elif "blankenberge" in mb_name or "panne" in mb_name:
                mb_key = "kust_bundels"
            else:
                mb_key = "brugge_vorming"
        elif zone_code == "PP-341" or cluster == "oostende":
            if "plassendale" in mb_name:
                mb_key = "plassendale"
            else:
                mb_key = "oostende_vorming"
        else: # Zeebrugge PP-321 and PP-311
            if "ramskapelle" in mb_name:
                mb_key = "ramskapelle"
            elif "pelikaan" in mb_name:
                mb_key = "pelikaan"
            elif "voorhaven" in mb_name:
                mb_key = "voorhaven_west"
            elif "nid" in mb_name:
                mb_key = "nid"
            elif "kaai" in mb_name or "chz" in mb_name:
                mb_key = "zeebrugge_kaai"
            else:
                mb_key = "zwankendamme"

        terminals.append({
            "id": lid,
            "naam": loc["name"],
            "cluster": loc.get("cluster"),
            "zone": loc.get("zone"),
            "moederbundel_id": mb_key,
            "moederbundel_naam": loc.get("moederbundel"),
            "sporen": loc.get("sporen"),
            "adres": loc.get("adres"),
            "toegang_weg": loc.get("toegang_weg"),
            "beveiliging": loc.get("beveiliging"),
            "ppgi_ref": loc.get("ppgi_ref"),
            "has_bi": loc.get("has_bi"),
            "bi_version": loc.get("bi_version"),
            "helling": loc.get("helling"),
            "helling_waarschuwing": loc.get("helling_waarschuwing"),
            "spoor_details": loc.get("spoor_details"),
            "is_detailed": lid in LEVEL_5_DETAILED_TERMINALS
        })
    return terminals


def resolve_bi(terminal_id):
    """
    Assemble complete uniform BI by cascading levels:
    Level 1 (Operator) -> Level 2 (Regio) -> Level 3 (Zone) -> Level 4 (Moederbundel) -> Level 5 (Terminal)
    """
    bundel_map = {
        "bundel_0": "cro_brit",
        "bundel_1": "wal_can",
        "bundel_2": "cdmz",
        "bundel_3": "psa_zb",
        "bundel_4": "nid_ico",
        "bundel_5": "csp_term",
        "bundel_6": "oostende_vorming",
        "bundel_7": "lci_brugge",
        "bundel_8": "kortrijk_vorming",
        "bundel_kortrijk_vorming": "kortrijk_vorming",
        "bundel_kortrijk": "kortrijk_vorming"
    }
    if terminal_id in bundel_map:
        terminal_id = bundel_map[terminal_id]
    elif isinstance(terminal_id, str) and terminal_id.startswith("bundel_"):
        # Dynamic fallback via locs_gps.json bundels list
        try:
            idx = int(terminal_id.split("_")[1])
            workspace_dir = os.path.dirname(os.path.abspath(__file__))
            with open(os.path.join(workspace_dir, "locs_gps.json"), encoding="utf-8") as f:
                b_list = json.load(f).get("bundels", [])
            if 0 <= idx < len(b_list) and b_list[idx].get("target_terminal_id"):
                terminal_id = b_list[idx]["target_terminal_id"]
        except Exception:
            pass

    operator = LEVEL_1_OPERATOR
    summaries = {t["id"]: t for t in get_all_terminal_summaries()}
    loc_summary = summaries.get(terminal_id)

    # Check if we have an explicit detailed terminal
    if terminal_id in LEVEL_5_DETAILED_TERMINALS:
        terminal = LEVEL_5_DETAILED_TERMINALS[terminal_id]
        moederbundel = LEVEL_4_MOEDERBUNDELS.get(terminal["moederbundel_id"], LEVEL_4_MOEDERBUNDELS["ramskapelle"])
        zone = LEVEL_3_ZONES.get(moederbundel.get("zone_id", "zeebrugge"), LEVEL_3_ZONES["zeebrugge"])
        regio = LEVEL_2_REGIO.get(zone.get("regio_id", "west_vlaanderen"), LEVEL_2_REGIO["west_vlaanderen"])
    else:
        # Resolve dynamically from locs_gps.json
        loc = loc_summary
        if not loc:
            return None
        
        moederbundel = LEVEL_4_MOEDERBUNDELS.get(loc["moederbundel_id"], LEVEL_4_MOEDERBUNDELS["zwankendamme"])
        zone = LEVEL_3_ZONES.get(moederbundel.get("zone_id", "zeebrugge"), LEVEL_3_ZONES["zeebrugge"])
        regio = LEVEL_2_REGIO.get(zone.get("regio_id", "west_vlaanderen"), LEVEL_2_REGIO["west_vlaanderen"])
        
        terminal = {
            "id": loc["id"],
            "moederbundel_id": loc["moederbundel_id"],
            "naam": loc["naam"],
            "klant": loc["naam"],
            "documentcode": f"DB Cargo/België/Bedieningsinstructie {loc['naam']}",
            "huidige_versie": loc.get("bi_version") or "1.0",
            "versie_datum": "23-10-2026",
            "vorige_versies": [
                {"versie": loc.get("bi_version") or "1.0", "datum": "23-10-2026", "wijziging": "Generatie conform uniforme hiërarchische structuur."}
            ],
            "auteurs": "Bart VERCAEMPST Teamleader DBC.BE",
            "bron_referentie": f"{loc.get('ppgi_ref') or moederbundel.get('ppgi_referentie')} & {moederbundel.get('ssp_referentie')}",
            "adres": loc.get("adres") or f"{loc['naam']}, West-Vlaanderen",
            "bereikbaarheid": {
                "trein": f"Bereikbaar via {moederbundel.get('naam')} ({loc.get('sporen')})",
                "auto": loc.get("toegang_weg") or loc.get("adres")
            },
            "contacten_klant": [
                {"dienst": f"Verantwoordelijke {loc['naam']}", "rol": "Operationeel toezicht", "telefoon": "Ter plaatse / via Dispatcher"}
            ],
            "infrastructuur": {
                "toegangsspoor": f"Toegangsspoor vanaf {moederbundel.get('naam')}",
                "terminal_sporen": loc.get("sporen") or "Bedieningssporen",
                "beveiliging_infrabel": loc.get("beveiliging") or "Handbediende wissels en/of stootblokken",
                "laadkade": "Bedienings- en laadsporen",
                "richting_lading": "Conform planning van rangeerploeg / dispatcher."
            },
            "specifieke_risicos": [
                f"Beveiliging: {loc.get('beveiliging') or 'Wissels en beveiliging controleren vóór berijden.'}",
                "Profielruimte: Let op obstakels en laadkaden langs de bedieningssporen."
            ],
            "bedieningstijden": "Op aanvraag van de klant.",
            "procedures": {
                "procedure_1_toegang": [
                    {"stap": 1, "titel": "Rit aanvragen", "beschrijving": f"Rit aanvragen bij {zone.get('centraal_seinhuis')} naar de bedieningssporen van {loc['naam']}."},
                    {"stap": 2, "titel": "Beveiliging verifiëren", "beschrijving": f"Beveiliging ({loc.get('beveiliging') or 'wisselligging en stopblokken'}) verifiëren en spoor controleren op vrije profielruimte."},
                    {"stap": 3, "titel": "Plaatsen wagens", "beschrijving": "Wagens plaatsen op aangewezen spoor, afkoppelen en immobiliseren met schroefremmen/spieën."}
                ],
                "procedure_3_verlaten": [
                    {"stap": 1, "titel": "Koppelen & Beveiliging", "beschrijving": "Wagens controleren, koppelen en alle immobilisatiemiddelen verwijderen."},
                    {"stap": 2, "titel": "Toelating vertrek", "beschrijving": f"Toelating voor de terugrit aanvragen bij {zone.get('centraal_seinhuis')}."},
                    {"stap": 3, "titel": "Vertrek naar bundel", "beschrijving": f"De beweging rijdt via het toegangsspoor terug naar {moederbundel.get('naam')}."}
                ]
            }
        }

    # Aggregate contacts hierarchically
    all_realtime_contacts = []
    # Level 1: Operator
    for c in operator.get("contacten", []):
        all_realtime_contacts.append({**c, "niveau": "Niveau 1: Operator (DB Cargo)"})
    # Level 3: Lokale Dispatch voor DEZE zone
    if zone.get("local_dispatch"):
        all_realtime_contacts.append({**zone["local_dispatch"], "niveau": f"Niveau 3: Lokale Dispatch ({zone.get('naam')})"})
    # Level 3: Seinhuis voor DEZE zone
    for c in zone.get("seinhuis_contacten", []):
        all_realtime_contacts.append({**c, "niveau": f"Niveau 3: Seinhuis ({zone.get('centraal_seinhuis')})"})
    # Level 3: Havenautoriteit
    if zone.get("havenautoriteit"):
        ha = zone["havenautoriteit"]
        all_realtime_contacts.append({"dienst": ha["naam"], "rol": "Havenautoriteit", "telefoon": f"{ha['telefoon']} ({ha['vhf_kanalen']})", "niveau": "Niveau 3: Zone Haven"})
    # Level 5: Terminal
    for c in terminal.get("contacten_klant", []):
        all_realtime_contacts.append({**c, "niveau": f"Niveau 5: Terminal ({terminal['naam']})"})

    # Aggregate emergency contacts
    all_noodcontacten = []
    for c in operator.get("noodcontacten", []):
        all_noodcontacten.append({**c, "niveau": "Niveau 1: Landelijk / Operator"})
    if regio.get("permanentie_ito"):
        all_noodcontacten.append({"dienst": "Permanentie I-TO Infrabel Area NW", "rol": "Infrabel Noodopvolging", "telefoon": regio["permanentie_ito"], "niveau": f"Niveau 2: Regio {regio['naam']}"})

    # Aggregate risks
    all_risicos = []
    for r in operator.get("algemene_veiligheidsregels", []):
        all_risicos.append({"type": "Bedrijfsvoorschrift", "omschrijving": r, "bron": "Niveau 1: DB Cargo Belgium"})
    for r in zone.get("zone_risicos", []):
        all_risicos.append({"type": "Zonerisico", "omschrijving": r, "bron": f"Niveau 3: Zone {zone.get('naam')}"})
    for r in terminal.get("specifieke_risicos", []):
        all_risicos.append({"type": "Terminal-specifiek risico", "omschrijving": r, "bron": f"Niveau 5: {terminal.get('naam')}"})

    # Terminal spooroverzicht resolution
    term_tracks_info = LEVEL_5_TERMINAL_TRACK_OVERVIEWS.get(terminal["id"])
    if not term_tracks_info and loc_summary and loc_summary.get("spoor_details"):
        term_tracks_info = {
            "hellingsgraad": loc_summary.get("helling") or "0-1 mm/m (vlak)",
            "helling_waarschuwing": loc_summary.get("helling_waarschuwing"),
            "sporen": loc_summary["spoor_details"]
        }
    if not term_tracks_info:
        # Fallback dynamic generator
        term_tracks_info = {
            "hellingsgraad": "0-1 mm/m (vlak)",
            "helling_waarschuwing": None,
            "sporen": [
                {"spoor": terminal.get("infrastructuur", {}).get("terminal_sporen", "Bedieningsspoor"),
                 "bestemming": terminal["naam"],
                 "bovenleiding": "Nee",
                 "ltl": "Nader te bepalen",
                 "lol": "Nader te bepalen",
                 "helling": "0-1 mm/m (vlak)",
                 "doodspoor": "Ja",
                 "opmerkingen": terminal.get("infrastructuur", {}).get("beveiliging_infrabel", "Standaard beveiliging")}
            ]
        }
    
    if "infrastructuur" in terminal:
        terminal["infrastructuur"]["spooroverzicht"] = term_tracks_info["sporen"]
        terminal["infrastructuur"]["hellingsgraad"] = term_tracks_info["hellingsgraad"]
        terminal["infrastructuur"]["helling_waarschuwing"] = term_tracks_info["helling_waarschuwing"]

    assembled_bi = {
        "terminal_id": terminal["id"],
        "metadata": {
            "documentcode": terminal["documentcode"],
            "titel": f"Bedieningsinstructie {terminal['naam']}",
            "terminal_naam": terminal["naam"],
            "moederbundel_naam": moederbundel.get("naam", ""),
            "zone_naam": zone.get("naam", ""),
            "regio_naam": regio.get("naam", ""),
            "huidige_versie": terminal["huidige_versie"],
            "versie_datum": terminal["versie_datum"],
            "auteurs": terminal["auteurs"],
            "autorisatie_functionaris": operator["autorisatie_functionaris"],
            "autorisatie_ingangsdatum": operator["autorisatie_ingangsdatum"],
            "goedkeuring_systeem": operator["goedkeuring_systeem"],
            "bron_referentie": terminal["bron_referentie"],
            "gebruikersgroep": operator["gebruikersgroep"]
        },
        "hierarchie_levels": {
            "level_1_operator": {"naam": operator["naam"], "code": operator["id"]},
            "level_2_regio": {"naam": regio["naam"], "code": regio["id"]},
            "level_3_zone": {"naam": zone["naam"], "code": zone["id"], "seinhuis": zone.get("centraal_seinhuis")},
            "level_4_moederbundel": {"naam": moederbundel["naam"], "code": moederbundel["id"], "ppgi": moederbundel.get("ppgi_referentie")},
            "level_5_terminal": {"naam": terminal["naam"], "code": terminal["id"]}
        },
        "versiebeheer": terminal.get("vorige_versies", []),
        "contactpersonen": {
            "realtime": all_realtime_contacts,
            "calamiteiten": all_noodcontacten
        },
        "installaties": {
            "situering": {
                "adres": terminal["adres"],
                "bereikbaarheid": terminal["bereikbaarheid"]
            },
            "moederbundel": {
                "naam": moederbundel.get("naam"),
                "ppgi_referentie": moederbundel.get("ppgi_referentie"),
                "ssp_referentie": moederbundel.get("ssp_referentie"),
                "beseind": moederbundel.get("beseind"),
                "seinen_info": moederbundel.get("seinen_info"),
                "bovenleiding_info": moederbundel.get("bovenleiding_info"),
                "tankinstallatie": moederbundel.get("tankinstallatie"),
                "parkeergelegenheid": moederbundel.get("parkeergelegenheid"),
                "sporen": moederbundel.get("bundel_sporen", []),
                "spooroverzicht": moederbundel.get("spooroverzicht", []),
                "overwegen": moederbundel.get("overwegen_tracé", [])
            },
            "terminal": terminal.get("infrastructuur", {})
        },
        "veiligheid_en_risicos": all_risicos,
        "plaatselijke_regelgeving": {
            "snelheden": {
                "bundel": zone.get("zone_snelheden", {}).get("havenlijnen", "Max 20 km/u"),
                "aansluiting": zone.get("zone_snelheden", {}).get("aansluitingen", "Max 10 km/u"),
                "laadkade": zone.get("zone_snelheden", {}).get("kaden", "Stapvoets")
            },
            "bedieningstijden": terminal.get("bedieningstijden", "24/7 op aanvraag"),
            "immobilisatie": "Minimum 6 ‰ hellingswaarde hanteren bij aangekondigd stormweer. Voertuigen onderling gekoppeld.",
            "remproeven": "Volledige remproef na samenstelling, vereenvoudigde remproef na afhaling/aangroei."
        },
        "infrastructuur": terminal.get("infrastructuur", {}),
        "procedures": terminal.get("procedures", {})
    }
    return assembled_bi


# ============================================================
# PPGI vs BI REVIEWER & AUDIT PROPOSAL ENGINE
# ============================================================
PPGI_REVIEW_PROPOSALS = [
    {
        "id": "PROP-2026-001",
        "titel": "Formalisering van 3 afzonderlijke procedures C-RO (spoor 872)",
        "urgentie": "HOOG",
        "urgentie_badge": "danger",
        "bron_document": "PP-321-Brugge (Zeebrugge Zuidelijk Insteekdok, Versie 37.0 - 17/10/2025)",
        "bron_sectie": "Rubriek 1.3.3.2: Bediening SA C-RO, blz. 30-32 (wijziging v36.0 & v37.0)",
        "niveau": "Niveau 5: Terminal (CRO Brittaniadok)",
        "huidige_waarde_bi": "De huidige BI v2.2 combineert de toegang en uithaling in een algemeen stappenplan, maar benoemt de specifieke tussentijdse rangeringen op spoor 872 niet als formele procedure.",
        "voorgestelde_waarde_ppgi": "Infrabel schrijft in v37.0 strikt 3 afzonderlijke procedures voor: 1. Toegang tot SA C-RO, 2. Rangering van/naar C-RO tot op spoor 872, 3. Verlaten van SA C-RO.",
        "motivering": "Na een veiligheidsincident op spoor 872 heeft Infrabel in v36.0 en v37.0 de rangeringen formeel gereglementeerd. De BI moet hier 100% mee stroken om sancties of onveilige situaties te vermijden.",
        "status": "Aanbevolen voor implementatie in v2.3",
        "toegepast": False
    },
    {
        "id": "PROP-2026-002",
        "titel": "Rijverbod naar Ramskapelle tijdens rangeringen spoor 872",
        "urgentie": "HOOG",
        "urgentie_badge": "danger",
        "bron_document": "PP-321-Brugge Versie 37.0 (17/10/2025)",
        "bron_sectie": "Rubriek 1.3.3.2, blz. 32",
        "niveau": "Niveau 5: Terminal (CRO Brittaniadok)",
        "huidige_waarde_bi": "Geen expliciet verbod op gelijktijdige ritten van/naar Ramskapelle vermeld in Hoofdstuk 5 of 7.",
        "voorgestelde_waarde_ppgi": "Voeg verplichte waarschuwing toe: 'Opgelet! Tijdens het uitvoeren van rangeringen van/naar C-RO tot op spoor 872 zijn ritten van en naar Bundel Ramskapelle niet toegelaten.' En: 'De rangering moet altijd beëindigd worden op de spooraansluiting, NOOIT op het spoor 872.'",
        "motivering": "Essentiële Infrabel-veiligheidsclausule om flankaanrijdingen en onbedoelde rijweginschakelingen te voorkomen.",
        "status": "Aanbevolen voor implementatie in v2.3",
        "toegepast": False
    },
    {
        "id": "PROP-2026-003",
        "titel": "Verplichte Siemensslot hervergrendeling (naar rechts draaien)",
        "urgentie": "MEDIUM",
        "urgentie_badge": "warning",
        "bron_document": "PP-321-Brugge Versie 37.0",
        "bron_sectie": "Rubriek 1.3.3.2, Stappenplan blz. 31 & 32",
        "niveau": "Niveau 4: Moederbundel Ramskapelle & Niveau 5",
        "huidige_waarde_bi": "BI vermeldt 'sleutel 321 terug vergrendelen in slotkast'.",
        "voorgestelde_waarde_ppgi": "Specificeer exact: 'Sleutel 321 terugplaatsen in het Siemensslot en naar RECHTS draaien. Dit vergrendelt de sleutel, waarna Blok 7 het slot 321FR terugkrijgt.'",
        "motivering": "Voorkomt dat machinisten of rangeerders de sleutel insteken zonder naar rechts te draaien, waardoor Blok 7 de seinvergrendeling niet kan vrijgeven.",
        "status": "Aanbevolen voor implementatie in v2.3",
        "toegepast": False
    },
    {
        "id": "PROP-2026-004",
        "titel": "Toevoeging officiële Mailbox Blok 7 & Slottelefoons POC",
        "urgentie": "MEDIUM",
        "urgentie_badge": "warning",
        "bron_document": "PP-321-Brugge Versie 34.0 & 35.0",
        "bron_sectie": "Rubriek 1.4.1 & 1.9, blz. 4 & 48",
        "niveau": "Niveau 3: Zone Zeebrugge (Gedeeld voor ALLE BI's)",
        "huidige_waarde_bi": "Alleen vaste telefoonnummers van Blok 7 opgenomen; geen e-mailadres voor formele wagenoverdrachten.",
        "voorgestelde_waarde_ppgi": "Toevoegen van mailbox 'rdc.nw.blok7@infrabel.be' en specifieke POC voor slotcommunicatie aan Niveau 3 brongegevens.",
        "motivering": "Infrabel eist dat schriftelijke meldingen en documenten over wagenoverdracht (template bijlage 1.11) digitaal worden verzonden.",
        "status": "Aanbevolen voor implementatie op Zoneniveau",
        "toegepast": False
    },
    {
        "id": "PROP-2026-005",
        "titel": "Opname Ontspoortong 10R bij sein ND-R.7",
        "urgentie": "INFO",
        "urgentie_badge": "info",
        "bron_document": "PP-321-Brugge Versie 37.0",
        "bron_sectie": "Rubriek 1.3.3.2, blz. 30",
        "niveau": "Niveau 4: Moederbundel Ramskapelle",
        "huidige_waarde_bi": "Alleen stuitklamp 321 vermeld als beveiligingstoestel.",
        "voorgestelde_waarde_ppgi": "Infrastructuurfiche aanvullen met: 'Tussen groot stopsein ND-R.7 en OW15, L202B, ligt ontspoortong 10R.'",
        "motivering": "Verhoogt het situatiebewustzijn van treinbestuurders bij het naderen van sein ND-R.7 bij de terugrit.",
        "status": "Aanbevolen voor implementatie op Moederbundelniveau",
        "toegepast": False
    }
]
