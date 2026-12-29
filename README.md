# Ishockey

Top-down ishockey i retro arkade-stil på en lodret bane. Spillet kører i browseren på både mobil og computer. Det hele ligger i én `index.html` uden afhængigheder.

**Aktuel version: Ishockey 0.33.1 · Over målet**

## Spil som app (fuld skærm)
Åbn spillet via GitHub Pages på mobilen og vælg **Føj til hjemmeskærm**. I Safari ligger den under Del-knappen, i Chrome under menuen ⋮. Så starter spillet i fuld skærm uden browserlinje, med sit eget ikon, og det kan spilles offline. På Android går spillet også i fuld skærm, når en kamp starter, og der er en knap til fuld skærm i hovedmenuen. Du kan spille med telefonen både på højkant og på tværs.

## Turneringer
Vælg **Turneringer** i hovedmenuen, og vælg derefter mellem:
- **Metal Ligaen · DM-slutspil:** 8 af de 9 danske hold spiller knockout med kvartfinale, semifinale og finale.
- **NHL · Stanley Cup:** 16 af de 32 NHL-hold spiller knockout over fire runder, med Stanley Cup-finalen til sidst.
- Vælg dit hold og spil én kamp ad gangen. De andre kampe i runden bliver afgjort automatisk. Taber du, er du ude.
- Uafgjort afgøres i sudden death-overtid: første mål vinder.
- Turneringen bliver gemt i browseren, så du kan fortsætte senere. Begge turneringer kan køre på samme tid.

I **Kamp** og **2 spillere** vælger du først liga (Metal Ligaen, NHL eller Fantasihold) og derefter holdene.

## Arenaer og publikum
- Publikum er hjemmeholdets fans i hjemmeholdets farver. Udeholdets fans sidder i en lille blok i et hjørne.
- Når hjemmeholdet scorer, rejser hjemmefansene sig og jubler med arme og halstørklæder. Når udeholdet scorer, er det kun udebaneblokken, der jubler.
- **Gigantium (Sparekassen Danmark Arena):** Når Aalborg Pirates spiller hjemme, foregår kampen i Gigantium, tegnet ud fra billeder af hallen. Der er to tribuner hele vejen rundt: en nedre ring med sorte sæder og lyse betontrapper og en øvre ring bag glasrækværk, med et rødt LED-bånd imellem. Over den ene ende hænger Dannebrog og trøjebannere. Banderne er hvide med blå kant, der er en stor rød cirkel midt på isen, og man kan se banens runde hjørner.

## Styring
- **Mobil:** Joysticket står altid synligt nederst til venstre. Sæt fingeren hvor som helst i venstre side, så flytter joysticket derhen, og træk for at skøjte. Den store knap **SKYD** skyder, når du har pucken: hold den inde for et hårdere skud, og slip for at skyde. Uden pucken kan du lave et hit: tryk lige når du skøjter ind i en modstander. Med den rigtige timing vælter han af og til (omkring hvert tiende forsøg), og har han pucken, vinder du den. Ellers er det bare et stokketjek. At køre ind i en modstander vælter ham aldrig. Trykker du SKYD, mens pucken er på vej til dig, skyder du den direkte på mål (one-timer). Den lille knap **PASS** afleverer til medspilleren i den retning, du peger.
- **Tastatur:** Piletaster eller WASD. **Shift** skyder (og laver hits og one-timers uden puck), og det gør mellemrum og Z også. **-** afleverer, og det gør X også. P eller Escape er pause.
- **2 spillere på ét tastatur (også Mac):**
  - Spiller 1 (grøn ring): piletaster, **højre Shift** skyder, **-** afleverer.
  - Spiller 2 (lyseblå ring): WASD, **F** skyder, **G** afleverer.
- **Udspil fra målmanden:** Når din målmand griber pucken, viser en bjælke over ham, at du har cirka 2 sekunder. Tryk PASS, så spiller han pucken roligt ud til en af de to nærmeste medspillere, helst den der står ude ved siden. Hvis du peger med joysticket, går den den vej. Når tiden løber ud, bliver der face-off.
- Den spiller, du styrer, har en grøn ring med en pil i den retning, du peger, og en lille trekant over hovedet. Modstanderen med pucken har en orange markering, og pucken har et varmt lys under sig.

## Indstillinger
Sværhedsgrad (Let/Normal/Svær) · Periodelængde (1–3 min) · Icing og offside (slået fra som standard) · Lyd.

