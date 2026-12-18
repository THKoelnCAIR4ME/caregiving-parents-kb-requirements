# Codebook of need domains (German, as frozen)

This is the codebook used for coding the parents' questions (Section 5 of the paper). It is reproduced in German, the language in which the questions were coded. English domain names are those used in Table 3 of the paper.

A need domain is the area of knowledge required to answer a question of caregiving parents. Domains D01 to D18 were consolidated from the LLooM concepts (`concept_assignment.csv`); D19 and D20 were added after the coverage check on 30 questions, and the rules of adjacent domains were refined before the codebook was frozen (see the change log at the end).

Coding rules (applied by the coding prompt, see the code):

- A question can receive several need domains, each only if the question could not be answered without it.
- Otherwise it receives one of the residual codes **no knowledge question** or **no domain**.
- Up to three preceding questions of the same chat session serve only as context.

The example questions used during consolidation are not reproduced, as the questions cannot be shared for data protection reasons. Where the include rules give examples, they are paraphrases ("sinngemäß") of question content in standardized spelling, not verbatim fragments of questions.

| ID | Name (DE) | Name (EN) | LLooM concepts |
|---|---|---|---|
| D01 | Leistungen der Pflegeversicherung | Long-term care insurance benefits | 13 |
| D02 | Arbeitsrecht für Pflegende | Employment law for caregivers | 11 |
| D03 | Freistellung bei Kinderkrankheit | Leave for a sick child | 8 |
| D04 | Pflegegrad und Begutachtung | Care level and needs assessment | 8 |
| D05 | Teilhaberecht bei Behinderung | Disability participation law | 6 |
| D06 | Entlastungs- und Betreuungsangebote | Respite and childcare services | 5 |
| D07 | Leistungsübergreifende finanzielle Hilfen | Cross-scheme financial support | 3 |
| D08 | Medizinisch-therapeutische Versorgungsstrukturen | Medical and therapeutic care | 3 |
| D09 | Hilfsmittelversorgung | Assistive device provision | 2 |
| D10 | Kita- und Schulinklusion | Daycare and school inclusion | 2 |
| D11 | Krankenversicherungsstatus und Beiträge | Health insurance status and contributions | 2 |
| D12 | Sozialrechtlicher Rechtsschutz | Legal remedies in social law | 2 |
| D13 | Beamtenrecht für Pflegende | Civil service law for caregivers | 1 |
| D14 | Leistungen gesetzlicher Krankenversicherung | Statutory health insurance benefits | 1 |
| D15 | Pflegevertragsrecht | Care contract law | 1 |
| D16 | Psychosoziale Unterstützung | Psychosocial support | 1 |
| D17 | Soziale Sicherung der Pflegeperson | Social security of caregivers | 1 |
| D18 | Steuerrecht der Pflege | Tax law in caregiving | 1 |
| D19 | Existenzsichernde Sozialleistungen | Income support and minimum-income benefits | 0 (added after coverage check) |
| D20 | Alltagspraktische Förderung des Kindes | Everyday developmental support for children | 0 (added after coverage check) |

Of the 105 LLooM concepts, 71 were assigned to domains and 34 discarded as question types or meta concepts.

## D01 Leistungen der Pflegeversicherung (Long-term care insurance benefits)

**Definition:** Wissen über Anspruch, Höhe, Kombination, Beantragung und Abrechnung der Leistungen der sozialen Pflegeversicherung (SGB XI), insbesondere Pflegegeld, Entlastungsbetrag, Verhinderungs- und Kurzzeitpflege sowie Pflegeunterstützungsgeld.

**Einschluss:**

- Pflegegeld: Höhe, Auszahlung und rückwirkende Geltendmachung (sinngemäß: rückwirkende Geltendmachung; Höhe in einem bestimmten Jahr)
- Kürzung, Auswirkungen von Erwerbseinkommen und Erwerbstätigkeit auf Anspruch und Höhe des Pflegegeldes (sinngemäß: Anrechnung von Einkommen auf das Pflegegeld; zulässiger Zuverdienst)
- Pflegesachleistungen als Leistung der Pflegekasse
- Entlastungsbetrag: Höhe, Fortbestand, zulässige Verwendung, einsetzbare Personen, Abrufzeitraum und geplante Änderungen (sinngemäß: Begriffe wie Entlastungsbetrag und Entlastungspflege; Einsatz von Hilfskräften; Höhe des monatlichen Betrags)
- Verhinderungspflege: Anspruch, Höhe, Beantragung und Abrechnung, Ersatzpflege durch Angehörige oder Privatpersonen, Pflegegeld während der Verhinderungspflege (sinngemäß: Übernahme durch Angehörige; Vergütung bestimmter Personen)
- Voraussetzungen der Verhinderungspflege bei Erwerbstätigkeit der Pflegeperson (sinngemäß: Geltung bei Vollzeiterwerbstätigkeit)
- Kurzzeitpflege: Anspruch, Höhe, Finanzierung und Kombination mit der Verhinderungspflege (sinngemäß: Abrechnung; Finanzierung für Kinder)
- Abgrenzung der Pflegeversicherungsleistungen untereinander (sinngemäß: Unterschied zwischen Entlastungs- und Verhinderungspflege)
- Leistungsansprüche je Pflegegrad und Übersicht über Leistungen der Pflegekasse (sinngemäß: Rechte bei einem bestimmten Pflegegrad; Mittel der Pflegekasse allgemein)
- Pflegeunterstützungsgeld als Lohnersatzleistung der Pflegekasse
- Pflegeberatung und Beratungseinsätze als Leistungen bzw. Verpflichtungen im Rahmen der Pflegeversicherung (sinngemäß: Abgrenzung von Pflegeberatung und Beratungseinsatz)

**Ausschluss:**

