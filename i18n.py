# Playpost language homepages. Executed inside build.py's namespace (exec),
# so it can use: BASE, GAMES, CATS, BY_SLUG, picks, newest, ours, card, mcard,
# thumb_img, slugify, esc, page, write, games_js.
# Game names/descriptions stay English (most daily games are in English);
# all UI, headings, FAQ, meta and search terms are localized per language.

LANG_ORDER = ["de", "es", "hi", "pt", "fr", "it", "nl", "ja"]

LANGS = {
"de": {
 "locale": "de_DE",
 "title": "Tägliche Spiele kostenlos — Alle Daily Games | Playpost Daily",
 "desc": "{n} kostenlose tägliche Spiele an einem Ort: Worträtsel, Geografie-Spiele, Logikspiele und kostenlose Browsergames. Ein Rätsel pro Tag, ohne Download.",
 "keywords": "tägliche Spiele, daily games, kostenlose Browsergames, Worträtsel, Rätsel des Tages, Spiele ohne Download, Handyspiele kostenlos",
 "h1": "Playpost Daily.<br>Kostenlose tägliche Spiele.",
 "hero": "{n} kostenlose tägliche Spiele an einem Ort — Worträtsel, Geografie, Spiele mit seltenen Antworten, Sporträtsel und mehr. Jeden Tag ein neues Rätsel, ohne Download und ohne Anmeldung. Neue Spiele erscheinen täglich um 6 Uhr Pacific Time.",
 "note_en": "Hinweis: Die meisten täglichen Spiele sind auf Englisch, deshalb bleiben Spielnamen und Beschreibungen auf Englisch.",
 "search_ph": "Tägliche Spiele suchen… z. B. Wordle, Geografie, Film",
 "surprise": "🎲 Überrasch mich", "phone_btn": "Handyspiele ansehen",
 "search_results": "Suchergebnisse", "found": "{n} Spiel(e) gefunden",
 "none": "Keine Treffer — versuch eine Kategorie wie Wort, Geografie oder Film.",
 "sponsored_ours": "Gesponsert — unser Spiel", "play_today": "Milepost heute spielen",
 "about_game": "Über das Spiel",
 "welcome": "Willkommen zurück — spiel weiter", "welcome_note": "Spiele, die du zuletzt über Playpost gespielt hast.",
 "because": "Weil du gespielt hast", "because_note": "Mehr aus derselben Rubrik, frisches Rätsel wartet.",
 "favs": "Deine Favoriten", "favs_note": "Spiele, die du mit dem Herz gespeichert hast.",
 "browse_cat": "Kategorien entdecken", "browse_note": "Wähl eine Rubrik. Jedes Spiel ist kostenlos und startet täglich neu.",
 "drop_h": "Der Drop von heute", "next_drop": "Nächster Drop in",
 "drop_note": "Neue Spiele täglich um 6 Uhr Pacific Time. Fünf Tipps für heute:",
 "trending": "Im Trend", "full_chart": "Ganze Liste →",
 "all_games": "Alle Spiele", "phone_friendly": "📱 Handyfreundlich",
 "most_played": "Meistgespielt", "most_upvoted": "Beste Bewertungen", "newest_sort": "Neueste",
 "trend_note": "Nach echten Spielstarts über Playpost sortiert — die Zähler sind ehrlich und die Liste ist noch jung.",
 "cant_pick": "Kannst dich nicht entscheiden? Überrasch mich 🎲",
 "cant_pick_p": "Ein Tipp, ein zufälliges tägliches Spiel. Dein neues Morgenritual könnte hier warten.",
 "popular": "Beliebte Suchen",
 "pop_links": ["Beste tägliche Spiele", "Spiele wie Wordle", "Spiele wie Krillion", "Handyspiele", "Chromebook-Spiele", "KI-Spiele", "Fünf-Minuten-Spiele"],
 "picks": "Auswahl der Redaktion", "picks_note": "Die täglichen Spiele, die wir Freunden zuerst empfehlen würden.",
 "browse_section": "Nach Rubrik stöbern", "daily_games": "tägliche Spiele",
 "newest_h": "Neueste", "newest_note": "Frisch in der Sammlung.", "browse_all": "Alle ansehen →",
 "faq_h": "Fragen und Antworten",
 "faq": [("Was ist ein tägliches Spiel?", "Ein tägliches Spiel gibt allen jeden Tag dasselbe Rätsel und startet dann neu. Wordle ist das berühmte Beispiel. Weil alle dasselbe Rätsel spielen, lassen sich Punktzahlen leicht vergleichen und teilen — und es dauert nur Minuten."),
         ("Sind alle Spiele auf Playpost kostenlos?", "Ja. Jedes hier gelistete Spiel kann kostenlos im Browser gespielt werden, ohne Download. Einige bieten auf ihrer eigenen Seite optionale Extras an."),
         ("Brauche ich ein Konto?", "Nicht für Playpost — hier gibt es nichts zum Anmelden. Einige gelistete Spiele (LinkedIn, manche der New York Times) verlangen auf ihrer Seite ein kostenloses Konto."),
         ("Wann starten die Rätsel neu?", "Jedes Spiel hat seinen eigenen Zeitplan — die meisten starten um Mitternacht in ihrer Heimat-Zeitzone, sodass fast jeden Morgen ein frisches Rätsel wartet."),
         ("Wie lasse ich mein tägliches Spiel eintragen?", "Der Eintrag ist kostenlos. Sende uns über die Einreichungsseite den Link, eine kurze Beschreibung und die Kategorie deines Spiels.")],
 "submit_h": "Hast du ein tägliches Spiel gemacht?",
 "submit_p": "Trage es kostenlos auf Playpost ein und zeige es Menschen, die jeden Morgen ein Rätsel spielen.",
 "submit_btn": "Spiel einreichen",
 "play": "Spielen ↗", "min": "Min.", "plays": "Spiele",
 "input": {"phone": "Handyfreundlich", "keyboard": "Tastatur", "both": "Handy + Tastatur"},
 "cats": {"Word": "Worträtsel", "Geography": "Geografie", "Logic": "Logik", "Movies and music": "Film & Musik", "Sports": "Sport", "Trivia and guessing": "Quiz & Raten", "Rare answers": "Seltene Antworten", "Fandom": "Fandom", "Arcade": "Arcade"},
},
"es": {
 "locale": "es_ES",
 "title": "Juegos diarios gratis — Todos los Daily Games | Playpost Daily",
 "desc": "{n} juegos diarios gratuitos en un solo lugar: puzles de palabras, geografía, lógica y juegos gratis en el navegador. Un puzle al día, sin descargar.",
 "keywords": "juegos diarios, daily games, juegos gratis, puzle del día, juegos de palabras, juegos sin descargar, juegos para móvil gratis",
 "h1": "Playpost Daily.<br>Juegos diarios gratis.",
 "hero": "{n} juegos diarios gratuitos en un solo lugar: puzles de palabras, geografía, juegos de respuestas raras, deportes y más. Un puzle al día, sin descargar y sin registrarte. Los juegos nuevos llegan cada día a las 6 a. m. hora del Pacífico.",
 "note_en": "Nota: la mayoría de los juegos diarios están en inglés, por eso los nombres y descripciones se mantienen en inglés.",
 "search_ph": "Busca juegos diarios… prueba Wordle, geografía, cine",
 "surprise": "🎲 Sorpréndeme", "phone_btn": "Ver juegos para móvil",
 "search_results": "Resultados de búsqueda", "found": "{n} juego(s) encontrado(s)",
 "none": "Sin resultados: prueba una categoría como palabras, geografía o cine.",
 "sponsored_ours": "Patrocinado — nuestro juego", "play_today": "Jugar a Milepost hoy",
 "about_game": "Sobre el juego",
 "welcome": "Bienvenido de nuevo — sigue jugando", "welcome_note": "Juegos que jugaste hace poco desde Playpost.",
 "because": "Porque jugaste a", "because_note": "Más de la misma sección, con un puzle nuevo esperando.",
 "favs": "Tus favoritos", "favs_note": "Juegos que guardaste con el corazón.",
 "browse_cat": "Explorar categorías", "browse_note": "Elige una sección. Todos los juegos son gratis y se reinician cada día.",
 "drop_h": "El lanzamiento de hoy", "next_drop": "Próximo lanzamiento en",
 "drop_note": "Juegos nuevos cada día a las 6 a. m. hora del Pacífico. Cinco recomendaciones para hoy:",
 "trending": "Tendencias", "full_chart": "Lista completa →",
 "all_games": "Todos los juegos", "phone_friendly": "📱 Para móvil",
 "most_played": "Más jugados", "most_upvoted": "Mejor valorados", "newest_sort": "Más nuevos",
 "trend_note": "Ordenado por partidas reales desde Playpost: los contadores son honestos y la lista aún es joven.",
 "cant_pick": "¿No te decides? Sorpréndeme 🎲",
 "cant_pick_p": "Un toque, un juego diario al azar. Tu nuevo ritual de mañana podría estar aquí.",
 "popular": "Búsquedas populares",
 "pop_links": ["Mejores juegos diarios", "Juegos como Wordle", "Juegos como Krillion", "Juegos para móvil", "Juegos para Chromebook", "Juegos con IA", "Juegos de cinco minutos"],
 "picks": "Selección de la redacción", "picks_note": "Los juegos diarios que recomendaríamos primero a un amigo.",
 "browse_section": "Explorar por sección", "daily_games": "juegos diarios",
 "newest_h": "Novedades", "newest_note": "Recién llegados a la colección.", "browse_all": "Ver todos →",
 "faq_h": "Preguntas frecuentes",
 "faq": [("¿Qué es un juego diario?", "Un juego diario da a todo el mundo el mismo puzle una vez al día y luego se reinicia. Wordle es el ejemplo famoso. Como todos juegan el mismo puzle, las puntuaciones se comparan fácilmente y solo lleva unos minutos."),
         ("¿Todos los juegos de Playpost son gratis?", "Sí. Todos los juegos de esta lista se pueden jugar gratis en el navegador, sin descargar nada. Algunos ofrecen extras opcionales en su propio sitio."),
         ("¿Necesito una cuenta?", "No para Playpost: aquí no hay nada a lo que registrarse. Algunos juegos (LinkedIn, algunos del New York Times) piden su propia cuenta gratuita."),
         ("¿Cuándo se reinician los puzles?", "Cada juego sigue su propio horario: la mayoría se reinicia a medianoche en su zona horaria, así que casi cada mañana hay un puzle nuevo."),
         ("¿Cómo incluyo mi juego diario?", "La inclusión es gratuita. Envíanos el enlace, una descripción breve y la categoría de tu juego desde la página de envío.")],
 "submit_h": "¿Has creado un juego diario?",
 "submit_p": "Inclúyelo gratis en Playpost y muéstralo a personas que juegan un puzle cada mañana.",
 "submit_btn": "Enviar tu juego",
 "play": "Jugar ↗", "min": "min", "plays": "partidas",
 "input": {"phone": "Para móvil", "keyboard": "Teclado", "both": "Móvil + teclado"},
 "cats": {"Word": "Palabras", "Geography": "Geografía", "Logic": "Lógica", "Movies and music": "Cine y música", "Sports": "Deportes", "Trivia and guessing": "Trivia y adivinanzas", "Rare answers": "Respuestas raras", "Fandom": "Fandom", "Arcade": "Arcade"},
},
"hi": {
 "locale": "hi_IN",
 "title": "रोज़ के मुफ़्त डेली गेम्स — सभी एक जगह | Playpost Daily",
 "desc": "{n} मुफ़्त डेली गेम्स एक ही जगह: शब्द पहेली, भूगोल, तर्क और ब्राउज़र गेम्स। रोज़ एक नई पहेली, बिना डाउनलोड, बिना साइन-अप।",
 "keywords": "डेली गेम्स, रोज के गेम, मुफ्त गेम, शब्द पहेली, daily games, free games, बिना डाउनलोड गेम, मोबाइल गेम",
 "h1": "Playpost Daily.<br>मुफ़्त डेली गेम्स।",
 "hero": "{n} मुफ़्त डेली गेम्स एक ही जगह — शब्द पहेलियाँ, भूगोल, दुर्लभ-उत्तर वाले गेम, खेल-कूद और बहुत कुछ। रोज़ एक पहेली, बिना डाउनलोड और बिना साइन-अप। नए गेम हर रोज़ सुबह 6 बजे पैसिफिक समय पर जुड़ते हैं।",
 "note_en": "नोट: ज़्यादातर डेली गेम्स अंग्रेज़ी में हैं, इसलिए गेम के नाम और विवरण अंग्रेज़ी में रखे गए हैं।",
 "search_ph": "डेली गेम खोजो… जैसे Wordle, भूगोल, फ़िल्म",
 "surprise": "🎲 मुझे चौंकाओ", "phone_btn": "मोबाइल गेम देखो",
 "search_results": "खोज परिणाम", "found": "{n} गेम मिले",
 "none": "कोई गेम नहीं मिला — शब्द, भूगोल या फ़िल्म जैसी श्रेणी आज़माओ।",
 "sponsored_ours": "प्रायोजित — हमारा गेम", "play_today": "आज का Milepost खेलो",
 "about_game": "गेम के बारे में",
 "welcome": "वापसी पर स्वागत है — फिर से खेलो", "welcome_note": "वे गेम जो तुमने हाल में Playpost से खेले।",
 "because": "क्योंकि तुमने खेला", "because_note": "उसी श्रेणी के और गेम, नई पहेली तैयार है।",
 "favs": "तुम्हारे पसंदीदा", "favs_note": "दिल वाले बटन से सहेजे गए गेम।",
 "browse_cat": "श्रेणियाँ देखो", "browse_note": "एक श्रेणी चुनो। हर गेम मुफ़्त है और रोज़ नया होता है।",
 "drop_h": "आज का ड्रॉप", "next_drop": "अगला ड्रॉप",
 "drop_note": "नए गेम हर रोज़ सुबह 6 बजे पैसिफिक समय पर। आज के पाँच चुने हुए गेम:",
 "trending": "ट्रेंडिंग", "full_chart": "पूरी सूची →",
 "all_games": "सभी गेम", "phone_friendly": "📱 मोबाइल-फ़्रेंडली",
 "most_played": "सबसे ज़्यादा खेले गए", "most_upvoted": "सबसे ज़्यादा पसंद", "newest_sort": "नए",
 "trend_note": "Playpost से असली प्ले के आधार पर क्रम — गिनती ईमानदार है और सूची अभी नई है।",
 "cant_pick": "चुन नहीं पा रहे? मुझे चौंकाओ 🎲",
 "cant_pick_p": "एक टैप, एक रैंडम डेली गेम। तुम्हारी नई सुबह की आदत यहीं छिपी हो सकती है।",
 "popular": "लोकप्रिय खोजें",
 "pop_links": ["सबसे अच्छे डेली गेम्स", "Wordle जैसे गेम", "Krillion जैसे गेम", "मोबाइल गेम", "Chromebook गेम", "AI से बने गेम", "पाँच मिनट के गेम"],
 "picks": "संपादक की पसंद", "picks_note": "वे डेली गेम्स जो हम दोस्त को सबसे पहले सुझाएँगे।",
 "browse_section": "श्रेणी के अनुसार देखो", "daily_games": "डेली गेम्स",
 "newest_h": "नए गेम", "newest_note": "संग्रह में ताज़ा जुड़े।", "browse_all": "सभी देखो →",
 "faq_h": "सवाल-जवाब",
 "faq": [("डेली गेम क्या होता है?", "डेली गेम में हर किसी को रोज़ एक ही पहेली मिलती है, फिर वह रीसेट हो जाती है। Wordle इसका मशहूर उदाहरण है। सब एक ही पहेली खेलते हैं, इसलिए स्कोर की तुलना आसान होती है और समय भी सिर्फ़ कुछ मिनट लगता है।"),
         ("क्या Playpost के सभी गेम मुफ़्त हैं?", "हाँ। यहाँ सूचीबद्ध हर गेम ब्राउज़र में मुफ़्त खेला जा सकता है, बिना डाउनलोड। कुछ गेम अपनी साइट पर वैकल्पिक पेड चीज़ें देते हैं।"),
         ("क्या मुझे अकाउंट चाहिए?", "Playpost के लिए नहीं — यहाँ साइन-अप जैसा कुछ नहीं है। कुछ गेम (LinkedIn, कुछ New York Times वाले) अपनी साइट पर मुफ़्त अकाउंट माँगते हैं।"),
         ("पहेलियाँ कब रीसेट होती हैं?", "हर गेम का अपना समय है — ज़्यादातर अपने समय-क्षेत्र की आधी रात को रीसेट होते हैं, इसलिए लगभग हर सुबह नई पहेली मिलती है।"),
         ("अपना डेली गेम कैसे सूचीबद्ध करूँ?", "सूचीबद्ध करना मुफ़्त है। सबमिट पेज से अपने गेम का लिंक, छोटा विवरण और श्रेणी भेजो।")],
 "submit_h": "क्या तुमने डेली गेम बनाया है?",
 "submit_p": "उसे Playpost पर मुफ़्त सूचीबद्ध करो और उन लोगों तक पहुँचाओ जो हर सुबह पहेली खेलते हैं।",
 "submit_btn": "अपना गेम भेजो",
 "play": "खेलो ↗", "min": "मिनट", "plays": "प्ले",
 "input": {"phone": "मोबाइल-फ़्रेंडली", "keyboard": "कीबोर्ड", "both": "मोबाइल + कीबोर्ड"},
 "cats": {"Word": "शब्द", "Geography": "भूगोल", "Logic": "तर्क", "Movies and music": "फ़िल्म और संगीत", "Sports": "खेल-कूद", "Trivia and guessing": "सामान्य ज्ञान", "Rare answers": "दुर्लभ उत्तर", "Fandom": "फ़ैनडम", "Arcade": "आर्केड"},
},
"pt": {
 "locale": "pt_BR",
 "title": "Jogos diários grátis — Todos os Daily Games | Playpost Daily",
 "desc": "{n} jogos diários gratuitos em um só lugar: palavras, geografia, lógica e jogos grátis no navegador. Um desafio por dia, sem baixar nada.",
 "keywords": "jogos diários, daily games, jogos grátis, desafio do dia, jogos de palavras, jogos sem baixar, jogos para celular grátis",
 "h1": "Playpost Daily.<br>Jogos diários grátis.",
 "hero": "{n} jogos diários gratuitos em um só lugar: palavras, geografia, jogos de respostas raras, esportes e mais. Um desafio por dia, sem baixar e sem cadastro. Jogos novos chegam todo dia às 6h no horário do Pacífico.",
 "note_en": "Observação: a maioria dos jogos diários é em inglês, por isso os nomes e descrições ficam em inglês.",
 "search_ph": "Busque jogos diários… tente Wordle, geografia, cinema",
 "surprise": "🎲 Surpreenda-me", "phone_btn": "Ver jogos para celular",
 "search_results": "Resultados da busca", "found": "{n} jogo(s) encontrado(s)",
 "none": "Nada encontrado — tente uma categoria como palavras, geografia ou cinema.",
 "sponsored_ours": "Patrocinado — nosso jogo", "play_today": "Jogar o Milepost de hoje",
 "about_game": "Sobre o jogo",
 "welcome": "Bem-vindo de volta — continue jogando", "welcome_note": "Jogos que você jogou recentemente pelo Playpost.",
 "because": "Porque você jogou", "because_note": "Mais da mesma seção, com um desafio novo esperando.",
 "favs": "Seus favoritos", "favs_note": "Jogos salvos com o botão de coração.",
 "browse_cat": "Explorar categorias", "browse_note": "Escolha uma seção. Todos os jogos são grátis e reiniciam todo dia.",
 "drop_h": "O lançamento de hoje", "next_drop": "Próximo lançamento em",
 "drop_note": "Jogos novos todo dia às 6h no horário do Pacífico. Cinco dicas para hoje:",
 "trending": "Em alta", "full_chart": "Lista completa →",
 "all_games": "Todos os jogos", "phone_friendly": "📱 Para celular",
 "most_played": "Mais jogados", "most_upvoted": "Mais votados", "newest_sort": "Mais novos",
 "trend_note": "Ordenado por partidas reais vindas do Playpost — os contadores são honestos e a lista ainda é nova.",
 "cant_pick": "Não consegue escolher? Surpreenda-me 🎲",
 "cant_pick_p": "Um toque, um jogo diário aleatório. Seu novo ritual da manhã pode estar aqui.",
 "popular": "Buscas populares",
 "pop_links": ["Melhores jogos diários", "Jogos como Wordle", "Jogos como Krillion", "Jogos para celular", "Jogos para Chromebook", "Jogos com IA", "Jogos de cinco minutos"],
 "picks": "Escolhas da redação", "picks_note": "Os jogos diários que indicaríamos primeiro a um amigo.",
 "browse_section": "Explorar por seção", "daily_games": "jogos diários",
 "newest_h": "Novidades", "newest_note": "Recém-chegados à coleção.", "browse_all": "Ver todos →",
 "faq_h": "Perguntas frequentes",
 "faq": [("O que é um jogo diário?", "Um jogo diário dá a todo mundo o mesmo desafio uma vez por dia e depois reinicia. Wordle é o exemplo famoso. Como todos jogam o mesmo desafio, as pontuações são fáceis de comparar e leva só alguns minutos."),
         ("Todos os jogos do Playpost são grátis?", "Sim. Todos os jogos da lista podem ser jogados grátis no navegador, sem baixar nada. Alguns oferecem extras opcionais no próprio site."),
         ("Preciso de uma conta?", "Não para o Playpost — aqui não há cadastro. Alguns jogos (LinkedIn, alguns do New York Times) pedem conta gratuita no próprio site."),
         ("Quando os desafios reiniciam?", "Cada jogo segue seu próprio horário — a maioria reinicia à meia-noite no seu fuso, então quase toda manhã há um desafio novo."),
         ("Como incluo meu jogo diário?", "A inclusão é gratuita. Envie o link, uma descrição curta e a categoria do seu jogo pela página de envio.")],
 "submit_h": "Você criou um jogo diário?",
 "submit_p": "Inclua grátis no Playpost e mostre para pessoas que jogam um desafio toda manhã.",
 "submit_btn": "Enviar seu jogo",
 "play": "Jogar ↗", "min": "min", "plays": "partidas",
 "input": {"phone": "Para celular", "keyboard": "Teclado", "both": "Celular + teclado"},
 "cats": {"Word": "Palavras", "Geography": "Geografia", "Logic": "Lógica", "Movies and music": "Cinema e música", "Sports": "Esportes", "Trivia and guessing": "Trivia e palpites", "Rare answers": "Respostas raras", "Fandom": "Fandom", "Arcade": "Arcade"},
},
"fr": {
 "locale": "fr_FR",
 "title": "Jeux quotidiens gratuits — Tous les Daily Games | Playpost Daily",
 "desc": "{n} jeux quotidiens gratuits au même endroit : mots, géographie, logique et jeux gratuits dans le navigateur. Un puzzle par jour, sans téléchargement.",
 "keywords": "jeux quotidiens, daily games, jeux gratuits, puzzle du jour, jeux de mots, jeux sans téléchargement, jeux mobiles gratuits",
 "h1": "Playpost Daily.<br>Jeux quotidiens gratuits.",
 "hero": "{n} jeux quotidiens gratuits au même endroit : puzzles de mots, géographie, jeux de réponses rares, sport et plus. Un puzzle par jour, sans téléchargement ni inscription. De nouveaux jeux arrivent chaque jour à 6 h, heure du Pacifique.",
 "note_en": "Note : la plupart des jeux quotidiens sont en anglais, les noms et descriptions restent donc en anglais.",
 "search_ph": "Chercher un jeu quotidien… essaye Wordle, géographie, cinéma",
 "surprise": "🎲 Surprends-moi", "phone_btn": "Voir les jeux mobiles",
 "search_results": "Résultats de recherche", "found": "{n} jeu(x) trouvé(s)",
 "none": "Aucun résultat — essaye une catégorie comme mots, géographie ou cinéma.",
 "sponsored_ours": "Sponsorisé — notre jeu", "play_today": "Jouer au Milepost du jour",
 "about_game": "À propos du jeu",
 "welcome": "Bon retour — reprends la partie", "welcome_note": "Les jeux auxquels tu as joué récemment depuis Playpost.",
 "because": "Parce que tu as joué à", "because_note": "D'autres jeux de la même rubrique, un nouveau puzzle t'attend.",
 "favs": "Tes favoris", "favs_note": "Les jeux enregistrés avec le bouton cœur.",
 "browse_cat": "Explorer les catégories", "browse_note": "Choisis une rubrique. Tous les jeux sont gratuits et repartent chaque jour.",
 "drop_h": "La sortie du jour", "next_drop": "Prochaine sortie dans",
 "drop_note": "De nouveaux jeux chaque jour à 6 h, heure du Pacifique. Cinq choix pour aujourd'hui :",
 "trending": "Tendances", "full_chart": "Classement complet →",
 "all_games": "Tous les jeux", "phone_friendly": "📱 Adapté au mobile",
 "most_played": "Les plus joués", "most_upvoted": "Les mieux notés", "newest_sort": "Les plus récents",
 "trend_note": "Classé selon les parties réelles venues de Playpost — les compteurs sont honnêtes et le classement est encore jeune.",
 "cant_pick": "Tu n'arrives pas à choisir ? Surprends-moi 🎲",
 "cant_pick_p": "Un toucher, un jeu quotidien au hasard. Ton nouveau rituel du matin se cache peut-être ici.",
 "popular": "Recherches populaires",
 "pop_links": ["Meilleurs jeux quotidiens", "Jeux comme Wordle", "Jeux comme Krillion", "Jeux mobiles", "Jeux Chromebook", "Jeux créés avec l'IA", "Jeux de cinq minutes"],
 "picks": "Sélection de la rédaction", "picks_note": "Les jeux quotidiens que nous conseillerions d'abord à un ami.",
 "browse_section": "Explorer par rubrique", "daily_games": "jeux quotidiens",
 "newest_h": "Nouveautés", "newest_note": "Fraîchement arrivés dans la collection.", "browse_all": "Tout voir →",
 "faq_h": "Questions fréquentes",
 "faq": [("Qu'est-ce qu'un jeu quotidien ?", "Un jeu quotidien donne à tout le monde le même puzzle une fois par jour, puis repart à zéro. Wordle en est l'exemple célèbre. Comme tout le monde joue le même puzzle, les scores se comparent facilement et cela ne prend que quelques minutes."),
         ("Tous les jeux de Playpost sont-ils gratuits ?", "Oui. Tous les jeux listés ici se jouent gratuitement dans le navigateur, sans téléchargement. Certains proposent des options payantes sur leur propre site."),
         ("Ai-je besoin d'un compte ?", "Pas pour Playpost — il n'y a rien à créer ici. Quelques jeux (LinkedIn, certains du New York Times) demandent leur propre compte gratuit."),
         ("Quand les puzzles repartent-ils ?", "Chaque jeu suit son propre horaire — la plupart repartent à minuit dans leur fuseau, donc un nouveau puzzle t'attend presque chaque matin."),
         ("Comment faire lister mon jeu quotidien ?", "L'inscription est gratuite. Envoie-nous le lien, une courte description et la catégorie de ton jeu via la page d'envoi.")],
 "submit_h": "Tu as créé un jeu quotidien ?",
 "submit_p": "Inscris-le gratuitement sur Playpost et montre-le à des gens qui jouent un puzzle chaque matin.",
 "submit_btn": "Envoyer ton jeu",
 "play": "Jouer ↗", "min": "min", "plays": "parties",
 "input": {"phone": "Adapté au mobile", "keyboard": "Clavier", "both": "Mobile + clavier"},
 "cats": {"Word": "Mots", "Geography": "Géographie", "Logic": "Logique", "Movies and music": "Cinéma et musique", "Sports": "Sport", "Trivia and guessing": "Quiz et devinettes", "Rare answers": "Réponses rares", "Fandom": "Fandom", "Arcade": "Arcade"},
},
"it": {
 "locale": "it_IT",
 "title": "Giochi giornalieri gratuiti — Tutti i Daily Games | Playpost Daily",
 "desc": "{n} giochi giornalieri gratuiti in un unico posto: parole, geografia, logica e giochi gratis nel browser. Un puzzle al giorno, senza download.",
 "keywords": "giochi giornalieri, daily games, giochi gratis, puzzle del giorno, giochi di parole, giochi senza download, giochi per cellulare gratis",
 "h1": "Playpost Daily.<br>Giochi giornalieri gratuiti.",
 "hero": "{n} giochi giornalieri gratuiti in un unico posto: puzzle di parole, geografia, giochi di risposte rare, sport e altro. Un puzzle al giorno, senza download né registrazione. Nuovi giochi arrivano ogni giorno alle 6 ora del Pacifico.",
 "note_en": "Nota: la maggior parte dei giochi giornalieri è in inglese, quindi nomi e descrizioni restano in inglese.",
 "search_ph": "Cerca giochi giornalieri… prova Wordle, geografia, cinema",
 "surprise": "🎲 Sorprendimi", "phone_btn": "Vedi giochi per cellulare",
 "search_results": "Risultati della ricerca", "found": "{n} gioco/giochi trovato/i",
 "none": "Nessun risultato — prova una categoria come parole, geografia o cinema.",
 "sponsored_ours": "Sponsorizzato — il nostro gioco", "play_today": "Gioca al Milepost di oggi",
 "about_game": "Sul gioco",
 "welcome": "Bentornato — riprendi a giocare", "welcome_note": "Giochi a cui hai giocato di recente da Playpost.",
 "because": "Perché hai giocato a", "because_note": "Altri giochi della stessa sezione, con un nuovo puzzle pronto.",
 "favs": "I tuoi preferiti", "favs_note": "Giochi salvati con il pulsante cuore.",
 "browse_cat": "Esplora le categorie", "browse_note": "Scegli una sezione. Tutti i giochi sono gratis e si azzerano ogni giorno.",
 "drop_h": "L'uscita di oggi", "next_drop": "Prossima uscita tra",
 "drop_note": "Nuovi giochi ogni giorno alle 6 ora del Pacifico. Cinque scelte per oggi:",
 "trending": "Di tendenza", "full_chart": "Classifica completa →",
 "all_games": "Tutti i giochi", "phone_friendly": "📱 Per cellulare",
 "most_played": "Più giocati", "most_upvoted": "Più votati", "newest_sort": "Più recenti",
 "trend_note": "Ordinato in base alle partite reali da Playpost — i contatori sono onesti e la classifica è ancora giovane.",
 "cant_pick": "Non riesci a scegliere? Sorprendimi 🎲",
 "cant_pick_p": "Un tocco, un gioco giornaliero a caso. Il tuo nuovo rituale del mattino potrebbe essere qui.",
 "popular": "Ricerche popolari",
 "pop_links": ["Migliori giochi giornalieri", "Giochi come Wordle", "Giochi come Krillion", "Giochi per cellulare", "Giochi per Chromebook", "Giochi creati con l'IA", "Giochi da cinque minuti"],
 "picks": "Scelti dalla redazione", "picks_note": "I giochi giornalieri che consiglieremmo per primi a un amico.",
 "browse_section": "Esplora per sezione", "daily_games": "giochi giornalieri",
 "newest_h": "Novità", "newest_note": "Appena arrivati nella collezione.", "browse_all": "Vedi tutti →",
 "faq_h": "Domande frequenti",
 "faq": [("Che cos'è un gioco giornaliero?", "Un gioco giornaliero dà a tutti lo stesso puzzle una volta al giorno, poi si azzera. Wordle è l'esempio famoso. Poiché tutti giocano lo stesso puzzle, i punteggi si confrontano facilmente e bastano pochi minuti."),
         ("Tutti i giochi di Playpost sono gratis?", "Sì. Tutti i giochi elencati qui si giocano gratis nel browser, senza download. Alcuni offrono extra facoltativi sul proprio sito."),
         ("Mi serve un account?", "Non per Playpost — qui non c'è nulla a cui registrarsi. Alcuni giochi (LinkedIn, alcuni del New York Times) chiedono un account gratuito sul proprio sito."),
         ("Quando si azzerano i puzzle?", "Ogni gioco segue il proprio orario — la maggior parte si azzera a mezzanotte nel proprio fuso, quindi quasi ogni mattina c'è un nuovo puzzle."),
         ("Come faccio a far elencare il mio gioco?", "L'inserimento è gratuito. Inviaci link, breve descrizione e categoria del tuo gioco dalla pagina di invio.")],
 "submit_h": "Hai creato un gioco giornaliero?",
 "submit_p": "Inseriscilo gratis su Playpost e mostralo a chi gioca un puzzle ogni mattina.",
 "submit_btn": "Invia il tuo gioco",
 "play": "Gioca ↗", "min": "min", "plays": "partite",
 "input": {"phone": "Per cellulare", "keyboard": "Tastiera", "both": "Cellulare + tastiera"},
 "cats": {"Word": "Parole", "Geography": "Geografia", "Logic": "Logica", "Movies and music": "Cinema e musica", "Sports": "Sport", "Trivia and guessing": "Quiz e indovinelli", "Rare answers": "Risposte rare", "Fandom": "Fandom", "Arcade": "Arcade"},
},
"nl": {
 "locale": "nl_NL",
 "title": "Gratis dagelijkse spellen — Alle Daily Games | Playpost Daily",
 "desc": "{n} gratis dagelijkse spellen op één plek: woordpuzzels, aardrijkskunde, logica en gratis browserspellen. Eén puzzel per dag, zonder download.",
 "keywords": "dagelijkse spellen, daily games, gratis spellen, puzzel van de dag, woordpuzzels, spellen zonder download, gratis mobiele spellen",
 "h1": "Playpost Daily.<br>Gratis dagelijkse spellen.",
 "hero": "{n} gratis dagelijkse spellen op één plek — woordpuzzels, aardrijkskunde, spellen met zeldzame antwoorden, sport en meer. Eén puzzel per dag, zonder download of account. Nieuwe spellen verschijnen dagelijks om 6 uur Pacific Time.",
 "note_en": "Let op: de meeste dagelijkse spellen zijn in het Engels, daarom blijven namen en beschrijvingen in het Engels.",
 "search_ph": "Zoek dagelijkse spellen… probeer Wordle, aardrijkskunde, film",
 "surprise": "🎲 Verras me", "phone_btn": "Bekijk mobiele spellen",
 "search_results": "Zoekresultaten", "found": "{n} spel(len) gevonden",
 "none": "Niets gevonden — probeer een categorie als woord, aardrijkskunde of film.",
 "sponsored_ours": "Gesponsord — ons spel", "play_today": "Speel de Milepost van vandaag",
 "about_game": "Over het spel",
 "welcome": "Welkom terug — speel verder", "welcome_note": "Spellen die je onlangs via Playpost speelde.",
 "because": "Omdat je speelde", "because_note": "Meer uit dezelfde rubriek, er wacht een nieuwe puzzel.",
 "favs": "Jouw favorieten", "favs_note": "Spellen die je met het hartje hebt bewaard.",
 "browse_cat": "Blader door categorieën", "browse_note": "Kies een rubriek. Elk spel is gratis en start dagelijks opnieuw.",
 "drop_h": "De drop van vandaag", "next_drop": "Volgende drop over",
 "drop_note": "Nieuwe spellen dagelijks om 6 uur Pacific Time. Vijf tips voor vandaag:",
 "trending": "Trending", "full_chart": "Volledige lijst →",
 "all_games": "Alle spellen", "phone_friendly": "📱 Mobielvriendelijk",
 "most_played": "Meest gespeeld", "most_upvoted": "Hoogst gewaardeerd", "newest_sort": "Nieuwste",
 "trend_note": "Gerangschikt op echte speelbeurten via Playpost — de tellers zijn eerlijk en de lijst is nog jong.",
 "cant_pick": "Kun je niet kiezen? Verras me 🎲",
 "cant_pick_p": "Eén tik, één willekeurig dagelijks spel. Je nieuwe ochtendritueel kan hier verstopt zitten.",
 "popular": "Populaire zoekopdrachten",
 "pop_links": ["Beste dagelijkse spellen", "Spellen zoals Wordle", "Spellen zoals Krillion", "Mobiele spellen", "Chromebook-spellen", "AI-spellen", "Vijf-minuten-spellen"],
 "picks": "Keuze van de redactie", "picks_note": "De dagelijkse spellen die we een vriend als eerste zouden aanraden.",
 "browse_section": "Blader per rubriek", "daily_games": "dagelijkse spellen",
 "newest_h": "Nieuwste", "newest_note": "Vers in de verzameling.", "browse_all": "Bekijk alles →",
 "faq_h": "Veelgestelde vragen",
 "faq": [("Wat is een dagelijks spel?", "Een dagelijks spel geeft iedereen elke dag dezelfde puzzel en start daarna opnieuw. Wordle is het beroemde voorbeeld. Omdat iedereen dezelfde puzzel speelt, zijn scores makkelijk te vergelijken en het kost maar een paar minuten."),
         ("Zijn alle spellen op Playpost gratis?", "Ja. Elk spel in deze lijst speel je gratis in je browser, zonder download. Sommige bieden optionele extra's op hun eigen site."),
         ("Heb ik een account nodig?", "Niet voor Playpost — hier hoef je niets aan te maken. Enkele spellen (LinkedIn, sommige van The New York Times) vragen een gratis account op hun eigen site."),
         ("Wanneer starten puzzels opnieuw?", "Elk spel heeft zijn eigen schema — de meeste starten om middernacht in hun eigen tijdzone, dus bijna elke ochtend wacht er een nieuwe puzzel."),
         ("Hoe krijg ik mijn dagelijkse spel in de lijst?", "Vermelding is gratis. Stuur ons via de inzendpagina de link, een korte beschrijving en de categorie van je spel.")],
 "submit_h": "Heb je een dagelijks spel gemaakt?",
 "submit_p": "Zet het gratis op Playpost en toon het aan mensen die elke ochtend een puzzel spelen.",
 "submit_btn": "Stuur je spel in",
 "play": "Speel ↗", "min": "min", "plays": "speelbeurten",
 "input": {"phone": "Mobielvriendelijk", "keyboard": "Toetsenbord", "both": "Mobiel + toetsenbord"},
 "cats": {"Word": "Woord", "Geography": "Aardrijkskunde", "Logic": "Logica", "Movies and music": "Film & muziek", "Sports": "Sport", "Trivia and guessing": "Quiz & raden", "Rare answers": "Zeldzame antwoorden", "Fandom": "Fandom", "Arcade": "Arcade"},
},
"ja": {
 "locale": "ja_JP",
 "title": "無料のデイリーゲーム — すべてのDaily Games | Playpost Daily",
 "desc": "無料のデイリーゲーム{n}本が一か所に。言葉パズル、地理、ロジック、ブラウザゲームなど。1日1問、ダウンロード不要。",
 "keywords": "デイリーゲーム, daily games, 無料ゲーム, 今日のパズル, 言葉パズル, ダウンロード不要ゲーム, スマホゲーム無料",
 "h1": "Playpost Daily.<br>無料のデイリーゲーム。",
 "hero": "無料のデイリーゲーム{n}本が一か所に — 言葉パズル、地理、レア回答ゲーム、スポーツなど。1日1問、ダウンロードも登録も不要。新しいゲームは毎日太平洋時間午前6時に追加されます。",
 "note_en": "注：ほとんどのデイリーゲームは英語のため、ゲーム名と説明は英語のままです。",
 "search_ph": "デイリーゲームを検索… Wordle、地理、映画など",
 "surprise": "🎲 おまかせ", "phone_btn": "スマホ向けゲームを見る",
 "search_results": "検索結果", "found": "{n}本のゲームが見つかりました",
 "none": "見つかりませんでした — 言葉、地理、映画などのカテゴリをお試しください。",
 "sponsored_ours": "スポンサー — 当サイトのゲーム", "play_today": "今日のMilepostを遊ぶ",
 "about_game": "ゲームについて",
 "welcome": "おかえりなさい — 続きを遊ぼう", "welcome_note": "最近Playpostから遊んだゲームです。",
 "because": "あなたが遊んだのは", "because_note": "同じカテゴリのゲームです。新しいパズルが待っています。",
 "favs": "お気に入り", "favs_note": "ハートボタンで保存したゲームです。",
 "browse_cat": "カテゴリを見る", "browse_note": "カテゴリを選んでください。すべてのゲームは無料で、毎日リセットされます。",
 "drop_h": "今日のドロップ", "next_drop": "次のドロップまで",
 "drop_note": "新しいゲームは毎日太平洋時間午前6時に追加。今日のおすすめ5本：",
 "trending": "トレンド", "full_chart": "ランキング全体 →",
 "all_games": "すべてのゲーム", "phone_friendly": "📱 スマホ対応",
 "most_played": "プレイ数順", "most_upvoted": "評価順", "newest_sort": "新着順",
 "trend_note": "Playpostからの実際のプレイ数で順位付けしています。カウンターは正直で、ランキングはまだ始まったばかりです。",
 "cant_pick": "選べない？おまかせ 🎲",
 "cant_pick_p": "ワンタップでランダムなデイリーゲームへ。新しい朝の習慣がここにあるかもしれません。",
 "popular": "人気の検索",
 "pop_links": ["おすすめデイリーゲーム", "Wordleのようなゲーム", "Krillionのようなゲーム", "スマホゲーム", "Chromebookゲーム", "AIゲーム", "5分ゲーム"],
 "picks": "編集部のおすすめ", "picks_note": "友達にまず勧めたいデイリーゲームです。",
 "browse_section": "カテゴリ別に見る", "daily_games": "本のデイリーゲーム",
 "newest_h": "新着", "newest_note": "コレクションに新しく追加されました。", "browse_all": "すべて見る →",
 "faq_h": "よくある質問",
 "faq": [("デイリーゲームとは？", "デイリーゲームは、毎日全員に同じパズルを出してリセットされるゲームです。有名な例はWordleです。全員が同じ問題を解くのでスコアを比べやすく、数分で終わります。"),
         ("Playpostのゲームはすべて無料ですか？", "はい。ここに載っているすべてのゲームはブラウザで無料で遊べ、ダウンロードは不要です。一部は自サイトで有料オプションを提供しています。"),
         ("アカウントは必要ですか？", "Playpostには不要です。登録するものはありません。一部のゲーム（LinkedInやNew York Timesの一部）は自サイトで無料アカウントを求めます。"),
         ("パズルはいつリセットされますか？", "ゲームごとに異なります。多くは自国の真夜中にリセットされるため、ほぼ毎朝新しいパズルが待っています。"),
         ("自分のデイリーゲームを載せるには？", "掲載は無料です。送信ページからゲームのリンク、短い説明、カテゴリを送ってください。")],
 "submit_h": "デイリーゲームを作りましたか？",
 "submit_p": "Playpostに無料で掲載して、毎朝パズルを遊ぶ人たちに見てもらいましょう。",
 "submit_btn": "ゲームを送信",
 "play": "遊ぶ ↗", "min": "分", "plays": "プレイ",
 "input": {"phone": "スマホ対応", "keyboard": "キーボード", "both": "スマホ + キーボード"},
 "cats": {"Word": "言葉", "Geography": "地理", "Logic": "ロジック", "Movies and music": "映画と音楽", "Sports": "スポーツ", "Trivia and guessing": "クイズ", "Rare answers": "レア回答", "Fandom": "ファンダム", "Arcade": "アーケード"},
},
}