## Versioner
Navngivning: **Ishockey 0.x.x · Navn**. En større ændring hæver første x, en mindre ændring hæver andet x, og hver version får et navn. Hver version udkommer både som HTML (`index.html` og `game.html`, og som `ishockey-0.x.x.html`) og som artifact, og versionsnummeret står i titlen på begge.

### Ishockey 0.33.1 · Over målet
- **Færre skud over målet:** cirka hvert fjerde af de skud, der før gik over, gør det stadig. Resten bliver holdt under overliggeren.
- **Høje pucke kan ses:** pucken bliver større og løfter sig med en lys hale i en bue, mens skyggen bliver nede på isen.
- **Rettet:** en puck, der flyver over målet, fortsætter nu bag det eller ruller af nettets top. Før kunne den ramme en usynlig væg og falde ned i målet uden at tælle.

### Ishockey 0.33.0 · Stolpe ind
- **Stolpeskud:** fem nye lyde fra rigtige NHL-kampe: et hårdt smæk og en kort, høj tone.
- **Stolpe ind:** først pinget, så jublen, så hornet. Før sukkede publikum, og hornet overdøvede stolpen.
- **Stolpe ud:** publikum når at holde vejret et øjeblik, før de sukker.
- **Jubel:** ny jubel ved hjemmemål, bygget af optagelser af ishockeypublikum. Den er tættere og lysere og varer længere.

### Ishockey 0.32.2 · Ægte stolpe
- Stolpeskud er nu den rene optagelse af et skud på en målstolpe på en ishockeybane (AudioAlchemyDesigns, Freesound 826197). Der er ikke lagt andre lyde oveni eller skåret i klangen.

### Ishockey 0.32.1 · Stolpeskud
- Stolpeskud har ny lyd: et hårdt slag og en kort metalklang, bygget på en optagelse af en puck mod en rigtig målstolpe. Metalrørene, der klang som en klokke, er væk.
- Puck og skøjter er skruet cirka 30 % ned.

### Ishockey 0.32.0 · Tidlige tryk
- **PASS huskes:** trykker du, lige før pucken når frem, spilles den videre i samme øjeblik, den bliver modtaget. Før blev trykket ignoreret.
- **SKYD huskes længere:** direkte skud virker nu også ved lange afleveringer, når du holder knappen nede.
- Gamle tryk bliver glemt efter cirka et halvt sekund, og et hurtigt dobbelttryk på PASS sender ikke pucken videre ved en fejl.

### Ishockey 0.31.2 · Ægte afleveringer
- Afleveringer og modtagninger bruger nu 13 lyde klippet fra en video af Aalborg Pirates' træning: 7 afleveringer og 6 modtagninger. Hallens sus er fjernet, tonen er ikke ændret.

### Ishockey 0.31.1 · Tungere puck
- Pucken lyder ikke længere som en bordtennisbold: modtagninger, afleveringer, stave mod stave og dommerens indkast er dybere, rundere og lavere, med et blødt gummidunk under.
- De små tik, når en spiller fører pucken, er meget svagere og sjældnere.
- Banden har lidt mere tyngde. Skud, redninger og mållyde er ikke ændret.

### Ishockey 0.31.0 · Lyde fra isen
- Skøjter, stop, stave, afleveringer, håndledsskud, slagskud, bander, glas, stolper, benskinner, handsker, net, tacklinger, fløjter, sirene og målhorn er nu optagelser fra rigtig ishockey og ishaller. 2-8 forskellige optagelser af de fleste lyde, så de ikke gentager sig.
- Nyt publikum optaget til ishockeykampe: en rolig hal, der glider over i jubel, når spillet spidser til. Suk ved store chancer, støn når udeholdet scorer, buh når hjemmeholdet får en udvisning.
- Ny side "Om lydene" under Indstillinger med navne og links på dem, der har optaget lydene.

### Ishockey 0.30.0 · Rigtige lyde
Alle de gamle bip er væk. Spillet bruger nu kun rigtige optagelser (kilder i `lyde/CREDITS.md`).
- **På isen:** skær ved hvert skøjtetag, issprøjt ved hårde stop, stav mod puck, modtagning, dribling, håndledsskud og slagskud med hver sin lyd.
- **Slag:** bande, plexiglas, stolpe, net, målmandens plade og handske, tacklinger, sammenstød og fald. Styrken følger farten.
- **Hallen:** lydene kommer fra det sted på isen, hvor de sker, og har hallens ekko. Dommerfløjte og stort horn.
- **Publikum:** larmen følger kampen. Den stiger, når hjemmeholdet angriber og sidst i en tæt kamp. Der er suk ved nærved-mål, klap ved gode redninger, brøl og horn ved hjemmemål, og tromme og sang i de rolige perioder.
- Lyden stopper ved pause og i menuen, og Lyd til/fra virker med det samme.