- Nicht: Feststellung, Kriterien und Änderung des Pflegegrads sowie Begutachtung durch den Medizinischen Dienst -> D04.
- Nicht: Suche nach konkreten Ersatzpflege- oder Betreuungspersonen, Ferien- und Urlaubsangeboten -> D06.
- Nicht: Freistellungsanspruch gegenüber dem Arbeitgeber (kurzzeitige Arbeitsverhinderung, Pflegezeit, Familienpflegezeit) und Elternzeit -> D02.
- Nicht: Kinderkrankentage und Kinderkrankengeld -> D03.
- Nicht: Persönliches Budget und Leistungen der Eingliederungshilfe -> D05.
- Nicht: Übersichtsfragen nach finanziellen Hilfen, die keine Leistung und keinen Leistungsträger benennen -> D07.
- Nicht: Leistungen der Krankenkasse (Behandlungspflege, außerklinische Intensivpflege, Therapien, Haushaltshilfe) -> D14.
- Nicht: Rechte gegenüber einem Pflegedienst, der vereinbarte Stunden nicht erbringt -> D15.
- Nicht: Renten-, Unfall- und Arbeitslosenversicherung von Pflege- und Ersatzpflegepersonen -> D17.
- Nicht: Steuerfreiheit von Zahlungen an Pflege- oder Ersatzpflegepersonen -> D18.
- Nicht: Widerspruch gegen Bescheide der Pflegekasse -> D12.
- Braucht eine Frage beides, beide Domänen.

## D02 Arbeitsrecht für Pflegende (Employment law for caregivers)

**Definition:** Wissen über arbeitsrechtliche Rechte erwerbstätiger pflegender Eltern gegenüber dem Arbeitgeber, insbesondere Pflegezeit, Familienpflegezeit, kurzzeitige Arbeitsverhinderung, Teilzeit, Elternzeit und Kündigungsschutz sowie Möglichkeiten, Pflege und Beruf zu vereinbaren.

**Einschluss:**

- Pflegezeit und Familienpflegezeit: Voraussetzungen, berechtigter Personenkreis, Antrag, Fristen, Höchstdauer (sinngemäß: Höchstdauer der Familienpflegezeit)
- Genehmigungspflicht und Ablehnungsgründe des Arbeitgebers (sinngemäß: Genehmigungspflicht des Arbeitgebers; Ablehnung aus betrieblichen Gründen)
- kurzzeitige Arbeitsverhinderung in akuten Pflegesituationen (sinngemäß: umgangssprachliche Begriffe wie Pflegeurlaub und Pflegetage)
- Anspruch auf Teilzeit und Reduzierung der Arbeitszeit wegen Pflege (sinngemäß: Teilzeitanspruch bei Pflege eines Kindes)
- Finanzielle Ausgleichsmöglichkeiten im Zusammenhang mit arbeitsrechtlichen Pflegefreistellungen und pflegebedingter Arbeitszeitreduzierung (sinngemäß: Arbeitszeitreduzierung ohne Einkommensverlust)
- Kündigungsschutz und Kündigungsrisiko bei pflege- oder krankheitsbedingten Fehlzeiten (sinngemäß: Kündigung durch den Arbeitgeber)
- Rechte und Ansprüche pflegender Arbeitnehmerinnen und Arbeitnehmer gegenüber ihrem Arbeitgeber (sinngemäß: allgemeine Rechte als pflegende erwerbstätige Person)
- Elternzeit und deren Dauer (sinngemäß: Elternzeit über drei Jahre hinaus)
- Arbeitsrechtliche Möglichkeiten flexibler Arbeitszeit- und Arbeitsortgestaltung zur Vereinbarkeit von Pflege und Beruf (sinngemäß: Vereinbarkeit von Pflege und Beruf allgemein)
- Arbeitsrechtliche Voraussetzungen und Möglichkeiten einer Anstellung von Eltern als Fach- oder Pflegekraft für das eigene Kind (sinngemäß: Anstellung als Fachkraft für das eigene Kind)

**Ausschluss:**

- Nicht: Kinderkrankentage, Kinderkrankengeld und Freistellung wegen Erkrankung, Arztterminen oder Krankenhausaufenthalt des Kindes -> D03.
- Nicht: Sonderurlaub und Dienstbefreiung für Beamtinnen und Beamte -> D13.
- Nicht: Pflegeunterstützungsgeld und andere Leistungen der Pflegekasse -> D01.
- Nicht: zulässige wöchentliche Erwerbsstunden neben der Pflege und Renten-, Unfall- oder Arbeitslosenversicherung der Pflegeperson -> D17.
- Nicht: Kranken- und Pflegeversicherungsstatus sowie Beiträge bei Teilzeit oder Selbstständigkeit -> D11.
- Nicht: Persönliches Budget als Leistungsform (Antrag, Verwendung, Zuständigkeit) und Ausfall der Schulbegleitung -> D05.
- Nicht: Kinderbetreuung während der Arbeitszeit und Entlastungsangebote -> D06.
- Nicht: Übersicht über finanzielle Hilfen für pflegende Eltern ohne arbeitsrechtlichen Bezug -> D07.
- Nicht: Rechte gegenüber einem Pflegedienst bei nicht erbrachten Stunden -> D15.
- Nicht: emotionale Überlastung und Erschöpfung durch die Doppelbelastung -> D16.
- Braucht eine Frage beides, beide Domänen.

## D03 Freistellung bei Kinderkrankheit (Leave for a sick child)

**Definition:** Wissen über Freistellungsansprüche erwerbstätiger Eltern bei Erkrankung, Behandlung oder Krankenhausaufenthalt des Kindes, insbesondere Kinderkrankentage und Kinderkrankengeld der gesetzlichen Krankenversicherung einschließlich Sonderregeln für Kinder mit Behinderung.

**Einschluss:**

- Anspruch auf Kinderkrankentage (sinngemäß: umgangssprachliche Bezeichnungen für Kinderkrankentage)
- Anzahl der Kinderkrankentage je Kalenderjahr und deren Zählung (sinngemäß: Zahl der Tage bei gesetzlicher Krankenversicherung)
- zusätzliche Tage und Altersgrenze bei Kindern mit Behinderung (sinngemäß: Regelung für Kinder über 12 Jahre; zusätzliche Tage)
- Kinderkrankengeld der Krankenkasse einschließlich Auszahlung (sinngemäß: Auszahlungsfrist der Krankenkasse)
- Weitere kinderkrankheitsbezogene Freistellungs- und Leistungsansprüche nach Ausschöpfung der Kinderkrankentage (sinngemäß: Tage bereits aufgebraucht)
- Kinderbezogene Freistellungsansprüche bei Erkrankung, Arztterminen, Therapien und Krankenhausaufenthalten des Kindes einschließlich der Frage, ob entsprechende Anlässe zur Inanspruchnahme von Kinderkrankentagen oder Kinderkrankengeld berechtigen (sinngemäß: Freistellung für wichtige Arzttermine)
- Voraussetzungen und Zulässigkeit der Inanspruchnahme von Kinderkrankentagen bei Ausfall der häuslichen Versorgung durch den Pflegedienst (sinngemäß: Ausfall des Pflegedienstes)
- Abgrenzung kinderkrankheitsbezogener Freistellungsansprüche von pflegebedingten Freistellungsansprüchen (sinngemäß: Zuhausebleiben wegen einer Erkältung)
- Anspruch auf Freistellung und Einkommensersatz bei ambulanten medizinischen Terminen des Kindes sowie bei stationärer Aufnahme eines Elternteils als Begleitperson des Kindes