POP_PATHS = ["/best-daily-games/", "/games-like-wordle/", "/games-like-krillion/",
             "/phone-daily-games/", "/chromebook-daily-games/", "/ai-made-daily-games/",
             "/collections/five-minute-games/"]

LANG_JS = """
<script src="__BASE__/assets/games-data.js"></script>
<script>
var PP_T=__T_JSON__;
(function(){
function pacificParts(d){var f=new Intl.DateTimeFormat("en-US",{timeZone:"America/Los_Angeles",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",second:"2-digit",hour12:false});
var o={};f.formatToParts(d).forEach(function(x){o[x.type]=x.value});return o;}
function dropDate(){var p=pacificParts(new Date());var d=new Date(Date.UTC(+p.year,+p.month-1,+p.day));
if(+p.hour<6)d.setUTCDate(d.getUTCDate()-1);return d;}
function seedRand(seed){return function(){seed=(seed*1103515245+12345)%2147483648;return seed/2147483648;};}
function bySlug(slug){for(var i=0;i<PP_GAMES.length;i++)if(PP_GAMES[i].slug===slug)return PP_GAMES[i];return null;}
function catName(c){return PP_T.cats[c]||c;}
function inputName(g){return g.inputKey?PP_T.input[g.inputKey]:g.input;}
function cardHtml(g){return '<div class="card"><button type="button" class="favbtn" data-fav="'+g.slug+'" aria-label="♥ '+g.name+'">♡</button><div class="thumbbox"><a class="thumbwrap" href="__BASE__/games/'+g.slug+'/"><img class="thumb" src="__BASE__/assets/thumbs/'+g.slug+'.webp" width="640" height="400" loading="lazy" alt="'+g.name+' — '+g.category.toLowerCase()+' daily game thumbnail"></a><a class="playpill" href="'+ppEsc(g.url)+'" target="_blank" rel="noopener noreferrer" data-play="'+g.slug+'" data-play-name="'+ppEsc(g.name)+'" aria-label="Play '+ppEsc(g.name)+'">'+PP_T.play+'</a></div><a class="cardbody-link" href="__BASE__/games/'+g.slug+'/"><div class="cardbody"><h3>'+g.name+'</h3><p>'+g.description+'</p><div class="chips"><span class="chip lime">'+catName(g.category)+'</span><span class="chip">~'+g.minutes+' '+PP_T.min+'</span><span class="chip">'+inputName(g)+'</span></div></div></a></div>';}
function renderFavs(){var f=ppFavs().map(bySlug).filter(Boolean);var box=document.getElementById("favourites");
if(!box)return;box.hidden=!f.length;
document.getElementById("favourites-grid").innerHTML=f.map(cardHtml).join("");ppMarkFavs();}
document.addEventListener("pp-favs",renderFavs);
function surprise(){var g=PP_GAMES[Math.floor(Math.random()*PP_GAMES.length)];location.href="__BASE__/games/"+g.slug+"/";}
["surprise-btn","surprise-btn-2"].forEach(function(id){var b=document.getElementById(id);if(b)b.addEventListener("click",surprise);});
renderFavs();
var searchInput=document.getElementById("pp-search");
if(searchInput){searchInput.addEventListener("input",function(){
var q=searchInput.value.trim().toLowerCase();var box=document.getElementById("search-results");
if(!q){box.hidden=true;return;}
var hits=PP_GAMES.filter(function(g){return (g.name+" "+g.category+" "+catName(g.category)+" "+g.description+" "+(g.tags||[]).join(" ")).toLowerCase().indexOf(q)>-1;});
box.hidden=false;
document.getElementById("search-note").textContent=hits.length?PP_T.found.replace("{n}",hits.length):PP_T.none;
document.getElementById("search-grid").innerHTML=hits.slice(0,12).map(cardHtml).join("");ppMarkFavs();});
searchInput.addEventListener("keydown",function(e){if(e.key==="Enter"){var first=document.querySelector("#search-grid .card a");if(first)location.href=first.href;}});}
try{var recent=JSON.parse(localStorage.getItem("pp_recent")||"[]");
var recentGames=recent.map(bySlug).filter(Boolean);
if(recentGames.length){document.getElementById("jumpback").hidden=false;
document.getElementById("jumpback-grid").innerHTML=recentGames.slice(0,4).map(cardHtml).join("");
var last=recentGames[0];
var similar=PP_GAMES.filter(function(g){return g.category===last.category&&recent.indexOf(g.slug)===-1;}).slice(0,4);
if(similar.length){document.getElementById("because").hidden=false;
document.getElementById("because-title").textContent=PP_T.because+" "+last.name;
document.getElementById("because-grid").innerHTML=similar.map(cardHtml).join("");}}}catch(e){}
var dd=dropDate();var seed=dd.getUTCFullYear()*10000+(dd.getUTCMonth()+1)*100+dd.getUTCDate();
var rnd=seedRand(seed);var pool=PP_GAMES.filter(function(g){return g.daily!==false;});
for(var i=pool.length-1;i>0;i--){var j=Math.floor(rnd()*(i+1));var t=pool[i];pool[i]=pool[j];pool[j]=t;}
document.getElementById("drop-grid").innerHTML=pool.slice(0,5).map(cardHtml).join("");
function tick(){var now=new Date();var p=pacificParts(now);
var ptNow=Date.UTC(+p.year,+p.month-1,+p.day,+p.hour,+p.minute,+p.second);
var offset=ptNow-now.getTime();
var next=Date.UTC(+p.year,+p.month-1,+p.day,6,0,0);
if(ptNow>=next)next+=864e5;
var diff=(next-offset)-now.getTime();
var h=Math.floor(diff/36e5),m=Math.floor(diff%36e5/6e4),sec=Math.floor(diff%6e4/1e3);
var el=document.getElementById("drop-countdown");if(el)el.textContent=h+"h "+m+"m "+sec+"s";}
tick();setInterval(tick,1000);
var tState={filter:"all",sort:"plays",counts:null,upcounts:null};
var CAND=[];PP_GAMES.forEach(function(g){if(g.pick)CAND.push(g);});
PP_GAMES.forEach(function(g){if(CAND.length<15&&CAND.indexOf(g)===-1)CAND.push(g);});
function mcardHtml(g,rank,big,sponsored){
return '<div class="mcard'+(big?" big":"")+'"><button type="button" class="votepill" data-upvote="'+g.slug+'" aria-label="❤️ '+g.name+'" style="left:auto;right:8px">❤️ <span data-upcount="'+g.slug+'">·</span></button>'+
'<div class="thumbbox"><a class="mthumb" href="__BASE__/games/'+g.slug+'/">'+(sponsored?'<span class="sponlabel">'+PP_T.sponsored+'</span>':'<span class="rankbadge">'+rank+'</span>')+
'<img src="__BASE__/assets/thumbs/'+g.slug+'.webp" width="640" height="400" loading="lazy" alt="'+g.name+' — '+g.category.toLowerCase()+' daily game thumbnail"></a><a class="playpill" href="'+ppEsc(g.url)+'" target="_blank" rel="noopener noreferrer" data-play="'+g.slug+'" data-play-name="'+ppEsc(g.name)+'" aria-label="Play '+ppEsc(g.name)+'">'+PP_T.play+'</a></div>'+
'<a class="mname" href="__BASE__/games/'+g.slug+'/">'+g.name+'</a>'+
'<div class="mmeta"><span>'+((tState.counts&&tState.counts[g.slug])||0)+' '+PP_T.plays+'</span><span>'+inputName(g)+'</span>'+
'<button type="button" class="savebtn" data-fav="'+g.slug+'" aria-label="♥ '+g.name+'">♡ Save</button></div></div>';}
function renderTrend(){
var oursG=PP_GAMES.filter(function(g){return g.ours;})[0];
var pool=CAND.filter(function(g){return !g.ours&&(tState.filter==="all"||g.phone);});
var counts=tState.counts||{},ups=tState.upcounts||{};
pool.sort(function(a,b){
if(tState.sort==="upvotes")return (ups[b.slug]||0)-(ups[a.slug]||0)||(counts[b.slug]||0)-(counts[a.slug]||0);
if(tState.sort==="newest")return (b.added||"").localeCompare(a.added||"")||(b.pick-a.pick);
return (counts[b.slug]||0)-(counts[a.slug]||0)||(b.pick-a.pick);});
var top=pool.slice(0,9);
document.getElementById("trending-list").innerHTML=
(oursG?mcardHtml(oursG,null,true,true):"")+top.map(function(g,i){return mcardHtml(g,i+1,false,false);}).join("");
loadUpvotes(top.concat(oursG?[oursG]:[]).map(function(g){return g.slug;}));ppMarkFavs();}
function fetchCounts(suffix,cb){
var out={},done=0;
CAND.forEach(function(g){fetch("https://abacus.jasoncameron.dev/info/playpost-dharmesh/"+g.slug+suffix)
.then(function(r){return r.json()}).then(function(d){out[g.slug]=(d&&d.value>0)?d.value:0;})
.catch(function(){out[g.slug]=0;}).finally(function(){if(++done===CAND.length)cb(out);});});}
document.querySelectorAll("[data-tfilter]").forEach(function(b){b.addEventListener("click",function(){
document.querySelectorAll("[data-tfilter]").forEach(function(x){x.classList.remove("active");});
b.classList.add("active");tState.filter=b.getAttribute("data-tfilter");renderTrend();});});
document.querySelectorAll("[data-tsort]").forEach(function(b){b.addEventListener("click",function(){
document.querySelectorAll("[data-tsort]").forEach(function(x){x.classList.remove("active");});
b.classList.add("active");tState.sort=b.getAttribute("data-tsort");
if(tState.sort==="upvotes"&&!tState.upcounts){fetchCounts("-up",function(u){tState.upcounts=u;renderTrend();});}
else renderTrend();});});
function loadCounts(){var cache=null;try{cache=JSON.parse(sessionStorage.getItem("pp_counts")||"null");}catch(e){}
if(cache&&Date.now()-cache.t<18e5){tState.counts=cache.counts;renderTrend();return;}
fetchCounts("",function(counts){tState.counts=counts;
try{sessionStorage.setItem("pp_counts",JSON.stringify({t:Date.now(),counts:counts}));}catch(e){}
renderTrend();});}
var tl=document.getElementById("trending-list");
if(tl&&"IntersectionObserver" in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.disconnect();loadCounts();}});},{rootMargin:"300px"});io.observe(tl);}
else loadCounts();
ppMarkFavs();
})();
</script>
"""