### Ishockey 0.29.0 · Kamp om pucken
- **Sværere at tage pucken:** det gælder både dig og modstanderen. Hvert tryk er ét forsøg, og det hjælper ikke at holde knappen nede.
- **Vinklen betyder noget:** forfra er chancen bedst, fra siden mindre og bagfra dårligst. En spiller i fuld fart beskytter pucken bedre.
- **En misset tackling koster:** du mister fart, og puckføreren kommer forbi.
- **Ro på pucken:** en spiller, der lige har fået pucken, kan ikke miste den det første halve sekund. Puckføreren skøjter også lidt hurtigere end før.
- **Modstanderen kommer ud af position:** indimellem står en back for højt, bliver trukket ud til siden eller kigger på pucken i stedet for sin mand. Det sker oftest på Let og sjældnest på Svær.

### Ishockey 0.28.1 · Tydelige markeringer
- **Din spiller:** grønt lys og ring på isen, en pil i den retning, du peger, og en lille trekant over hovedet. Spiller 2 har det samme i lyseblåt.
- **Modstanderen med pucken:** fire orange buer, der drejer langsomt om ham, i stedet for den grå skygge.
- **Pucken:** lidt større og med et varmt lys under sig. Er den løs, breder der sig en svag ring fra den.
- Når du skifter spiller, trækker ringen sig hurtigt sammen om den nye. Pucken er også tydeligere på det lille kort.

### Ishockey 0.28.0 · Bedre skud
- **Skud går mod målet:** peger du nogenlunde mod målet, rammer skuddet mål eller tæt på. Det gælder op til cirka 85 grader skævt tæt på mål og lidt mindre på lang afstand.
- **Joysticket vælger side:** peger du lige på målet, går skuddet mod midten. Peger du til en side, går det mod den side af målet.
- **Variation:** hvert skud lander lidt forskelligt. Nogle rammer stolpen eller går lige forbi, og slagskud spreder mere end håndledsskud.
- **Uden joystick:** er du tæt nok på og vendt mod målet, går skuddet et tilfældigt sted i målet.
- Målmanden er justeret, så der ikke bliver scoret for let. Peger du væk fra målet, går pucken stadig den vej.

### Ishockey 0.27.2 · Udebanetrøjer
- Ligner de to holds trøjer hinanden, spiller udeholdet i udebanetrøje. Det gælder alle hold i Metal Ligaen, NHL og Fantasihold.
- To mørke trøjer skal være meget forskellige, før begge hold beholder dem, for eksempel sort mod mørkeblå.
- Udebanetrøjen er som regel hvid. Er hjemmeholdet lyst, bruges en mørk trøje eller holdets anden farve.
- Når du vælger hold, viser menuen den trøje, udeholdet faktisk spiller i.

### Ishockey 0.27.1 · Spilbare medspillere
- **Modtageren søger pucken:** når du afleverer, skøjter modtageren selv hen til pucken, også selv om du stadig holder joysticket i afleveringens retning. Slipper eller drejer du joysticket, kan du påvirke hans vej lidt.
- **Medspillere gør sig spilbare:** når dit hold har pucken, finder de fri is med åben linje til pucken.
- **Aflevering uden modtager:** den medspiller, der hurtigst kan nå pucken, går efter den.
- Afleveringer spilles mere i fødderne end langt foran modtageren.

### Ishockey 0.27.0 · Nye figurer og ny is
Udseendet er tegnet om. Banen, farten og reglerne er de samme.
- **Spillere:** nye figurer med rigtigt skøjteløb set fra alle vinkler. Der er både venstre- og højrehåndede spillere.
- **Skud:** ved håndledsskud trækkes staven lidt tilbage ude i siden, mens knappen holdes nede. Holdes den længere, bliver det et slagskud.
- **Afleveringer:** lang aflevering, kort vrik med håndleddet og baghånd. Spillet vælger ud fra afstand og retning.
- **Fald og redninger:** nye bevægelser, når spillere tackles eller kaster sig, og når målmanden redder.
- **Is:** tegnet i skærmens opløsning med blank overflade, der spejler lamper, bander og spillere.
- **Mål:** målene har fået dybde, og pucken ligger inde i nettet, når der er scoret.
- **Tilskuere:** nye tilskuere med trøjer, huer, halstørklæder og flag, der jubler ved mål.
- **Hastighed:** på langsomme telefoner slår spillet selv genskin og spejlinger fra.