**Ausschluss:**

- Nicht: Pflegezeit, Familienpflegezeit, kurzzeitige Arbeitsverhinderung, Teilzeit und Kündigungsschutz bei häufigen Fehlzeiten -> D02.
- Nicht: Sonderurlaub und Dienstbefreiung für Beamtinnen und Beamte -> D13.
- Nicht: Leistungen der Pflegekasse als Ersatzbetreuung (z. B. Verhinderungspflege) -> D01.
- Nicht: Leistungen der Krankenkasse außerhalb des Kinderkrankengelds (Therapien, Behandlungspflege, Haushaltshilfe) -> D14.
- Nicht: Versicherungsstatus der Eltern in gesetzlicher oder privater Krankenversicherung und Beiträge -> D11.
- Nicht: Rechte gegenüber dem Pflegedienst bei Leistungsausfall -> D15.
- Nicht: Suche nach Ärztinnen, Kliniken, Therapie- und Versorgungsangeboten -> D08.
- Braucht eine Frage beides, beide Domänen.
- Nicht: Pflegeunterstützungsgeld als Lohnersatzleistung bei akuten Pflegesituationen -> D01.

## D04 Pflegegrad und Begutachtung (Care level and needs assessment)

**Definition:** Wissen über die Feststellung der Pflegebedürftigkeit nach SGB XI: Kriterien und Unterschiede der Pflegegrade, Besonderheiten bei Kindern, Antrag auf einen Pflegegrad sowie Begutachtung durch den Medizinischen Dienst einschließlich Höher- und Herabstufung.

**Einschluss:**

- Kriterien und Unterscheidungsmerkmale der Pflegegrade (sinngemäß: Unterschied zwischen Pflegegrad 1 und 2; Kriterien für Pflegegrad 5 gegenüber 4)
- Einschätzung, ob und welcher Pflegegrad bei einer bestimmten Beeinträchtigung oder Diagnose des Kindes zu erwarten ist (sinngemäß: erwartbarer Pflegegrad bei einer bestimmten Diagnose oder Sinnesbeeinträchtigung)
- Selbsteinschätzung der Pflegebedürftigkeit vor einem Antrag (sinngemäß: eigene Einschätzung, ob ein Pflegegrad zu erwarten ist)
- Erstantrag auf einen Pflegegrad (sinngemäß: Vorgehen bei der ersten Beantragung)
- Ablauf und Form der Begutachtung durch den Medizinischen Dienst, Begutachtung von Kindern (sinngemäß: persönliche Begutachtung eines Kindes)
- Höherstufungs- bzw. Verschlechterungsantrag, Herabstufung und Wiederholungsbegutachtung (sinngemäß: Antrag bei Verschlechterung)
- Gesetzliche und verfahrensbezogene Fristen, zulässige Wartezeiten und zeitliche Anforderungen bei der Beantragung, Erstbegutachtung, Höherstufung und Wiederholungsbegutachtung eines Pflegegrads

**Ausschluss:**

- Nicht: Leistungen und Leistungsbeträge, die aus einem Pflegegrad folgen -> D01.
- Nicht: Schwerbehindertenausweis und Feststellung einer Behinderung -> D05.
- Nicht: Behandlungspflege und andere Leistungen der Krankenkasse -> D14.
- Nicht: Widerspruch oder Klage gegen die Einstufung -> D12.
- Nicht: zulässige Erwerbsstunden und soziale Absicherung der Pflegeperson -> D17.
- Nicht: medizinische Versorgungsangebote und Fachkräfte für das Krankheitsbild des Kindes -> D08.
- Braucht eine Frage beides, beide Domänen.
- Nicht: Fristen und Bearbeitungsdauer eines Widerspruchsverfahrens sowie rechtliche Schritte gegen Entscheidungen oder Verfahrensverzögerungen des Sozialleistungsträgers -> D12.

## D05 Teilhaberecht bei Behinderung (Disability participation law)

**Definition:** Wissen über Teilhabeleistungen für Kinder mit Behinderung nach SGB IX und Eingliederungshilferecht, insbesondere Assistenz in Kita und Schule, heilpädagogische Leistungen, Persönliches Budget und Schwerbehindertenausweis, einschließlich Antrag, Zuständigkeit und Einkommensgrenzen.

**Einschluss:**

- Teilhabe- bzw. Kita-Assistenz: Anspruch, Antrag und Rechtsgrundlage (sinngemäß: Teilhabeassistenz bzw. Assistenz im Kindergarten)
- Anspruch, Beantragung und Organisation von Schulbegleitung bzw. Integrationshilfe einschließlich teilhaberechtlicher Handlungsmöglichkeiten bei Ausfall der Begleitkraft (sinngemäß: Ausfall der Begleitkraft in der Schule)
- Gebärdendolmetscher für die Schule (sinngemäß: Gebärdensprachdolmetschen im Schulalltag)
- heilpädagogische Leistungen (sinngemäß: Anspruchsberechtigte für Heilpädagogik)
- Freizeitassistenz (sinngemäß: Assistenz in der Freizeit)
- Persönliches Budget als Form der Leistungserbringung: Begriff, Antrag, zuständige Stelle, Höhe und zulässige Verwendung, insbesondere für Betreuung und Teilhabe (sinngemäß: Begriffsklärung; mögliche Verwendungszwecke)
- Einkommensabhängige Voraussetzungen und Eigenbeteiligung bei Leistungen der Eingliederungshilfe, auch bei deren Inanspruchnahme als Persönliches Budget (sinngemäß: Einkommensgrenze beim Persönlichen Budget)
- Schwerbehindertenausweis: Antrag und zuständige Stelle (sinngemäß: Beantragung des Ausweises)