def lang_home(lang):
    t = LANGS[lang]
    n = DAILY_COUNT
    def cat_label(c):
        return t["cats"].get(c, c)
    def cat_count(c):
        return sum(1 for g in GAMES if g["category"] == c)
    cattiles = "".join(
        f'<a class="cattile" href="{BASE}/categories/{slugify(c)}/">'
        f'{thumb_img(next((g for g in GAMES if g["category"] == c and g.get("pick")), next(g for g in GAMES if g["category"] == c)))}'
        f'<span class="catlabel">{esc(cat_label(c))}<small>{cat_count(c)} {esc(t["daily_games"]) if c != "Action" else "browser games"}</small></span></a>'
        for c in CATS)
    catlinks = "".join(
        f'<a href="{BASE}/categories/{slugify(c)}/">{esc(cat_label(c))} ({cat_count(c)})</a>'
        for c in CATS)
    pop = "".join(f'<a href="{BASE}{p}">{esc(label)}</a>'
                  for p, label in zip(POP_PATHS, t["pop_links"]))
    faq_html = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
                       for q, a in t["faq"])
    trend_fallback = mcard(BY_SLUG["milepost"], big=True, sponsored=True, t=t) + "".join(
        mcard(g, i + 1, t=t) for i, g in enumerate(picks[:9]))
    herostrip = "".join(
        f'<a href="{BASE}/games/{g["slug"]}/" aria-label="{esc(g["name"])}">{thumb_img(g, eager=(i == 0))}</a>'
        for i, g in enumerate([BY_SLUG["milepost"]] + picks[:3]))
    b = f"""
<section class="hero">
<h1>{t['h1']}</h1>
<p>{esc(t['hero'].format(n=n))}</p>
<p class="section-note" style="text-align:left">{esc(t['note_en'])}</p>
<div class="searchbar"><input id="pp-search" type="search" placeholder="{esc(t['search_ph'])}" aria-label="{esc(t['search_ph'])}" autocomplete="off"></div>
<div class="hero-btns"><button type="button" class="btn" id="surprise-btn" style="margin-top:0">{esc(t['surprise'])}</button><a class="btn ghost" href="{BASE}/phone-daily-games/" style="margin-top:0">{esc(t['phone_btn'])}</a></div>
<div id="search-results" hidden><h2 class="section" style="text-align:left">{esc(t['search_results'])}</h2><p class="section-note" id="search-note" style="text-align:left"></p><div class="grid" id="search-grid" style="text-align:left"></div></div>
<div class="herostrip">{herostrip}</div>
</section>
<div class="feature">{thumb_img(BY_SLUG["milepost"], "feature-thumb", eager=True)}<div>
<h2>{esc(BY_SLUG['milepost']['name'])}<span class="ours-label">{esc(t['sponsored_ours'])}</span></h2>
<p>{esc(BY_SLUG['milepost']['description'])}</p>
<a class="btn" href="{BY_SLUG['milepost']['url']}" rel="noopener" data-play="milepost">{esc(t['play_today'])}</a>
<a class="btn ghost" href="{BASE}/games/milepost/">{esc(t['about_game'])}</a>
</div></div>
<div id="jumpback" hidden><h2 class="section">{esc(t['welcome'])}</h2>
<p class="section-note">{esc(t['welcome_note'])}</p>
<div class="grid" id="jumpback-grid"></div></div>
<div id="because" hidden><h2 class="section" id="because-title">{esc(t['because'])}</h2>
<p class="section-note">{esc(t['because_note'])}</p>
<div class="grid" id="because-grid"></div></div>
<div id="favourites" hidden><h2 class="section">{esc(t['favs'])}</h2>
<p class="section-note">{esc(t['favs_note'])}</p>
<div class="grid" id="favourites-grid"></div></div>
<h2 class="section" id="browse">{esc(t['browse_cat'])}</h2>
<p class="section-note">{esc(t['browse_note'])}</p>
<div class="cattiles">{cattiles}</div>
<h2 class="section">{esc(t['drop_h'])}</h2>
<div class="dropcard"><div><b style="color:#fff">{esc(t['next_drop'])}</b><br><span style="color:var(--muted);font-size:14px">{esc(t['drop_note'])}</span></div><span class="countdown" id="drop-countdown" style="margin-left:auto">…</span></div>
<div class="grid" id="drop-grid"></div>
<div class="section-head"><h2>{esc(t['trending'])}</h2><a href="{BASE}/best-daily-games/">{esc(t['full_chart'])}</a></div>
<div class="filterrow" id="trend-filter">
<button type="button" class="fpill active" data-tfilter="all">{esc(t['all_games'])}</button>
<button type="button" class="fpill" data-tfilter="phone">{esc(t['phone_friendly'])}</button></div>
<div class="filterrow" id="trend-sort" style="margin-top:-6px">
<button type="button" class="fpill active" data-tsort="plays">{esc(t['most_played'])}</button>
<button type="button" class="fpill" data-tsort="upvotes">{esc(t['most_upvoted'])}</button>
<button type="button" class="fpill" data-tsort="newest">{esc(t['newest_sort'])}</button></div>
<p class="section-note" style="margin-top:0">{esc(t['trend_note'])}</p>
<div class="mosaic" id="trending-list">{trend_fallback}</div>
<div class="banner"><div><h2>{esc(t['cant_pick'])}</h2><p>{esc(t['cant_pick_p'])}</p></div><button type="button" class="btn" id="surprise-btn-2">{esc(t['surprise'])}</button></div>
<h2 class="section">{esc(t['popular'])}</h2>
<div class="catlinks">{pop}</div>
<h2 class="section">{esc(t['picks'])}</h2>
<p class="section-note">{esc(t['picks_note'])}</p>
<div class="grid">{''.join(card(g, t=t) for g in picks)}</div>
<h2 class="section">{esc(t['browse_section'])}</h2>
<div class="catlinks">{catlinks}</div>
<div class="section-head"><h2>{esc(t['newest_h'])}</h2><a href="#browse">{esc(t['browse_all'])}</a></div>
<p class="section-note">{esc(t['newest_note'])}</p>
<div class="grid">{''.join(card(g, t=t) for g in newest)}</div>
<h2 class="section">{esc(t['faq_h'])}</h2>
<div class="faq">{faq_html}</div>
<div class="feature"><div>
<h2>{esc(t['submit_h'])}</h2>
<p>{esc(t['submit_p'])}</p>
<a class="btn" href="{BASE}/submit/">{esc(t['submit_btn'])}</a>
</div></div>
"""
    t_js = {"play": t["play"], "min": t["min"], "plays": t["plays"],
            "found": t["found"], "none": t["none"], "because": t["because"],
            "sponsored": t["sponsored_ours"].split(" — ")[0],
            "input": t["input"], "cats": t["cats"]}
    b += (LANG_JS
          .replace("__T_JSON__", json.dumps(t_js, ensure_ascii=False))
          .replace("__BASE__", BASE))
    # Same WebSite name/url as the subdomain root homepage (Google site name).
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "Playpost Daily",
           "alternateName": ["Playpost", "Playpost Daily Games", "Playpost Game", "Playpost Games", "Play Post", "playpostgame"],
           "url": "https://dharmeshtal85-blip.github.io/", "inLanguage": lang,
           "description": t["desc"].format(n=n),
           "publisher": {"@type": "Organization", "name": "Playpost Daily",
                         "alternateName": ["Playpost", "Playpost Game", "Play Post"],
                         "logo": {"@type": "ImageObject", "url": BASE + "/icon-512.png",
                                  "width": 512, "height": 512}}},
          {"@context": "https://schema.org", "@type": "ItemList",
           "name": t["title"], "numberOfItems": len(GAMES), "inLanguage": lang,
           "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                "name": g["name"], "url": f'{BASE}/games/{g["slug"]}/'}
                               for i, g in enumerate(GAMES)]},
          {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
           "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}}
                          for q, a in t["faq"]]}]
    write(f"{lang}/index.html",
          page(t["title"], t["desc"].format(n=n), f"/{lang}/", b, ld,
               lang=lang, keywords=t["keywords"]))
    return f"/{lang}/"

for _lang in LANG_ORDER:
    new_urls.append(lang_home(_lang))