### Ishockey 0.26.0 · Statistik
- I pauserne og efter kampen kommer der et kort med skud på mål, redninger, tacklinger, face-offs og tid i angreb for begge hold.
- Periodens spiller findes ud fra mål, redninger, tacklinger og skud.
- Et tryk eller en tast går videre med det samme. Ellers fortsætter spillet selv efter cirka 10 sekunder.

### Ishockey 0.25.0 · Ny grafik
Kun udseendet er ændret. Banen, farten og reglerne er de samme.
- **Is:** lys fra loftet, ridser og sne langs banden.
- **Skøjtespor:** svage spor, der falmer, og lidt is-sprøjt ved hårde sving. Isen er ren igen, når en ny periode begynder.
- **Figurer:** tynd mørk kant, lys og skygge samt rygnumre.
- **Bander:** gul sparkekant, skygge på isen, glas og spillere på bænken.
- **Mål:** net med dybde og runde stolper.
- **Arenalys:** mørkere publikum med mobilblitz og lyskegler fra loftet.
- **TV-grafik:** ny måltavle, skudbjælke, udvisningsur, rundt minikort og et banner med målscorerens nummer ved mål.
- **SKYD-knappen** har altid samme tekst og farve. Den gør stadig det, der passer til situationen.

### Ishockey 0.24.0 · Kontekstknap
Den store knap gør nu det, der passer til situationen, og på mobilen skifter teksten og farven på knappen:
- **SKYD:** du har pucken.
- **DIREKTE:** pucken er på vej til dig, og du skyder den videre med det samme.
- **DYK:** pucken er løs lidt væk. Spilleren kaster sig efter den. Tæt på mål prikker han den mod målet, ellers fejer han den til en medspiller. Bagefter skal han lige op igen.
- **TACKL:** i alle andre tilfælde.
- **Skærm:** når du trækker op til et slapshot, stiller nærmeste medspiller sig foran målmanden, som så dækker lidt mindre.

### Ishockey 0.23.0 · Ny gameplay
- **Spurt:** tryk C eller Alt på tastaturet. På mobilen trykker du to gange på venstre side og holder. Den spiller, du styrer, får 18 % ekstra fart i cirka 1,5 sekund. En bjælke under ham viser, hvor meget luft han har tilbage, og det tager cirka 4 sekunder at få den fuld igen. Ved 2 spillere er det højre Alt for spiller 1 og R for spiller 2.
- **Backs skøjter baglæns:** når de forsvarer og trækker sig tilbage med spillet foran sig, vender de front mod pucken og er lidt langsommere.
- **Returer:** cirka 40 % af de skud, målmanden ikke griber, springer ud i slottet, så det kan betale sig at køre efter returen.
- **To skudtyper:** et kort tryk på SKYD er et hurtigt og præcist håndledsskud. Holder du knappen nede, bliver det et slapshot: hårdere, men vildere, og du næsten står stille, mens du trækker op. Målmanden har lettere ved at se det komme, især langt ude fra.
- **Udvisninger og powerplay:** hits i ryggen, albuer og hagning giver 2 minutter i boksen, og holdet spiller med en mand mindre. Et mål i powerplay afslutter udvisningen. Udvisningsuret vises under kampuret. Udvisninger kan slås fra under Indstillinger.
- **Målmanden:** han glider sidelæns i butterfly-stilling med is-sprøjt, når han skal hurtigt fra stolpe til stolpe, og flytter benskinnerne, når han bevæger sig langsomt.
- **Hårde skud:** målmanden tjekker nu puckens hele vej i hver udregning. Før kunne et meget hårdt skud springe forbi ham mellem to udregninger.

### Ishockey 0.22.2 · Backcheck
- Når en center eller wing er kommet bag pucken, mens modstanderen angriber, skøjter han tilbage med op til 25 % ekstra fart.
- I forsvar læser forwards nu, hvor pucken er på vej hen, i stedet for kun at følge den. I en test, hvor forwards startede bag angriberen, var der før 0 af 3 med tilbage, når angriberen nåede slottet. Nu er det 0,28 af 3.