**Ausschluss:**

- Nicht: schul- und kitarechtliche Fragen ohne Teilhabeleistung (Nachteilsausgleich in der Schule, Ruhen der Schulpflicht, Wahl der Einrichtung, Beförderung) -> D10.
- Nicht: Leistungen der Pflegeversicherung (Pflegegeld, Entlastungsbetrag, Verhinderungs- und Kurzzeitpflege) -> D01.
- Nicht: Pflegegrad und Pflegebegutachtung -> D04.
- Nicht: Hilfsmittel einschließlich Kostenträgerschaft -> D09.
- Nicht: arbeitsrechtliche Folgen eines Assistenzausfalls und Anstellung von Eltern als Fachkraft -> D02.
- Nicht: Suche nach Betreuungs-, Ferien- und Freizeitangeboten ohne Leistungsanspruch -> D06.
- Nicht: Übersicht über finanzielle Hilfen ohne Bezug zu Teilhabeleistungen -> D07.
- Nicht: Widerspruch gegen Bescheide des Eingliederungshilfe- oder Jugendhilfeträgers -> D12.
- Braucht eine Frage beides, beide Domänen.
- Nicht: Anspruch auf Grundsicherung und andere existenzsichernde Sozialleistungen einschließlich der hierfür geltenden Einkommens- und Vermögensgrenzen -> D19.
- Nicht: praktische Auswahl, Einführung und Anwendung pädagogischer oder therapeutisch orientierter Fördermethoden im Alltag des Kindes -> D20.

## D06 Entlastungs- und Betreuungsangebote (Respite and childcare services)

**Definition:** Wissen über konkrete Entlastungs-, Betreuungs- und Freizeitangebote für Familien mit pflegebedürftigen oder behinderten Kindern und deren Zugang, etwa Ersatzbetreuung, Ferienbetreuung, Urlaubsangebote sowie Unterstützung Alleinerziehender und selbst erkrankter Eltern.

**Einschluss:**

- Suche nach Ersatzpflege- oder Betreuungspersonen (sinngemäß: Suche nach einer Vertretung; Betreuung des Kindes durch Dritte)
- Betreuung des Kindes während der Erwerbstätigkeit (sinngemäß: Betreuung während der eigenen Arbeitszeit)
- Ferienbetreuung und Freizeitangebote für Kinder mit Behinderung (sinngemäß: Ferienbetreuung für Kinder mit Behinderung)
- Auffinden und Zugang zu geeigneten Urlaubs- und Reiseangeboten für Familien mit behinderten Kindern (sinngemäß: Unterstützung bei Urlaubsreisen mit einem Kind mit Behinderung)
- Konkrete Betreuungs- und Entlastungsangebote für alleinerziehende pflegende Eltern (sinngemäß: Angebote für Alleinerziehende)
- Betreuungs- und Entlastungsangebote zur Sicherstellung der Versorgung des Kindes während der Erwerbstätigkeit der Eltern (sinngemäß: Entlastung für erwerbstätige Mütter)
- Auffinden und Organisation konkreter Ersatzbetreuungs- und Entlastungsangebote bei eigener Erkrankung des pflegenden Elternteils (sinngemäß: eigene körperliche Erkrankung der pflegenden Person)

**Ausschluss:**

- Nicht: Anspruch, Höhe und Abrechnung von Verhinderungspflege, Kurzzeitpflege und Entlastungsbetrag -> D01.
- Nicht: Assistenzleistungen in Kita und Schule sowie Persönliches Budget -> D05.
- Nicht: Wahl der Kita oder Schule und Beförderung dorthin -> D10.
- Nicht: Haushaltshilfe als Leistung der Krankenkasse -> D14.
- Nicht: arbeitsrechtliche Freistellung und Arbeitszeitgestaltung -> D02.
- Nicht: emotionale Überlastung, Erschöpfung und psychosoziale Beratung -> D16.
- Braucht eine Frage beides, beide Domänen.
- Nicht: spezialisierte palliative Versorgungsangebote und Kinderhospize einschließlich ihrer Zielgruppen und Zugangsvoraussetzungen -> D08.

## D07 Leistungsübergreifende finanzielle Hilfen (Cross-scheme financial support)

**Definition:** Wissen über trägerübergreifende finanzielle Unterstützungsmöglichkeiten für pflegende Eltern, insbesondere die Orientierung zwischen unterschiedlichen Leistungssystemen, ergänzende Finanzierungsmöglichkeiten und nichtstaatliche Fördermittel.

**Einschluss:**

- Trägerübergreifende Orientierung über finanzielle Unterstützungsmöglichkeiten für pflegende Eltern (sinngemäß: allgemeine Frage nach finanziellen Hilfen für pflegende Elternteile)
- Identifikation zusätzlicher finanzieller Hilfen außerhalb bereits bekannter oder bezogener Leistungen (sinngemäß: Hilfen zusätzlich zum Pflegegeld)
- Orientierung über unterschiedliche Finanzierungsmöglichkeiten für die Betreuung eines pflegebedürftigen oder behinderten Kindes (sinngemäß: Geldleistungen für die Betreuung des Kindes)
- Auffinden von Stiftungen und alternativen Fördermöglichkeiten (sinngemäß: Suche nach Stiftungen)
- Allgemeine Fragen nach verfügbaren Leistungen und Hilfen, sofern aus der Anfrage oder ihrem Gesprächskontext ein leistungsübergreifender finanzieller Unterstützungsbedarf hervorgeht

**Ausschluss:**

- Nicht: Fragen zu einer benannten Leistung der Pflegeversicherung oder nach Mitteln der Pflegekasse -> D01.
- Nicht: Persönliches Budget und Leistungen der Eingliederungshilfe -> D05.
- Nicht: Kostenübernahme durch die Krankenkasse -> D14.
- Nicht: Finanzierung von Hilfsmitteln -> D09.
- Nicht: Einkommensausgleich bei pflegebedingter Arbeitszeitreduzierung -> D02.
- Nicht: steuerliche Behandlung pflegebezogener Zahlungen -> D18.
- Braucht eine Frage beides, beide Domänen.
- Nicht: Anspruchsvoraussetzungen, Beantragung und Berechnung konkret benannter existenzsichernder Sozialleistungen, insbesondere Grundsicherung -> D19.
- Nicht: unspezifische Fragen nach Leistungen, bei denen auch anhand des Gesprächskontextes kein finanzieller Unterstützungsbedarf erkennbar ist.

