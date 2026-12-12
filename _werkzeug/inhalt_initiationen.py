# -*- coding: utf-8 -*-
"""
Die drei Einweihungen, je eine eigene Seite.

Wortgetreu aus Agnes' Dokumenten vom 11. Dezember 2026 übernommen:
„Die 6 Stufen der strahlenden Herzkraft.docx“, „Kosmisches
Aufstiegssystem.docx“ und „Die Rückkehr deiner solaren Urkraft.docx“.
Erzeugt aus den Dokumenten, Fett bleibt <strong>, Zeilenumbrüche im
Absatz bleiben <br>. Was beim Übertragen angepasst wurde (Groß- und
Kleinschreibung einzelner Überschriften, Klammern um die englischen
Namen), steht in WORTLAUT.md.

Bausteine: ("p", text) Absatz, ("vers", text) Absatz mit Zeilenbruch,
("ruf", text) hervorgehobene Zeile, ("zitat", text), ("zwischen", text)
kleine Zwischenzeile, ("liste", [punkte]), ("karten", [(titel, text)]).
"""

PROGRAMME = [{'datei': 'initiation-herzkraft.html',
  'nr': 'Initiation 01',
  'titel': 'Die sechs Stufen der strahlenden Schöpferkraft deines Herzens',
  'original': 'Anahata Radiant Core Systems',
  'lead': 'Sechs energetische Ebenen. Ein strahlender Herz-Kern. Es ist die Rückkehr in die '
          'Kohärenz deiner ursprünglichen Schöpferkraft.',
  'einstieg': [('zitat',
                '„Aus der Kohärenz deines Herzens entsteht die Kraft, dein Leben aus deiner '
                'ursprünglichen Seelenessenz heraus zu gestalten.“'),
               ('vers',
                'Du manifestierst nicht, indem du nach außen greifst.<br>Du manifestierst, indem '
                'du dich innerlich strukturell ausrichtest.'),
               ('p',
                'Wenn dein Herz in Kohärenz kommt, beginnt sich auch deine äußere Realität neu '
                'auszurichten – gemäß deiner inneren göttlichen Ordnung.')],
  'abschnitte': [('WAS GESCHIEHT?',
                  [('p',
                    'Ein lebendiger energetischer Kern beginnt sich in deinem Herzen zu etablieren '
                    '– leise, stetig und kraftvoll. Das Herz entfaltet sich zu einer stabilen, '
                    'sich selbst erhaltenden energetischen Sonne.'),
                   ('p',
                    'Innere Kohärenz, Unabhängigkeit von äußeren Bedingungen und tiefe stille '
                    'Erfüllung beginnen deinen Seinszustand zu prägen.'),
                   ('vers',
                    'Die meisten Manifestationssysteme trainieren Anstrengung.<br>Dieses System '
                    'löst sie auf.'),
                   ('p',
                    'Denn die Realität reagiert nicht auf das, was du willst. Sie stabilisiert '
                    'sich um das, was du bist.'),
                   ('p',
                    'Und das Herz ist das einzige Zentrum, in dem diese Kohärenz kontinuierlich '
                    'entstehen und kraftvoll gehalten werden kann.')])],
  'stufen_titel': 'DIE SECHS EBENEN',
  'stufen': [('1. EBENE I',
              'Das Erwachen der inneren Strahlkraft',
              None,
              [('p',
                'Auf dieser Ebene beginnt sich das Herzzentrum von einer passiven emotionalen '
                'Reaktion in eine aktive energetische Präsenz zu verwandeln.'),
               ('zwischen', 'Energetische Effekte:'),
               ('liste',
                ['Reduktion emotionaler Fragmentierung',
                 'Entstehung innerer, stiller Stabilität',
                 'Erste Wahrnehmung von Präsenz ohne Anstrengung']),
               ('p', 'Das System etabliert die innere Sonne.')]),
             ('2. EBENE II',
              'Feldstabilisierung – das Herz wird zu deinem Umfeld.',
              None,
              [('p', 'Das Herzfeld beginnt, sich über momentane Zustände hinaus zu stabilisieren.'),
               ('zwischen', 'Energetische Effekte:'),
               ('liste',
                ['Reduzierte emotionale Schwankungen',
                 'Erhöhtes Grundniveau an innerer Ruhe',
                 'Zunehmende Unabhängigkeit von äußeren Umständen',
                 'Ein Gefühl, von innen gehalten zu sein']),
               ('p',
                'Das Feld wird darauf vorbereitet, seine Wirkung über das eigene innere Erleben '
                'hinaus zu entfalten.')]),
             ('3. EBENE III',
              'Strahlende Ausstrahlung – das Herz beginnt, den Raum zu beeinflussen.',
              None,
              [('p',
                'Das Herzfeld beginnt, sich auf natürliche Weise über den physischen Körper hinaus '
                'auszudehnen.'),
               ('zwischen', 'Energetische Effekte:'),
               ('liste',
                ['Andere können sich ruhiger oder angezogen fühlen, ohne genau zu wissen, warum.',
                 'Situationen können sich entspannen oder leichter lösen.',
                 'Synchronizitäten nehmen zu.',
                 'Natürliche Kohärenz in Begegnungen und Interaktionen entsteht.']),
               ('p', 'Es ist Präsenz, die ohne bewusste Intention ausstrahlt.')]),
             ('4. EBENE IV',
              'Realitätsausrichtung – die Umgebung beginnt zu reagieren.',
              None,
              [('p',
                'Auf dieser Ebene beginnt sich die äußere Welt auf subtile Weise neu '
                'auszurichten.'),
               ('zwischen', 'Energetische Effekte:'),
               ('liste',
                ['Reduzierte Reibung im Alltag',
                 'Neue Chancen und Möglichkeiten werden sichtbar.',
                 'Widerstandsmuster verlieren an Einfluss.',
                 'Situationen können sich zunehmend an der inneren Ausrichtung orientieren.']),
               ('p', 'Das System etabliert ein kontinuierliches Feld der Ausrichtung.')]),
             ('5. EBENE V',
              'Manifestation ohne Verlangensdruck.',
              None,
              [('p', 'Verlangen verwandelt sich in ein stilles Wissen – Zufriedenheit kehrt ein.'),
               ('zwischen', 'Energetische Effekte:'),
               ('liste',
                ['Abwesenheit von Dringlichkeit in Bezug auf Ergebnisse',
                 'Weniger emotionale Abhängigkeit von äußeren Resultaten',
                 'Natürliches Vertrauen in sich entfaltende Prozesse',
                 'Auflösung des ständigen Suchens']),
               ('p',
                'Du versuchst nicht länger, Manifestation zu erzwingen. Du entwickelst die innere '
                'Stabilität, aus der heraus Neues entstehen kann, mühelos und leicht.')]),
             ('6. EBENE VI',
              'Strahlendes souveränes Feld – das Herz als lebendige Achse der Realität.',
              None,
              [('vers',
                'Das Herz wird zu einer stabilen, sich selbst erhaltenden energetischen '
                'Sonne.<br>Dein Mittelpunkt.'),
               ('zwischen', 'Energetische Effekte:'),
               ('liste',
                ['Kontinuierliche innere Kohärenz',
                 'Unabhängigkeit von äußeren Bedingungen',
                 'Zunehmende Übereinstimmung zwischen innerer Struktur und äußerem Handeln',
                 'Tiefe Neutralität, verbunden mit stiller Erfüllung und Zufriedenheitsgefühl']),
               ('p',
                'Auf dieser Ebene ist Manifestation kein einzelnes Ereignis mehr. Sie wird '
                'Ausdruck deines grundlegenden Seinszustandes.')])],
  'nach_stufen': [('UNIVERSELLER HARMONISCHER SCHLÜSSEL',
                   [('p',
                     'Im Kern dieses Systems liegt eine einfache triadische Resonanz, die das '
                     'Herzfeld mit universeller Kohärenz ausrichtet:'),
                    ('vers',
                     '<strong>Liebe</strong> – stellt Verbindung wieder '
                     'her.<br><strong>Vergebung</strong> – löst Widerstand '
                     'auf.<br><strong>Dankbarkeit</strong> – stabilisiert den Empfang.'),
                    ('p',
                     'Dies sind keine Affirmationen. Es sind Frequenzanker, die die Reinheit und '
                     'Kohärenz des Herzfeldes unterstützen.'),
                    ('p',
                     'Dieses metaphysische Energiesystem arbeitet nach seiner Etablierung '
                     'selbstständig und benötigt weder kontinuierlichen Fokus noch angestrengte '
                     'Visualisierung.')])],
  'einweihung': {'kopf': 'Deine Einweihung in:',
                 'name': 'Die sechs Stufen der strahlenden Schöpferkraft deines Herzens',
                 'original': 'Anahata Radiant Core Systems',
                 'lead': 'Sechs energetische Ebenen. Ein strahlender Herz-Kern. Es ist die '
                         'Rückkehr in die Kohärenz deiner ursprünglichen Schöpferkraft.',
                 'absaetze': ['Dieses metaphysische System ist ein vollständiges sechsstufiges '
                              'energetisches Einweihungssystem zur Aktivierung, Stabilisierung und '
                              'Entfaltung des Herzfeldes als Zentrum innerer Kohärenz, strahlender '
                              'Präsenz und schöpferischer Ausrichtung.',
                              'Die sechs Ebenen bauen aufeinander auf und führen vom Erwachen der '
                              'inneren Strahlkraft über die Stabilisierung und Ausdehnung des '
                              'Herzfeldes bis hin zur Verkörperung eines souveränen '
                              'Manifestationszustandes.'],
                 'erhaelt_titel': 'Die Teilnehmerin erhält:',
                 'erhaelt': ['Alle sechs energetischen Ebenen des Anahata Radiant Core Systems.',
                             'Die jeweiligen Aktivierungs- und Ausrichtungsdekrete.',
                             'Sämtliche Anwendungsmodule und Übungen.',
                             'Die vollständige Anleitung zur eigenständigen Durchführung und '
                             'Integration.',
                             'Eine persönliche Einweihung über Zoom.',
                             'Das vollständige Systemskript zum Nachlesen, Wiederholen und '
                             'Vertiefen im eigenen Tempo.'],
                 'preis': '1.200 €'}},
 {'datei': 'initiation-aufstiegssystem.html',
  'nr': 'Initiation 02',
  'titel': 'Kosmisches Aufstiegssystem',
  'original': 'Celestial Axis Ascension System',
  'lead': 'Ein fünfstufiges energetisches Architekturmodell zur Erweiterung der oberen Chakren und '
          'göttlichen Wahrnehmung.',
  'einstieg': [],
  'abschnitte': [('EINFÜHRUNG  - Das vertikale Licht im Inneren',
                  [('p',
                    'Im subtilen Körper eines jeden Menschen existiert ein heiliger vertikaler '
                    'Strom – eine Achse aufsteigender und absteigender Intelligenz, die das '
                    'menschliche Bewusstsein mit höhergeordnetem Bewusstsein verbindet.'),
                   ('p', 'Dieser Strom ist bekannt als die <strong>Himmlische Achse</strong>.'),
                   ('vers',
                    'Sie wird durch drei primäre energetische Tore '
                    'gebildet:<br><strong>Vishuddha</strong> (Hals) → <strong>Ajna</strong> '
                    '(Drittes Auge) → <strong>Sahasrara</strong> (Krone)'),
                   ('vers', 'Diese Achse ist nicht symbolisch.<br>Sie ist funktional.'),
                   ('p', 'Sie steuert:'),
                   ('liste',
                    ['wie Wahrheit ausgedrückt wird',
                     'wie Realität wahrgenommen wird',
                     'wie höhere Intelligenz empfangen wird']),
                   ('p',
                    'Wenn diese Achse fragmentiert ist, gerät das System in einen Zustand der '
                    'Verzerrung:'),
                   ('liste',
                    ['Wahrnehmung wird getrübt',
                     'Ausdruck wird blockiert oder fehlangepasst',
                     'inneres Wissen wird unzuverlässig',
                     'die Verbindung zu höherem Bewusstsein fühlt sich entfernt an']),
                   ('vers',
                    'Diese Fragmentierung ist kein Versagen von Spiritualität.<br>Sie ist eine '
                    'Störung energetischer Kohärenz.'),
                   ('vers',
                    'Dieses System erschafft kein höheres Bewusstsein.<br>Es entfernt das, was '
                    'dessen Stabilisierung verhindert.'),
                   ('p',
                    '<strong>Das Celestial Axis Ascension System stellt diese Kohärenz wieder '
                    'her</strong> – nicht durch das Hinzufügen von Energie, sondern durch die '
                    'Verfeinerung der Ausrichtung in den oberen Zentren, bis sie als ein '
                    'einheitliches Feld von Intelligenz funktionieren.')])],
  'stufen_titel': 'Die fünf Stufen',
  'stufen': [('1. STUFE',
              'Vishuddha Reinigungsfeld',
              'Ausrichtung auf Wahrheit und Aktivierung der energetischen Stimme',
              [('p', 'Das erste Tor der Himmlischen Achse ist Wahrheit.'),
               ('vers', 'Nicht intellektuelle Wahrheit.<br>Nicht performative Ehrlichkeit.'),
               ('p',
                'Sondern die schwingungsbasierte Ausrichtung zwischen dem, was innerlich gewusst '
                'wird, und dem, was äußerlich ausgedrückt wird.'),
               ('p', 'Das Vishuddha-Zentrum sammelt Verzerrungen durch:'),
               ('liste',
                ['unterdrückten Ausdruck',
                 'angepasste Kommunikationsmuster',
                 'emotionale Zurückhaltung',
                 'Fehlanpassung zwischen innerer Realität und gesprochenem Wort']),
               ('p',
                'Im Laufe der Zeit entsteht dadurch energetische Verdichtung, die zu Folgendem '
                'führt:'),
               ('liste',
                ['unklarer Kommunikation',
                 'geschwächter stimmlicher Präsenz',
                 'innerem Druck',
                 'Trennung von der eigenen Authentizität']),
               ('p', 'Auf Stufe I beginnt die Reinigung.'),
               ('vers',
                'Dies ist keine Freisetzung durch Kraft.<br>Es ist eine Auflösung durch '
                'Ausrichtung.'),
               ('p',
                'Wenn sich dieses Feld stabilisiert, reorganisiert sich das System auf natürliche '
                'Weise.'),
               ('p', 'Du könntest beginnen, Folgendes zu erleben:'),
               ('liste',
                ['klareren und stabileren Ausdruck',
                 'Reduktion von Spannungen in Hals, Kiefer und Nacken',
                 'erhöhte energetische Gewichtung hinter Worten',
                 'Sensibilität für Ton, Frequenz und Schwingung']),
               ('vers', 'Sprache wird weniger reaktiv.<br>Präziser.<br>Echter.'),
               ('vers',
                'In diesem Stadium ist Wahrheit nicht länger etwas, das du zu sagen '
                'versuchst.<br>Sie ist etwas, das sich durch dich bewegt, wenn Verzerrung abwesend '
                'ist.'),
               ('vers',
                'Diese Stufe bildet das Fundament des gesamten Systems.<br>Ohne Wahrheit wird '
                'höhere Wahrnehmung instabil.')]),
             ('2. STUFE',
              'Ajna Klarheitsmatrix',
              'Klarheit der Wahrnehmung und inneres Sehen',
              [('p',
                'Sobald sich der Ausdruck stabilisiert, beginnt sich die Wahrnehmung zu '
                'verfeinern.'),
               ('vers',
                'Das Ajna-Zentrum erwacht nicht durch Intensität.<br>Es klärt sich durch '
                'Kohärenz.'),
               ('p', 'In vielen Systemen führt die Aktivierung des Dritten Auges zu:'),
               ('liste',
                ['überwältigenden Eindrücken',
                 'symbolischer Überladung',
                 'Verwirrung zwischen Intuition und Vorstellung']),
               ('p', 'In der Himmlischen Achse wird das Ajna strukturiert.'),
               ('p', 'Wahrnehmung wird:'),
               ('liste', ['präzise', 'ruhig', 'genau']),
               ('p',
                'Mentales Rauschen beginnt sich zu reduzieren – nicht durch Unterdrückung, sondern '
                'durch Ausrichtung.'),
               ('p', 'Auf dieser Ebene kannst du Folgendes bemerken:'),
               ('liste',
                ['intuitive Einsichten, die vollständig geformt ankommen',
                 'reduzierten inneren Dialog',
                 'klarere Erkennung von Mustern und energetischen Dynamiken',
                 'die Fähigkeit, zugrunde liegende Strukturen unter der Oberflächenrealität '
                 'wahrzunehmen']),
               ('vers',
                'Du beginnst, ohne Anstrengung zu sehen.<br>Nicht alles. Aber das Wesentliche.'),
               ('p', 'Dies ist das Entstehen klarer Wahrnehmung.'),
               ('p',
                'Das Ajna wirkt als Übersetzer zwischen subtiler Wahrnehmung und bewusstem '
                'Verständnis.'),
               ('p', 'Wenn es stabil ist, entfernt es Verzerrungen aus der Interpretation.'),
               ('vers', 'Du rätst nicht mehr.<br>Du erkennst.')]),
             ('3. STUFE',
              'Sahasrara Infusions-Tor',
              'Direkte Verbindung zu höherer Intelligenz',
              [('p',
                'Mit ausgerichteter Wahrheit und geklärter Wahrnehmung wird das System '
                'empfänglich.'),
               ('vers',
                'Das Sahasrara öffnet sich nicht durch ein Streben nach oben.<br>Es stabilisiert '
                'sich durch das Zulassen des Abstiegs.'),
               ('vers', 'Höheres Bewusstsein wird nicht herangezogen.<br>Es wird empfangen.'),
               ('p',
                'Auf dieser Ebene wird die Krone zu einem stillen Tor – einem Kontaktpunkt '
                'zwischen individuellem Bewusstsein und universeller Intelligenz.'),
               ('p', 'Die Erfahrung ist nicht dramatisch.'),
               ('p', 'Sie ist subtil, kontinuierlich und tief stabilisierend.'),
               ('p', 'Du könntest Folgendes erleben:'),
               ('liste',
                ['eine stille, weite innere Ruhe',
                 'verringerte Anhaftung an Gedanken und Identitätskonstrukte',
                 'eine Zunahme bedeutungsvoller Synchronizitäten',
                 'ein Gefühl von Führung, das keine Interpretation benötigt']),
               ('vers', 'Denken wird zweitrangig.<br>Wissen wird vorrangig.'),
               ('vers',
                'Es gibt weniger Anstrengung, das Leben zu verstehen.<br>Mehr direkte Erfahrung '
                'davon.'),
               ('p', 'Hier wandelt sich Spiritualität von Glauben in Verkörperung.'),
               ('vers', 'Verbindung ist nicht länger konzeptionell.<br>Sie wird gelebt.')]),
             ('4. STUFE',
              'Synchronisation der Himmlischen Triade',
              'Vereinter Intelligenz-Kreislauf',
              [('p',
                'Sobald die drei Zentren einzeln stabil sind, beginnen sie sich zu '
                'synchronisieren.'),
               ('vers', 'Dies ist kein Aktivierungsereignis.<br>Es ist eine Systemintegration.'),
               ('p',
                'Vishuddha, Ajna und Sahasrara beginnen, als ein durchgehender Kreislauf zu '
                'funktionieren:'),
               ('ruf', 'Wahrnehmung → Verständnis → Ausdruck'),
               ('vers', 'Keine Fragmentierung.<br>Keine Verzögerung.<br>Kein Widerspruch.'),
               ('p', 'In diesem Stadium erlebt der Praktizierende:'),
               ('liste',
                ['nahtlose Ausrichtung zwischen dem, was gesehen, gewusst und gesprochen wird',
                 'starke innere Autorität ohne externe Bestätigung',
                 'mühelose Artikulation komplexer Wahrheiten',
                 'Abwesenheit von Selbstzweifeln']),
               ('p',
                'Gedanke, Intuition und Kommunikation verschmelzen zu einer einzigen Bewegung.'),
               ('p', 'Dies ist der operative Zustand der Himmlischen Achse.'),
               ('vers',
                'Du navigierst nicht mehr zwischen inneren Ebenen.<br>Du funktionierst als ein '
                'einheitliches Feld.')]),
             ('5. STUFE',
              'Verkörperung des kosmischen Überbewusstseins',
              'Stabilisiertes höheres Bewusstsein',
              [('vers', 'Die letzte Stufe ist keine Aktivierung.<br>Sie ist Verkörperung.'),
               ('vers',
                'Die Himmlische Achse ist nicht länger etwas, auf das du zugreifst.<br>Sie wird zu '
                'deinem Grundzustand.'),
               ('p', 'Bewusstsein stabilisiert sich in einer höhergeordneten Kohärenz:'),
               ('liste',
                ['weit und zugleich präzise',
                 'still und zugleich intelligent',
                 'mühelos und zugleich tief wahrnehmend']),
               ('p',
                'Du bleibst im physischen Leben verankert, bist jedoch nicht länger durch mentale '
                'Konstrukte begrenzt.'),
               ('p', 'Auf dieser Ebene:'),
               ('liste',
                ['Intuition ist konstant, nicht sporadisch',
                 'Wahrnehmung ist direkt, nicht interpretiert',
                 'Ausdruck ist natürlich, nicht konstruiert']),
               ('vers',
                'Es gibt keine Anstrengung, spirituell zu sein.<br>Es gibt keine Identität, die um '
                'Bewusstsein herum aufgebaut ist.'),
               ('p', 'Präsenz selbst wird zur Kohärenz.'),
               ('vers',
                'Andere können Klarheit in deinem Feld erfahren, ohne dass es einer Erklärung '
                'bedarf.<br>Situationen ordnen sich mit weniger Widerstand.<br>Das Leben fließt '
                'mit reduzierter Reibung.'),
               ('vers',
                'Dies ist kein Transzendieren weg von der Realität.<br>Dies ist vollständige '
                'Teilnahme aus einer höheren Intelligenz heraus.')])],
  'nach_stufen': [('ABSCHLUSSÜBERTRAGUNG',
                   [('vers',
                     'Nichts in diesem System wird dir hinzugefügt.<br>Nichts Künstliches wird '
                     'installiert.'),
                    ('p',
                     'Alles, was sich entfaltet, hat immer schon in deiner subtilen Architektur '
                     'existiert.'),
                    ('vers', 'Die Himmlische Achse wird nicht erschaffen.<br>Sie wird erinnert.'),
                    ('p', 'Und wenn sie kohärent wird, muss Wahrheit nicht mehr gesucht werden.'),
                    ('vers',
                     'Wahrnehmung muss nicht erzwungen werden.<br>Verbindung muss nicht bewiesen '
                     'werden.'),
                    ('p', 'Sie geschehen als eine Bewegung.'),
                    ('vers',
                     'Du suchst nicht länger nach höherem Bewusstsein.<br>Du wirkst aus ihm '
                     'heraus.')])],
  'einweihung': {'kopf': 'Deine Einweihung in:',
                 'name': 'Das kosmische Aufstiegssystem',
                 'original': 'Celestial Axis Ascension System',
                 'lead': 'Fünf energetische Ebenen. Eine vertikale Achse. Die Rückkehr in die '
                         'Kohärenz deines höheren Bewusstseins.',
                 'absaetze': ['Das Celestial Axis Ascension System ist ein vollständiges '
                              'fünfstufiges energetisches Einweihungssystem zur Ausrichtung, '
                              'Synchronisation und Integration der drei oberen Bewusstseinszentren '
                              'Vishuddha, Ajna und Sahasrara.',
                              'Die fünf Ebenen bauen aufeinander auf und führen von der Reinigung '
                              'und Ausrichtung über die Verfeinerung der Wahrnehmung bis hin zur '
                              'Verkörperung des kosmischen Überbewusstseins.'],
                 'erhaelt_titel': 'Die Teilnehmerin erhält:',
                 'erhaelt': ['Alle fünf energetischen Ebenen des Celestial Axis Ascension Systems.',
                             'Die jeweiligen Aktivierungs- und Ausrichtungsdekrete.',
                             'Sämtliche Anwendungsmodule und Übungen.',
                             'Die vollständige Anleitung zur eigenständigen Durchführung und '
                             'Integration.',
                             'Eine persönliche Einweihung über Zoom.',
                             'Das vollständige Systemskript zum Nachlesen, Wiederholen und '
                             'Vertiefen im eigenen Tempo.'],
                 'preis': '1.000 €'}},
 {'datei': 'initiation-solare-urkraft.html',
  'nr': 'Initiation 03',
  'titel': 'Die Rückkehr in deine solare Urkraft',
  'original': 'Sirian Solar Activation',
  'lead': 'Ein energetisches Aktivierungs- und Einweihungssystem zur Wiederherstellung deiner '
          'inneren Autorität, souveränen Strahlkraft und multidimensionalen Kohärenz.',
  'einstieg': [('p', 'Deine Kraft braucht ein Zentrum, das sie trägt.'),
               ('p',
                'SIRIAN SOLAR ACTIVATION lädt dich ein, deine Strahlkraft nicht länger nach außen '
                'zu zerstreuen, sondern aus deiner eigenen solaren Mitte heraus zu leben.'),
               ('p',
                'Denn wahre Souveränität entsteht dort, wo du aufhörst, dein Licht außerhalb '
                'deiner selbst zu suchen, und beginnst, aus deinem eigenen inneren Feuer heraus zu '
                'wirken.'),
               ('ruf',
                '<strong>ERINNERE DICH AN DEIN ZENTRUM.</strong><br><strong>VERKÖRPERE DEINE '
                'STRAHLKRAFT.</strong><br><strong>WIRKE AUS DEINER SOLAREN URKRAFT.</strong>'),
               ('p',
                'Es gibt einen Unterschied zwischen einem Menschen, der viel Energie besitzt, und '
                'einem Menschen, der seine Energie aus einem kraftvollen inneren Zentrum heraus '
                'führt.'),
               ('p',
                'Du kannst voller Visionen, Inspiration, spiritueller Erkenntnisse und '
                'schöpferischer Kraft sein. Und dennoch kann sich deine Energie auf '
                'unterschiedliche Richtungen verteilen. Deine Strahlkraft ist vorhanden, doch dein '
                'Zentrum hält sie nicht dauerhaft zusammen.'),
               ('p', 'Genau hier setzt SIRIAN SOLAR ACTIVATION an.'),
               ('p',
                'Dieses energetische Einweihungssystem verbindet vier kraftvolle symbolische '
                'Prinzipien zu einer gemeinsamen Aktivierungsarchitektur:')],
  'abschnitte': [('',
                  [('karten',
                    [('SIRIUS – DIE STELLARE ORIENTIERUNG',
                      'Der sirianische Strom steht für Ausrichtung, höhere Führung und die '
                      'Erinnerung an deine übergeordnete Seelenrichtung. Er unterstützt die innere '
                      'Klarheit darüber, wohin sich deine Energie bewegen möchte.'),
                     ('DIE SONNE – DAS ZENTRALE FEUER',
                      'Das solare Prinzip steht für Zentrierung, innere Autorität und die '
                      'Bündelung deiner schöpferischen Kraft. Deine Energie kehrt in ihren '
                      'Mittelpunkt zurück und organisiert sich aus deiner eigenen inneren Ordnung '
                      'heraus.'),
                     ('DER LÖWE – DIE SOUVERÄNE STRAHLKRAFT',
                      'Der Löwenstrom repräsentiert Mut, Präsenz, Verkörperung und die '
                      'Bereitschaft, deinen eigenen Raum vollständig einzunehmen. Deine innere '
                      'Kraft darf sichtbar werden und sich selbstbewusst durch dich ausdrücken.'),
                     ('DER 888-STROM – DIE KONTINUITÄT',
                      'Die dreifache Acht verbindet den solaren Kern, das strahlende Energiefeld '
                      'und die Verkörperung zu einem kontinuierlichen Kreislauf. Sie steht für '
                      'Stabilität, energetische Zirkulation und die Integration deiner '
                      'schöpferischen Kraft in dein tägliches Leben.')])]),
                 ('DIE SIRIANISCH-SOLARE ACHSE',
                  [('p',
                    'Im Zentrum dieser Aktivierung steht die Verbindung von stellarem Bewusstsein '
                    'und solarer Zentralität.'),
                   ('vers',
                    'Sirius gibt die Richtung.<br>Die Sonne gibt das Zentrum.<br>Der Löwe gibt die '
                    'Präsenz.<br>Der 888-Strom gibt die Kontinuität.'),
                   ('p',
                    'Aus dieser Verbindung entsteht eine energetische Architektur, in der sich '
                    'deine vorhandenen Kraftströme um eine klare innere Achse organisieren '
                    'können.')]),
                 ('DIE POTENZIELLEN VORTEILE VON SIRIAN SOLAR ACTIVATION',
                  [('p',
                    'Die Wirkung dieses Einweihungssystems liegt nicht allein in der Aktivierung '
                    'zusätzlicher Energie, sondern in der Fähigkeit, vorhandene spirituelle Kraft '
                    'neu zu organisieren, auszurichten und in eine stabilere energetische Struktur '
                    'zu bringen.'),
                   ('karten',
                    [('STÄRKERE ENERGETISCHE ZENTRALISIERUNG',
                      'Verstreute Energie wird symbolisch um eine klare innere Achse gesammelt. '
                      'Das unterstützt die Wiederherstellung einer starken inneren Ordnung und '
                      'einer bewussteren Verbindung mit dem eigenen energetischen Zentrum.'),
                     ('KLARE SPIRITUELLE AUSRICHTUNG',
                      'Der sirianische Strom steht für Orientierung, Richtung und Kontinuität. Er '
                      'unterstützt die innere Klarheit darüber, wohin sich die eigene spirituelle '
                      'Entwicklung bewegen möchte.'),
                     ('GRÖSSERE SOLARE VITALITÄT',
                      'Das solare Prinzip steht für innere Lebenskraft, Strahlkraft und '
                      'schöpferische Präsenz. Es schafft einen Rahmen, um diffuse oder passive '
                      'Energie wieder aus dem eigenen Zentrum heraus auszurichten.'),
                     ('SOUVERÄNE ENERGETISCHE PRÄSENZ',
                      'Der Löwenstrom repräsentiert Mut, Selbstermächtigung und die vollständige '
                      'Einnahme des eigenen energetischen Raumes. Er unterstützt die Bereitschaft, '
                      'die eigene Kraft sichtbar zu verkörpern und aus innerer Autorität heraus zu '
                      'wirken.'),
                     ('STRAHLKRAFT MIT INNERER STABILITÄT',
                      'Die Aktivierung verbindet Ausdehnung mit Zentrierung. Die eigene Energie '
                      'darf sich entfalten, ohne dabei ihre innere Ordnung und Verbindung zum '
                      'Zentrum zu verlieren. Die eigene Strahlkraft wird Ausdruck einer '
                      'zentrierten und bewussten Schöpferkraft.')])])],
  'stufen_titel': None,
  'stufen': [],
  'nach_stufen': [],
  'einweihung': {'kopf': 'Deine Einweihung:',
                 'name': 'Die Rückkehr in deine solare Urkraft',
                 'original': 'Das Sirian Solar Activation System',
                 'lead': 'Vier energetische Prinzipien. Eine solare Achse. Die Rückkehr in deine '
                         'innere Autorität, souveräne Strahlkraft und schöpferische Kohärenz.',
                 'absaetze': ['Dieses Energiesystem ist ein umfassendes Einweihungssystem zur '
                              'Ausrichtung, Zentralisierung und Stabilisierung deiner vorhandenen '
                              'spirituellen und schöpferischen Kraft.',
                              'Die Einweihung umfasst eine zentrale Aktivierung sowie mehrere '
                              'aufeinander aufbauende Vertiefungs-, Ausrichtungs- und '
                              'Integrationsmodule. Diese führen dich von der Aktivierung deiner '
                              'inneren Achse über die Stabilisierung deines Zentrums bis hin zur '
                              'Verkörperung deiner souveränen solaren Präsenz und menschlichen '
                              'Strahlkraft.'],
                 'erhaelt_titel': 'DIE TEILNEHMERIN ERHÄLT:',
                 'erhaelt': ['Die vollständige Einweihung in das SIRIAN SOLAR ACTIVATION System.',
                             'Die Aktivierung der vier energetischen Prinzipien: Sirius, Sonne, '
                             'Löwe und 888.',
                             'Sämtliche aufeinander aufbauenden Vertiefungs- und Anwendungsmodule '
                             'zur solaren Zentralisierung, energetischen Ausrichtung und '
                             'Stabilisierung des eigenen Feldes.',
                             'Spezielle Aktivierungs- und Ausrichtungsdekrete für die einzelnen '
                             'energetischen Prinzipien.',
                             'Hochwertige energetische Übungen zur Vertiefung der solaren Achse, '
                             'zur Stärkung der inneren Autorität und zur Verkörperung souveräner '
                             'Strahlkraft.',
                             'Anwendungsmodule zur energetischen Zirkulation, Kontinuität und '
                             'Integration des 888-Stroms.',
                             'Die vollständige Anleitung zur eigenständigen Durchführung, '
                             'Wiederholung und Integration aller Anwendungsebenen.',
                             'Eine persönliche Einweihung über Zoom.',
                             'Das vollständige Systemskript zum Nachlesen, Wiederholen und '
                             'Vertiefen im eigenen Tempo.'],
                 'preis': '888 €'}}]