### Ishockey 0.22.1 · Slot i balance
Slotforsvaret ligger nu midt imellem 0.21.9 og 0.22.0, fordi 0.22.0 gjorde det næsten umuligt at score:
- Det bliver afgjort én gang, hver gang en angriber får pucken, om forsvaret lukker slottet for ham. Det sker cirka hver anden gang. Ellers spiller forsvaret som før.
- Den anden back står ved stolpen i den side, angriberen ikke kommer fra, i stedet for direkte i skudlinjen.
- Backen, der går op, holder lidt mere afstand. Centeren falder ikke længere ned i slottet.

Målt på angreb direkte gennem midten:

| | 0.21.9 | 0.22.0 | 0.22.1 |
|---|---|---|---|
| Angriberen når slottet | 95-98 % | 86 % | 89 % |
| Angriberen mister pucken | 2-5 % | 14 % | 11 % |
| En forsvarer står i skudlinjen | 0 % | 100 % | 13 % |

I simulerede kampe blev der scoret 61 mål i 0.21.9, 52 i 0.22.0 og 65 i 0.22.1.

### Ishockey 0.22.0 · Lukket slot
Forsvaret i egen zone spiller nu som i rigtig ishockey, når en angriber kommer centralt ned mod målet:
- Backen i puck-siden går op mod angriberen. Han lægger sig en stavlængde foran ham på indersiden, mellem angriberen og målet, og presser ham ud mod siden. Han kan også lave et hit.
- Den anden back trækker ind foran målet.
- Centeren falder ned i det høje slot, som et ekstra lag.
- Backerne står tættere sammen og nærmere målet, når pucken er dybt i zonen.

Målt på angreb, der kører direkte gennem midten:

| | Før | Nu |
|---|---|---|
| Angriberen når slottet | 98 % | 86 % |
| Angriberen mister pucken | 2 % | 14 % |
| Mål pr. angreb | 23 % | 17 % |
| En forsvarer står i skudlinjen | 0 % | 100 % |
| Afstand til nærmeste forsvarer | 37 | 14 |

### Ishockey 0.21.9 · Løs puck
- Fejlaflevering: når en aflevering er gået forbi modtageren eller dør ud før ham, er pucken løs igen. Så går den nærmeste medspiller efter den i stedet for at fortsætte sin vej.
- Skud: et skud, der er rettet lidt ved siden af målet, bliver hjulpet ind på mål, men mod midten, hvor målmanden står. Et velrettet skud bliver ikke ændret og går oftere ind. Målt fra slottet: velrettet går 36 % ind, lidt forbi 22 % og et godt stykke forbi 18 %.
- SKYD- og PASS-knapperne er cirka 12 % større, og et tryk lige uden for ringen tæller også.

### Ishockey 0.21.8 · Jævn bevægelse
- Spillet hakker ikke længere i det roligere tempo. Skærmen tegnes 60 gange i sekundet, og nu flytter skøjteskridt, retning og hældning sig i hvert eneste billede. Før stod de stille i cirka hvert tiende. Tempoet er det samme som i 0.21.7.

### Ishockey 0.21.7 · Roligere tempo
- Hele spillet kører 10 % langsommere: spillere, puck, målmænd og dommer. Så er det nemmere at følge med. Perioderne varer stadig lige så længe på uret.

### Ishockey 0.21.6 · Stærkere målmand
- Målmanden er igen stærkere, for begge hold. 0.21.5 gav for mange mål. Nu lukker han kun cirka 2 % ekstra skud ind i forhold til før 0.21.5 (mod 8 % i 0.21.5). I en simulering gik 11 % af skuddene i mål, mod 14 % i 0.21.5 og 9-10 % før.

### Ishockey 0.21.5 · Flere mål
- Målmændene redder cirka 8 % færre skud, og det gælder for begge hold. I en simulering steg andelen af skud, der går i mål, fra 10 % til 14 %, så der kommer cirka en fjerdedel flere mål.

### Ishockey 0.21.4 · Tacklinger
- Computerens tacklinger er nu ét forsøg, der fejler hver fjerde gang. Ved en forbier glider modstanderen forbi, og det tager et øjeblik, før han kan prøve igen, så du kan nå at slippe væk med pucken.