## D08 Medizinisch-therapeutische Versorgungsstrukturen (Medical and therapeutic care)

**Definition:** Wissen über spezialisierte medizinische, therapeutische und palliative Versorgungsstrukturen für Kinder mit Erkrankung oder Behinderung, einschließlich ihrer Aufgaben, Zielgruppen und Zugangsvoraussetzungen sowie des Auffindens und der Auswahl geeigneter Fachkräfte, Versorgungsteams und Einrichtungen.

**Einschluss:**

- Auffinden geeigneter spezialisierter medizinischer und palliativer Versorgungsteams für Kinder mit Erkrankung oder Behinderung (sinngemäß: Suche nach einem Kinderpalliativteam)
- Auffinden und Auswahl geeigneter Fachärztinnen und Fachärzte, Kliniken, Therapeutinnen und Therapeuten sowie medizinisch-therapeutischer Einrichtungen entsprechend dem Versorgungsbedarf des Kindes
- Aufgaben, Zielgruppen, Zugangsmöglichkeiten und versorgungsbezogene Aufnahmevoraussetzungen spezialisierter medizinischer, therapeutischer und palliativer Einrichtungen und Versorgungsteams
- Angebote, Zielgruppen und Zugangsvoraussetzungen von Kinderhospizen und spezialisierten Kinderpalliativdiensten

**Ausschluss:**

- Nicht: Kostenübernahme medizinischer Leistungen durch die Krankenkasse -> D14.
- Nicht: Hilfsmittel -> D09.
- Nicht: zu erwartender Pflegegrad bei einer bestimmten Diagnose -> D04.
- Nicht: Freistellung von der Arbeit für Arzttermine und Krankenhausaufenthalte -> D03.
- Braucht eine Frage beides, beide Domänen.
- Nicht: sozialrechtliche Leistungsansprüche und Kostenübernahme für medizinische, therapeutische und palliative Versorgungsangebote durch die gesetzliche Krankenkasse -> D14.
- Nicht: allgemeine Entlastungs-, Betreuungs- und Freizeitangebote außerhalb spezialisierter medizinischer, therapeutischer oder palliativer Versorgungsstrukturen -> D06.
- Nicht: praktische Anwendung pädagogischer und therapeutisch orientierter Fördermethoden durch Eltern im Alltag des Kindes -> D20.

## D09 Hilfsmittelversorgung (Assistive device provision)

**Definition:** Wissen über Hilfsmittel für Kinder mit Behinderung oder Pflegebedarf: was als Hilfsmittel gilt, wie Antrag und Versorgung ablaufen und welcher Kostenträger zuständig ist, auch bei Zweit- oder Mehrfachausstattung.

**Einschluss:**

- Begriff und Einordnung von Hilfsmitteln (sinngemäß: Begriffsklärung; Einordnung eines konkreten Alltagsgegenstands)
- Ablauf der Hilfsmittelversorgung und Antrag (sinngemäß: Ablauf der Versorgung; Beantragung)
- zuständiger Kostenträger für Hilfsmittel (sinngemäß: Frage nach dem Kostenträger)
- Zweit- und Mehrfachversorgung, z. B. für Kita oder Schule (sinngemäß: zweiter Rollstuhl für die Kita)

**Ausschluss:**

- Nicht: Assistenz- und Teilhabeleistungen in Kita und Schule -> D05.
- Nicht: Wahl der Kita oder Schule und Beförderung dorthin -> D10.
- Nicht: übrige Leistungen der Krankenkasse (Therapien, Behandlungspflege, Intensivpflege) -> D14.
- Nicht: Suche nach medizinischen Fachkräften und Einrichtungen -> D08.
- Nicht: Übersicht über finanzielle Hilfen ohne Hilfsmittelbezug -> D07.
- Nicht: Widerspruch gegen die Ablehnung eines Hilfsmittels -> D12.
- Braucht eine Frage beides, beide Domänen.
- Nicht: pädagogische oder therapeutisch orientierte Methoden zur Förderung der Kommunikation und anderer Alltagskompetenzen des Kindes, einschließlich der praktischen Einführung entsprechender Kommunikationsmethoden -> D20.

## D10 Kita- und Schulinklusion (Daycare and school inclusion)

**Definition:** Wissen über schul- und kitarechtliche Regelungen der Länder für Kinder mit Behinderung, etwa Nachteilsausgleiche, Schulpflicht und deren Ruhen, Wahl einer geeigneten Kita oder Schule sowie Beförderung dorthin.

**Einschluss:**

- Schulbezogene Nachteilsausgleiche für Kinder mit Behinderung (sinngemäß: Nachteilsausgleich in der Schule)
- Ruhen der Schulpflicht (sinngemäß: Kind kann die Schule nicht besuchen)
- Auswahl geeigneter Kita- und Schulformen bzw. Einrichtungen entsprechend den behinderungsbedingten Anforderungen des Kindes (sinngemäß: passende Kita bei hohem Pflegegrad)
- Organisation und schul- bzw. kitabezogene Regelungen der Beförderung zur besuchten Einrichtung (sinngemäß: Fahrdienst zu einer weit entfernten Kita)
- Landesspezifische Kita- und Schulregelungen zur Aufnahme, Beschulung und zum Besuch der Einrichtung durch Kinder mit Behinderung

**Ausschluss:**

- Nicht: Kita-, Schul- und Teilhabeassistenz, Schulbegleitung und Gebärdendolmetscher -> D05.
- Nicht: Betreuung außerhalb von Kita und Schule, Ferien- und Freizeitbetreuung -> D06.
- Nicht: Hilfsmittel für den Kita- oder Schulbesuch -> D09.
- Braucht eine Frage beides, beide Domänen.

## D11 Krankenversicherungsstatus und Beiträge (Health insurance status and contributions)

**Definition:** Wissen über Versicherungsstatus und Beitragspflichten von Eltern und Kindern in gesetzlicher und privater Krankenversicherung, insbesondere Verbleib, Wechsel und Beitragstragung bei pflegebedingter Teilzeit, Einkommensänderung oder Selbstständigkeit.

**Einschluss:**

