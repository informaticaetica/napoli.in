ZONES = {
    'centro-storico': (
        'Napoli', 'Centro storico', 'Spaccanapoli, musei e vicoli', 'Spaccanapoli, museums and narrow lanes',
        'Ideale per la prima visita: musei, pizzerie e chiese si raggiungono a piedi. Nei vicoli più frequentati verifica il rumore serale e la presenza di un ascensore.',
        'Ideal for a first visit: museums, pizzerias and churches are within walking distance. On busier lanes, check evening noise and whether there is a lift.',
        'Metro Dante, Museo e Università', 'Dante, Museo and Università metro stations'),
    'chiaia': (
        'Napoli', 'Chiaia e Lungomare', 'Passeggiate sul mare', 'Seafront walks',
        'Scegli Chiaia per il Lungomare, le boutique e una passeggiata verso Castel dell’Ovo. Controlla la distanza reale dalla fermata più vicina se prevedi di spostarti spesso.',
        'Choose Chiaia for the waterfront, boutiques and walks towards Castel dell’Ovo. Check walking distances to the nearest stop if you plan to explore by public transport.',
        'Metro Piazza Amedeo e Chiaia', 'Piazza Amedeo and Chiaia metro stations'),
    'vomero': (
        'Napoli', 'Vomero', 'Panorami e quartiere residenziale', 'Views and a residential atmosphere',
        'Una base in collina, tra negozi di quartiere e panorami da Castel Sant’Elmo. Per le uscite serali consulta gli orari delle funicolari.',
        'A hilltop base with local shops and views from Castel Sant’Elmo. Check funicular schedules for late evenings.',
        'Metro Vanvitelli e funicolari', 'Vanvitelli metro station and funiculars'),
    'pozzuoli': (
        'Dintorni', 'Pozzuoli', 'Porto, archeologia e Campi Flegrei', 'Harbour, archaeology and the Phlegraean Fields',
        'Una base per il Rione Terra e i Campi Flegrei. Per Procida e Ischia verifica partenze, porto di imbarco e orari dei traghetti.',
        'A base for Rione Terra and the Phlegraean Fields. For Procida and Ischia, check ferry departures, terminals and schedules.',
        'Cumana e Linea 2', 'Cumana railway and Line 2'),
    'sorrento': (
        'Dintorni', 'Sorrento', 'Penisola sorrentina e gite nel golfo', 'Sorrento Peninsula and trips around the bay',
        'Comoda per alternare il centro, Marina Grande e gite nel golfo. Se arrivi con bagagli informati su scale, dislivelli e accesso alla struttura.',
        'A convenient base for the town centre, Marina Grande and trips around the bay. If travelling with luggage, ask about steps, slopes and access to your stay.',
        'Treno EAV e collegamenti marittimi stagionali', 'EAV railway and seasonal ferry services'),
}

HOSTS = {
    'casa-decumani': {
        'name': 'Casa Decumani', 'zone': 'centro-storico', 'demo': True,
        'type': ('Appartamento', 'Apartment'), 'capacity': 4,
        'summary': ('Una base nei vicoli per esplorare Napoli a piedi.', 'A base in the old lanes for exploring Naples on foot.'),
        'amenities': ('Wi-Fi, cucina, aria condizionata', 'Wi-Fi, kitchen, air conditioning'),
        'access': ('Secondo piano senza ascensore, 35 gradini.', 'Second floor with no lift, 35 steps.'),
        'checkin': ('15:00–20:00', '3–8 pm'), 'area': 'Decumani, Napoli',
        'rules': ('Vietato fumare.', 'No smoking.'),
        'cin': '', 'contact': '', 'photo': '', 'photo_source': '', 'photo_alt': ('', ''),
    },
}

OFFERS = {
    'tre-notti': {
        'host': 'casa-decumani', 'demo': True,
        'title': ('Tre notti nei Decumani', 'Three nights in the Decumani'),
        'price': ('€240 totali per 2 ospiti', '€240 total for 2 guests'),
        'period': ('Valida per soggiorni dal 10 al 31 marzo 2027', 'For stays from 10 to 31 March 2027'),
        'terms': ('Minimo 3 notti, pulizia inclusa, tassa di soggiorno esclusa.', 'Minimum 3 nights, cleaning included, city tax excluded.'),
        'expires': '2027-03-20',
    },
}

ZONE_PHOTOS = {'centro-storico': 'https://commons.wikimedia.org/wiki/File:Sommer%2C_Giorgio_%281834-1914%29_-_Napoli_-_Strada.jpg',
 'chiaia': 'https://commons.wikimedia.org/wiki/File:Sommer%2C_Giorgio_%281834-1914%29_-_n._1120_-_Riviera_di_Chiaia_%28Napoli%29.jpg',
 'pozzuoli': 'https://commons.wikimedia.org/wiki/File:1170._Pozzuoli._Panorama_-_btv1b53264313w.jpg',
 'sorrento': 'https://commons.wikimedia.org/wiki/File:Sommer%2C_Giorgio_%281834-1914%29_-_n._5556_-_Sorrento_-_Marina_coll%27Albergo_Tramontano.jpg',
 'vomero': 'https://commons.wikimedia.org/wiki/File:Napoli%2C_Funicolare_al_Vomero.jpg'}