### Ishockey 0.21.3 · Ingen zoom
- Spillet zoomer ikke længere ind, hvis man kommer til at dobbelttrykke eller knibe på skærmen under spillet på mobilen. Det gælder også på iPhone, hvor Safari ellers ignorerer zoom-forbuddet.

### Ishockey 0.21.2 · Nærmeste stolpe
- Målmanden er bedre til skud mod den nærmeste stolpe, for begge hold. Han tager nu 69 % af dine skud dér mod 51 % før, og 78 % af computerens mod 65 % før. Skud mod den lange stolpe er uændrede.
- Kanten om holdnavnet ved mål er tykkere endnu, og der er tilsvarende mere luft mellem bogstaverne.

### Ishockey 0.21.1 · Afslutninger
- Computeren skyder altid, når den har pucken tæt foran dit mål. Det gør den efter et kort øjeblik, så pucken lige når at ligge på stokken.
- Den farvede kant om holdnavnet ved mål er lidt tykkere, og der er lidt mere luft mellem bogstaverne, så de stadig står hver for sig.

### Ishockey 0.21.0 · Glidende
- Spillet kører jævnt på alle skærme. Spillet regner stadig 60 gange i sekundet, men billederne imellem tegnes med spillere, puck og kamera placeret mellem to opdateringer. Derfor hakker det ikke på 90 og 120 Hz-skærme (nyere iPhones), og på 60 Hz får intet billede længere 0 eller 2 opdateringer ved et uheld.
- Kameraet glider i brøkdele af en spilpixel, fordi spillet tegnes i telefonens skarpe opløsning. Grafikken er stadig skarpe pixels.
- Spillet bygger ikke længere sit lærred om, når telefonens adresselinje glider frem og tilbage.

### Ishockey 0.20.3 · Hvide bogstaver
- Holdnavnet ved mål har hvide bogstaver igen. Kun kanterne er i holdets farver, og de skifter mellem holdets to farver fra bogstav til bogstav. Lyse holdfarver som guld og sølv er gjort lidt mørkere, så kanten står tydeligt frem.
- Navnet står 5 % længere nede, så det ikke ligger oven i MÅL!-teksten.

### Ishockey 0.20.2 · Holdfarver
- Holdnavnet ved mål står i holdets egne farver: trøjefarven indeni og den anden klubfarve som en tynd kant. Det er den samme pixel-skrift, bare med lidt mere luft mellem bogstaverne. Et hvidt hold får en mørk farve, så navnet aldrig forsvinder i isen.

### Ishockey 0.20.1 · Korte udspil
- Målmanden spiller kun pucken til en af de to nærmeste medspillere og vælger helst den, der står ude ved siden.
- Udspillet er blødere: cirka 3 i fart mod 4–5,5 før. Det kommer stadig næsten altid frem.

### Ishockey 0.20.0 · Udspil
- Når målmanden griber pucken, holder han den i cirka 2 sekunder, før der bliver face-off. En lille bjælke over ham tæller ned.
- Tryk PASS i det vindue, så spiller målmanden pucken ud til en medspiller. Den går helst ud mod siderne og næsten aldrig lige ud foran mål. Peger du med joysticket, vælger han medspilleren i den retning.
- Udspillene rammer næsten altid: Modstanderne kan stort set ikke opsnappe dem. I testen kom 40 af 40 frem.
- De to backer skøjter ud til hver sin side og gør sig spilbare, mens målmanden holder pucken. Modstanderne trækker sig tilbage.
- Computerens målmand spiller også selv pucken ud, som regel efter cirka et sekund.

### Ishockey 0.19.0 · Vinkler
- Målmanden er bedre: Han tager cirka 15 procentpoint flere af dine skud fra slottet (60 % mod 45 % før) og glipper sjældnere.
- Skud fra siden: Er vinklen rimelig åben, får skuddet mere hjælp mod målet og sigter mod den lange stolpe. Flere skud fra siden rammer nu målet (67 % mod 60 %), og målmanden skal flytte sig sidelæns for at nå dem.
- Alle skud sigter lidt længere inde i målet, så færre ryger lige forbi stolpen.

### Ishockey 0.18.5 · Ny menu
- Hovedmenuen er vendt om, så det vigtigste sidder nederst, tæt på tommelfingeren på mobilen: Indstillinger øverst, så Kamp og 2 spillere, så Turneringer og Hurtig kamp nederst.
- Metal Ligaen og NHL er samlet under én knap, Turneringer, med "Metal Liga · NHL" i lille skrift. Den åbner en side, hvor du vælger DM-slutspil eller Stanley Cup.