- Versicherungsrechtlicher Status von Eltern und Kind in der gesetzlichen oder privaten Krankenversicherung einschließlich Versicherungspflicht, Verbleib und Wechsel des Versicherungsverhältnisses
- Verbleib in der privaten Krankenversicherung bei pflegebedingter Teilzeit und Unterschreiten der Versicherungspflichtgrenze (sinngemäß: Unterschreiten der Versicherungspflichtgrenze in der privaten Krankenversicherung)
- Beitragstragung bei Selbstständigkeit (sinngemäß: Beitragszahlung bei Selbstständigkeit)
- Fortbestand des Krankenversicherungsschutzes bei Einkommensänderung

**Ausschluss:**

- Nicht: Leistungsansprüche gegenüber der Krankenkasse -> D14.
- Nicht: Kinderkrankentage und Kinderkrankengeld -> D03.
- Nicht: Renten-, Unfall- und Arbeitslosenversicherung der Pflegeperson -> D17.
- Nicht: arbeitsrechtlicher Anspruch auf Teilzeit -> D02.
- Braucht eine Frage beides, beide Domänen.

## D12 Sozialrechtlicher Rechtsschutz (Legal remedies in social law)

**Definition:** Wissen über Rechtsbehelfe gegen Entscheidungen und Verfahrensverzögerungen von Sozialleistungsträgern, insbesondere Einlegung, Form, Begründung, Fristen, Ablauf und Bearbeitungsdauer eines Widerspruchsverfahrens sowie sozialgerichtliche Rechtsschutzmöglichkeiten einschließlich Eilverfahren.

**Einschluss:**

- Sozialverfahrensrechtliche Voraussetzungen, Form, Aufbau und Einlegung eines Widerspruchs gegen Entscheidungen von Sozialleistungsträgern (sinngemäß: Widerspruch gegen den Bescheid einer Krankenkasse formulieren; Unterstützung beim Widerspruch)
- Anforderungen an die Begründung eines Widerspruchs als Rechtsbehelf
- Widerspruchsfristen
- Voraussetzungen und Verfahren des einstweiligen Rechtsschutzes vor dem Sozialgericht (sinngemäß: Eilverfahren vor dem Sozialgericht)
- Ablauf und Bearbeitungsdauer nach Einlegung eines Widerspruchs
- rechtliche Fristen für die Bearbeitung von Widersprüchen durch Sozialleistungsträger
- rechtliche Handlungsmöglichkeiten bei ausbleibenden Entscheidungen oder verzögerter Bearbeitung durch Sozialleistungsträger

**Ausschluss:**

- Nicht: Anspruchsvoraussetzungen von Leistungen der Pflegeversicherung -> D01.
- Nicht: Einstufung in einen Pflegegrad -> D04.
- Nicht: Teilhabeleistungen und Persönliches Budget -> D05.
- Nicht: Hilfsmittel -> D09.
- Nicht: Leistungen der Krankenkasse -> D14.
- Braucht eine Frage beides, beide Domänen.
- Nicht: reguläre Fristen und Wartezeiten bei der Beantragung, Feststellung oder Wiederbegutachtung eines Pflegegrads ohne Frage nach Rechtsschutzmöglichkeiten -> D04.
- Nicht: materielle Anspruchsvoraussetzungen existenzsichernder Sozialleistungen -> D19.

## D13 Beamtenrecht für Pflegende (Civil service law for caregivers)

**Definition:** Wissen über beamtenrechtliche Regelungen für pflegende Eltern im öffentlichen Dienst, insbesondere Sonderurlaub und Dienstbefreiung wegen Erkrankung, Therapie oder Behandlung des Kindes.

**Einschluss:**

- Sonderurlaub für Beamtinnen und Beamte bei Therapien des Kindes und dessen Häufigkeit (sinngemäß: Sonderurlaub für Beamtinnen bei Therapien)
- Freistellung bei Erkrankung des Kindes für Beamtinnen und Beamte

**Ausschluss:**

- Nicht: Kinderkrankentage und Kinderkrankengeld für gesetzlich versicherte Arbeitnehmerinnen und Arbeitnehmer -> D03.
- Nicht: Pflegezeit, Familienpflegezeit, Teilzeit und Kündigungsschutz für Arbeitnehmerinnen und Arbeitnehmer -> D02.
- Braucht eine Frage beides, beide Domänen.

## D14 Leistungen gesetzlicher Krankenversicherung (Statutory health insurance benefits)

**Definition:** Wissen über Leistungsansprüche gegenüber der gesetzlichen Krankenkasse bei Erkrankung oder Behinderung des Kindes, etwa Therapien, Behandlungspflege, außerklinische Intensivpflege und Haushaltshilfe, sowie deren Voraussetzungen und Kostenübernahme.

**Einschluss:**

- Leistungsansprüche und Kostenübernahme für Therapien durch die gesetzliche Krankenversicherung, einschließlich Intensivtherapien (sinngemäß: Kostenübernahme für eine Intensivtherapie)
- Leistungsansprüche und Voraussetzungen der außerklinischen Intensivpflege (sinngemäß: außerklinische Intensivpflege)
- Anspruchsvoraussetzungen und Kostenübernahme bei Behandlungspflege bzw. häuslicher Krankenpflege (sinngemäß: Voraussetzungen für Behandlungspflege)
- Anspruch und Voraussetzungen der Haushaltshilfe als Krankenversicherungsleistung, insbesondere bei Krankenhausaufenthalt des Kindes mit Begleitperson (sinngemäß: Haushaltshilfe durch den Partner)
- Sozialrechtliche Leistungsansprüche, Anspruchsvoraussetzungen und Kostenübernahme für spezialisierte palliative Versorgung und hospizliche Versorgung durch die gesetzliche Krankenversicherung

**Ausschluss:**

- Nicht: Kinderkrankentage und Kinderkrankengeld -> D03.
- Nicht: Hilfsmittel -> D09.
- Nicht: Versicherungsstatus in gesetzlicher oder privater Krankenversicherung und Beiträge -> D11.
- Nicht: Leistungen der Pflegekasse -> D01.
- Nicht: Pflegegrad und Pflegebegutachtung -> D04.
- Nicht: Suche nach Ärztinnen, Kliniken und spezialisierten Versorgungsteams -> D08.
- Nicht: Rechte gegenüber einem Pflegedienst bei nicht erbrachten Stunden -> D15.
- Nicht: Entlastungs- und Betreuungsangebote ohne Krankenkassenleistung -> D06.
- Nicht: Übersicht über finanzielle Hilfen ohne Benennung der Krankenkasse -> D07.
- Nicht: Widerspruch gegen Bescheide der Krankenkasse -> D12.
- Braucht eine Frage beides, beide Domänen.
- Nicht: Aufgaben, Zielgruppen und versorgungsbezogene Zugangsvoraussetzungen medizinischer, therapeutischer und palliativer Einrichtungen einschließlich Kinderhospizen ohne Frage nach einem konkreten Leistungsanspruch gegenüber der Krankenkasse -> D08.
- Nicht: praktische Anwendung therapeutisch orientierter Fördermethoden durch Eltern im Alltag des Kindes -> D20.

## D15 Pflegevertragsrecht (Care contract law)

**Definition:** Wissen über Rechte und Pflichten aus Verträgen mit Pflegediensten, insbesondere Ansprüche und Handlungsmöglichkeiten der Familie, wenn vereinbarte Pflegestunden oder Leistungen nicht erbracht werden.

**Einschluss:**

- Vertragliche Rechte und Handlungsmöglichkeiten von Familien bei Nichterbringung vereinbarter Pflegeleistungen oder Pflegestunden (sinngemäß: Pflegedienst erbringt vereinbarte Stunden nicht)
- vertragliche Pflichten des Pflegedienstes gegenüber der Familie hinsichtlich der vereinbarten Leistungserbringung

**Ausschluss:**

- Nicht: Anspruch auf Pflegesachleistungen gegenüber der Pflegekasse -> D01.
- Nicht: Anspruch auf außerklinische Intensivpflege gegenüber der Krankenkasse -> D14.
- Nicht: Kinderkrankentage, wenn der Pflegedienst ausfällt -> D03.
- Nicht: Anpassung der eigenen Arbeitszeit wegen Ausfall des Pflegedienstes -> D02.
- Braucht eine Frage beides, beide Domänen.

## D16 Psychosoziale Unterstützung (Psychosocial support)

**Definition:** Wissen über psychosoziale Beratungs- und Unterstützungsangebote für pflegende Eltern bei emotionaler Belastung, Erschöpfung, Überforderung oder dem Gefühl, mit der Pflegesituation allein gelassen zu sein.

**Einschluss:**

- Psychosoziale Unterstützungs- und Beratungsmöglichkeiten bei Erschöpfung, Überlastung und Überforderung pflegender Eltern (sinngemäß: Äußerungen von Erschöpfung und Überforderung)
- psychosoziale Unterstützung bei Burnout-Gefährdung pflegender Eltern
- Unterstützungs- und Beratungsmöglichkeiten bei wahrgenommener gesellschaftlicher Isolation und fehlender Unterstützung (sinngemäß: Gefühl, allein gelassen zu werden; Sorge, wie es weitergehen soll)
- Auffinden und Zugang zu psychosozialer Beratung und psychologischer Unterstützung für pflegende Eltern

**Ausschluss:**

- Nicht: konkrete Entlastungs- und Betreuungsangebote -> D06.
- Nicht: arbeitsrechtliche Möglichkeiten zur Vereinbarkeit von Pflege und Beruf -> D02.
- Braucht eine Frage beides, beide Domänen.

## D17 Soziale Sicherung der Pflegeperson (Social security of caregivers)

**Definition:** Wissen über die sozialversicherungsrechtliche Absicherung pflegender Eltern und Ersatzpflegepersonen aufgrund der Pflege, insbesondere Renten-, Unfall- und Arbeitslosenversicherung sowie die dafür maßgebliche zulässige Erwerbstätigkeit neben der Pflege.

**Einschluss:**

- Auswirkungen von Umfang und Dauer der Erwerbstätigkeit neben der Pflege auf die sozialversicherungsrechtliche Absicherung der Pflegeperson (sinngemäß: zulässige Wochenstunden Erwerbstätigkeit)
- Sozialversicherungsrechtlicher Schutz von Ersatzpflegepersonen aufgrund ihrer Pflegetätigkeit (sinngemäß: Versicherungsschutz der Ersatzpflegeperson)
- Sozialversicherungsrechtliche Absicherung und Beitragstragung bei eingeschränkter oder fehlender Verfügbarkeit für den Arbeitsmarkt aufgrund der Pflegetätigkeit (sinngemäß: Beitragstragung, wenn die Pflegeperson dem Arbeitsmarkt nicht zur Verfügung steht)

**Ausschluss:**

- Nicht: Kranken- und Pflegeversicherungsstatus sowie Beiträge der Eltern -> D11.
- Nicht: Leistungen der Pflegekasse für das Kind (Pflegegeld, Verhinderungspflege) -> D01.
- Nicht: arbeitsrechtliche Arbeitszeitreduzierung und Freistellung -> D02.
- Nicht: Feststellung des Pflegegrads -> D04.
- Nicht: Steuerfreiheit von Zahlungen an Ersatzpflegepersonen -> D18.
- Braucht eine Frage beides, beide Domänen.

## D18 Steuerrecht der Pflege (Tax law in caregiving)

**Definition:** Wissen über die steuerliche Behandlung pflegebezogener Zahlungen, insbesondere Steuerfreiheit und steuerfreie Höchstbeträge, wenn Leistungen wie die Verhinderungspflege an Pflege- oder Ersatzpflegepersonen weitergegeben werden.

**Einschluss:**

- Steuerliche Behandlung und Voraussetzungen der Steuerbefreiung von Zahlungen aus der Verhinderungspflege an Ersatzpflegepersonen (sinngemäß: Steuerfreiheit der Zahlung an eine Ersatzpflegeperson)
- Höhe und Grenzen steuerfreier Zahlungen an Ersatzpflegepersonen (sinngemäß: Höhe der steuerfreien Zahlung)

**Ausschluss:**

- Nicht: Anspruch, Höhe und Abrechnung der Verhinderungspflege -> D01.
- Nicht: Sozialversicherungsschutz von Ersatzpflegepersonen -> D17.
- Nicht: Übersicht über finanzielle Hilfen ohne steuerlichen Bezug -> D07.
- Braucht eine Frage beides, beide Domänen.

## D19 Existenzsichernde Sozialleistungen (Income support and minimum-income benefits)