### Ishockey 0.18.4 · Uden konfetti
- Konfettien efter mål er fjernet helt. Resten af målfejringen er der stadig: målscoreren med armene i vejret, medspillerne der samler sig om ham, og det røde målhorn-lys.

### Ishockey 0.18.3 · Blødere returer
- Pucken springer mindre hårdt tilbage fra banden, også banden bag målet. Et skud forbi målet kommer tilbage med cirka halv så meget fart som før.
- Returer fra målmanden er også cirka 45 % blødere, og det samme gælder stolper og nettets sider.

### Ishockey 0.18.2 · Joystick
- Joysticket ser ud og virker som i Tennis. Det står altid synligt nederst til venstre, svagt når det ikke bruges, og flytter hen til fingeren, når du rører venstre side. Når du slipper, vender det tilbage.
- Samme følsomhed som i Tennis: en lille dødzone i midten, og derefter blødt op til fuld fart.

### Ishockey 0.18.1 · Topfart
- Topfart: Når en spiller har skøjtet ligeud i fuld fart et øjeblik, uden at nogen har rørt ham, bygger han langsomt op til 20 % mere fart. Det gælder alle spillere.
- Et skarpt sving, et stop, et hit eller kontakt med en modstander tager topfarten væk igen.

### Ishockey 0.18.0 · Skøjteløb
- Ny skøjteanimation (løsning A · Glid), så spillerne skøjter i stedet for at løbe.
- Skøjtetag kun når spilleren sætter fart på eller drejer: Det skubbende ben sætter af ud til siden og bagud på skøjtekanten, mens det andet bærer vægten.
- Ved fuld fart glider spilleren med samlede skøjter, bøjede knæ og kroppen lænet frem.

### Ishockey 0.17.0 · Målmanden
- Målmanden viser sine redninger: butterfly med benskinnerne fladt ud ved lave skud, handsken ud til siden ved høje skud, blockeren der slår pucken væk, og benskinnen der sparker en retur væk.
- Han går ned i butterfly, når et hårdt, lavt skud er på vej mod ham.
- Kun udseendet er ændret. Om han redder, afgøres præcis som før.

### Ishockey 0.16.0 · Liv på isen
- Hits er sjældne og kræver timing: Tryk SKYD lige når du skøjter ind i en modstander. Omkring hvert tiende forsøg vælter han. Bare at køre ind i en modstander vælter aldrig nogen.
- Ny fald-animation: Spilleren snubler med armene i vejret, glider ned ad isen med stokken flyvende væk, og rejser sig via et knæ.
- Teksten ONE-TIMER! er fjernet, men one-timeren virker stadig.
- Skøjteanimation: Benene sparker skiftevis ud til siden, kroppen læner sig ind i svingene og vipper med takten, og handskerne svinger.
- Skud: Stokken trækkes tilbage, mens skuddet lades op, og svinges igennem bagefter. Hårde skud trækker en hale efter sig, og pucken giver et glimt, når den rammer stolpen.
- Målfejring: Målscoreren skøjter ud mod banden med armene i vejret, og medspillerne samler sig om ham. Målhorn-lyset gløder rødt bag målet, og der falder konfetti i det scorende holds farver.

### Ishockey 0.15.0 · Hits og one-timer
- Hits: SKYD uden puck rammer en modstander tæt på dig, og han vælter og ligger på isen et øjeblik med stjerner over hovedet. Det gælder også spillere uden puck.
- One-timer: Tryk SKYD, mens en aflevering eller en løs puck er på vej til dig, så skyder spilleren pucken direkte på mål, når den rammer stokken.
- Et lille glimt ved hits og teksten ONE-TIMER! ved et direkte skud.

### Ishockey 0.14.1 · Shift-skud
- Spiller 1 bruger nu piletasterne, Shift til skud og - til aflevering. Det gælder både alene og med 2 spillere, hvor det er højre Shift.

### Ishockey 0.14.0 · Tæt tackling
- Du kan kun tackle en modstander tæt på dig, og spilleren springer ikke længere hen over isen.
- En tackling, der rammer modspilleren med pucken, vælter ham og giver dig pucken.