**Definition:** Wissen über existenzsichernde Sozialleistungen für Kinder, Jugendliche und Erwachsene mit Behinderung sowie deren Familien, insbesondere Grundsicherung und andere bedarfsabhängige Leistungen zur Sicherung des Lebensunterhalts, einschließlich Anspruchsvoraussetzungen, Beantragung, Leistungshöhe und Berücksichtigung von Einkommen und Vermögen.

**Einschluss:**

- Anspruchsvoraussetzungen, Beantragung und zuständige Leistungsträger der Grundsicherung
- existenzsichernde Sozialleistungen bei Behinderung oder Erwerbsminderung
- altersbezogene und erwerbsfähigkeitsbezogene Anspruchsvoraussetzungen
- Höhe und Berechnung existenzsichernder Sozialleistungen
- Berücksichtigung von Einkommen, Vermögen und Unterhaltspflichten bei der Leistungsgewährung
- Auswirkungen anderer bezogener Leistungen auf konkrete existenzsichernde Sozialleistungsansprüche

**Ausschluss:**

- Nicht: leistungsübergreifende Orientierung über finanzielle Unterstützungsmöglichkeiten ohne Bezug zu einer konkreten existenzsichernden Sozialleistung -> D07.
- Nicht: Leistungen der Eingliederungshilfe, Persönliches Budget und teilhaberechtliche Einkommensgrenzen -> D05.
- Nicht: Leistungen der Pflegeversicherung -> D01.
- Nicht: arbeitsrechtliche Freistellungen und Einkommensausgleich bei pflegebedingter Arbeitszeitreduzierung -> D02.
- Nicht: sozialversicherungsrechtliche Absicherung von Pflegepersonen -> D17.
- Nicht: Widerspruch gegen Bescheide über existenzsichernde Sozialleistungen -> D12.
- Braucht eine Frage beides, beide Domänen.

## D20 Alltagspraktische Förderung des Kindes (Everyday developmental support for children)

**Definition:** Wissen über pädagogische und therapeutisch orientierte Fördermethoden, mit denen Eltern die Kommunikation, Entwicklung, Selbstständigkeit und Alltagskompetenzen ihres Kindes mit Behinderung oder Pflegebedarf im häuslichen und familiären Alltag unterstützen können.

**Einschluss:**

- Auswahl, Einführung und Anwendung pädagogischer oder therapeutisch orientierter Fördermethoden im Familienalltag
- praktische Unterstützung der Kommunikation des Kindes, einschließlich unterstützter und gestützter Kommunikation als erfragte Methoden
- Förderung entwicklungsbezogener Fähigkeiten und Alltagskompetenzen des Kindes
- praktische Unterstützung beim Erlernen und Einüben alltagsbezogener Fähigkeiten
- Voraussetzungen, Eignung, Grenzen und sichere Anwendung entsprechender Fördermethoden durch Eltern

**Ausschluss:**

- Nicht: Auffinden und Auswahl geeigneter medizinischer oder therapeutischer Fachkräfte, Versorgungsteams und Einrichtungen -> D08.
- Nicht: Einordnung, Beantragung, Finanzierung und Versorgung mit Kommunikations- oder anderen Hilfsmitteln -> D09.
- Nicht: rechtlicher Anspruch auf heilpädagogische Leistungen, Assistenz und andere Teilhabeleistungen -> D05.
- Nicht: Leistungsanspruch und Kostenübernahme für Therapien durch die gesetzliche Krankenkasse -> D14.
- Nicht: psychosoziale Unterstützung der pflegenden Eltern -> D16.
- Braucht eine Frage beides, beide Domänen.

## Change log before freezing

Changes after the coverage check on 30 randomly drawn questions outside the validation sample (German, as recorded):

| Finding | Decision | Rationale |
|---|---|---|
| Grundsicherung nicht abgedeckt | D19 ergänzen | Eigenständiges sozialrechtliches Fachwissensgebiet; keine Erweiterung von D07. |
| Praktisches Förderwissen nicht abgedeckt | D20 ergänzen | Methodenwissen unterscheidet sich von Versorgungsstrukturen, Hilfsmittelversorgung und Leistungsansprüchen. |
| Einkommensersatz bei medizinischen Terminen und stationärer Begleitung nicht ausdrücklich benannt | D03 Include und Exclude präzisieren | Explizite Abdeckung kinderkrankheitsbezogener Freistellung und Abgrenzung zu D01. |
| Fristen der Begutachtung nur implizit abgedeckt | D04 Include und Exclude ergänzen | Verfahrensfristen von Rechtsschutzmöglichkeiten unterscheiden. |
| Neue angrenzende Wissensgebiete | D05 Exclude ergänzen | Abgrenzung von Teilhaberecht zu Existenzsicherung und praktischem Förderwissen. |
| Mehrdeutiger Entlastungsbegriff | D06 Exclude ergänzen | Allgemeine Entlastung von spezialisierter palliativer Versorgung unterscheiden. |
| Gefahr einer unspezifischen Auffangdomäne | D07 Include und Exclude präzisieren | Leistungsübergreifende Orientierung von konkreten Leistungsansprüchen und unklaren Anfragen unterscheiden. |
| Zugangsvoraussetzungen palliativer Angebote nicht explizit abgedeckt | D08 Definition, Include und Exclude anpassen | Fachliche Versorgungsstrukturen von Leistungsrecht und Fördermethoden abgrenzen. |
| Potenzielle Überschneidung mit Kommunikationshilfsmitteln | D09 Exclude ergänzen | Hilfsmittelversorgung von praktischem Methodenwissen unterscheiden. |
| Weiterer Ablauf von Widerspruchsverfahren unzureichend expliziert | D12 Definition, Include und Exclude anpassen | Bearbeitungsfristen und Rechtsschutz bei Verfahrensverzögerungen explizit erfassen. |
| Unklare Grenze zwischen Versorgungsstruktur und Leistungsanspruch | D14 Include und Exclude präzisieren | Palliative Versorgungsleistungen bei erforderlichem GKV-Leistungswissen erfassen. |
| Neue angrenzende Domäne | D01, D02, D17 Exclude ergänzen | Spiegelbildliche Abgrenzung zur Existenzsicherung. |
| Neue angrenzende Domäne | D16 Exclude ergänzen | Förderung des Kindes von psychosozialer Unterstützung der Eltern unterscheiden. |