### Ishockey 0.13.0 · Gigantium
- Gigantium er bygget om ud fra billeder af hallen. Der er to tribuner hele vejen rundt, med sorte sæder og betontrapper nederst og en øvre ring bag glas. Imellem dem løber et rødt LED-bånd.
- Dannebrog og tre trøjebannere hænger over den ene ende.
- Hvide bander med blå kant og en stor rød cirkel midt på isen.
- Hver version har nu et navn.

### Ishockey 0.12.0 · Tackling
- Skærmen ryster ikke længere ved tacklinger.
- Knapperne hedder nu bare SKYD og PASS.
- Lettere at lave en tackling: Skud-knappen uden puck sigter mod den nærmeste modstander, helst ham med pucken, og spilleren skøjter efter ham. Rammer tacklingen, bliver modstanderen væltet, og pucken bliver slået løs.

### Ishockey 0.11.0 · Hjemmefans
- Publikum er hjemmeholdets fans i hjemmeholdets farver, med en lille udebaneblok.
- Kun fansene til det hold, der scorer, jubler.
- Gigantium-arenaen, når Aalborg Pirates spiller hjemme.

### Ishockey 0.10.0 · Skyd og pass
- Ny knapfordeling. Skudknappen bruges kun til at skyde, når du har pucken, og til at tjekke, når du ikke har den.
- Den tidligere tjekknap afleverer nu til medspilleren i den retning, du peger.
- Skudknappen kan ikke længere aflevere. Et kort tryk giver et let skud.

### Ishockey 0.9.1 · Ny menu
- Ny rækkefølge i hovedmenuen: Hurtig kamp øverst, så Metal Ligaen og NHL, så Kamp og 2 spillere, og Indstillinger nederst.
- Styring er flyttet ind under Indstillinger.

### Ishockey 0.9.0 · Ligaer og turneringer
- Holdene fra Metal Ligaen og NHL er med, i klubbernes farver.
- To turneringer: DM-slutspil med Metal Ligaen-holdene og Stanley Cup med NHL-holdene.
- Ligavalg i Kamp og 2 spillere. De gamle fantasihold er stadig med.
- Overtid er nu sudden death, og første mål vinder. I turneringer fortsætter overtiden, til der er en vinder.
- Icing og offside er slået fra som standard.

### Ishockey 0.8.0 · To på ét tastatur
- Nye taster til 2 spillere på ét tastatur, som også findes på et Mac-tastatur uden numerisk tastatur. Spiller 1: piletaster, . og -. Spiller 2: WASD, F og G.
- Hold-valget viser SP1 og SP2 og tasterne for hver spiller.

### Ishockey 0.7.0 · Nyt navn
- Spillet hedder nu kun Ishockey: titel, logo, app-navn, versionstekst og reklamebander er rettet.

### Ishockey 0.6.0 · App
- Kan installeres som app med fuld skærm, eget ikon og offline-spil.
- Spillet går i fuld skærm, når en kamp starter på en mobil, der understøtter det.
- Knap til fuld skærm i hovedmenuen og vejledning til at føje spillet til hjemmeskærmen på iPhone.

### Ishockey 0.5.0 · Glat is
- Balancen er justeret tilbage. Spilleren scorer cirka halvt så ofte som i 0.4.0, og modstanderen scorer cirka 25 % oftere.
- Helt glat is uden riller og sne, så spillerne står tydeligere frem.

### Ishockey 0.4.0 · Ny balance
- Ny balance. Din egen målmand er stærkere, computerens er svagere, og computeren skyder sjældnere og mindre præcist.
- Mere af banen er synlig i højformat, og kontrolstriben i bunden er smallere.

### Ishockey 0.3.0 · Højformat
- Kan spilles i højformat på mobilen, og banen tilpasser sig skærmen.
- Lettere at score med sigtehjælp mod hjørnerne.
- Pauseknappen er flyttet op i venstre hjørne.

### Ishockey 0.2.0 · Top-down
- Lodret top-down-bane.
- Pucken bliver liggende i nettet efter et mål.
- Nemmere afleveringer: de går til medspilleren i den retning du peger, og modtageren griber pucken let.
- Grøn ring om den spiller, du styrer, og grå skygge under modstanderen med pucken.

### Ishockey 0.1.0 · Første puck
- Første version: 12 hold, AI-modstander, 2 spillere, icing og offside, perioder og overtid.

## Filer
- `index.html`: Spillet til GitHub Pages, med app-installation.
- `game.html`: Det samme spil i artifact-udgaven til Claude.
- `manifest.webmanifest`, `sw.js` og ikonerne: Bruges til app-installation og offline-spil.
