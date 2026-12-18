# Rezultāti: pingvīnu sugas prognozēšana

## 1. Kas ir šie dati un no kurienes tie nāk?

Tie ir Palmer Penguins dati: mērījumi par 344 pingvīniem, kas savākti 2007.–2009. gadā Palmera pētniecības stacijā Antarktīdā (autori: K. Gorman, T. Williams, W. Fraser). Ir trīs sugas (Adelie, Gentoo, Chinstrap), kas dzīvo uz trim salām (Biscoe, Dream, Torgersen). Katram pingvīnam ir izmērīts knābja garums un augstums, spuras garums, ķermeņa masa un noteikts dzimums. Izmantoju neapstrādāto versiju `penguins_raw.csv` (17 kolonnas), kas lejupielādēta no GitHub repozitorija allisonhorst/palmerpenguins, licence CC0. Saite un datums ir failā `dati/AVOTS.txt`.

## 2. Kas ar datiem bija nepareizi un ko es ar tiem izdarīju?

- **Trūkstošas vērtības:** 2 pingvīniem nav neviena ķermeņa mērījuma ("Adult not sampled"), vēl 9 pingvīniem nav noteikts dzimums (piemēram, "Sexing primers did not amplify"). Izotopu kolonnās trūka 13–14 vērtību.
- **Nesakārtots formāts:** kolonnu nosaukumi ar atstarpēm un mērvienībām (`Culmen Length (mm)`), gari un nekonsekventi sugu nosaukumi (`Adelie Penguin (Pygoscelis adeliae)` un `Gentoo penguin (...)`), dzimums ar lielajiem burtiem.
- **Nepareizs datu tips:** datums `Date Egg` bija nolasīts kā teksts.
- **Liekas kolonnas:** `studyName`, `Region`, `Stage`, `Comments` un izotopu kolonnas sugas noteikšanai nav vajadzīgas.

Ko izdarīju: pārsaucu kolonnas, saīsināju sugu nosaukumus līdz vienam vārdam, pārvērtu datumu par datuma tipu, dzimumu uz mazajiem burtiem, atstāju 9 vajadzīgās kolonnas (izotopu kolonnas izmetu, nevis rindas, lai nezaudētu 14 rindas).

Rindu skaits:

| | Rindas |
|---|---|
| Sākumā | 344 |
| Izmestas – nav ķermeņa mērījumu | 2 |
| Izmestas – nav dzimuma | 9 |
| Izmestas – dublikāti | 0 |
| Izmestas – neiespējamas (≤0) vērtības | 0 |
| **Beigās** | **333** |

Kopā izmesta 11 rinda (3,2 % datu).

## 3. Ko modelis prognozē un cik labi?

Modelis (lēmumu koks, `DecisionTreeClassifier`, dziļums 3) pēc knābja izmēriem, spuras garuma, masas, salas un dzimuma prognozē pingvīna **sugu**. Dati sadalīti 75 % treniņam (249 rindas) un 25 % testam (84 rindas).

| | Precizitāte uz testa datiem |
|---|---|
| Modelis | **0,952** (80 no 84 pareizi) |
| Bāzes līnija (vienmēr "Adelie") | 0,440 |

Starpība ir 51 procentpunkts, un tā ir ļoti vērā ņemama: bāzes līnija kļūdās vairāk nekā pusē gadījumu, bet modelis tikai 4 gadījumos no 84. Tomēr testa kopa ir maza (84 rindas), tāpēc viena kļūda maina precizitāti par ~1,2 procentpunktiem, un ar citu sadalījumu rezultāts varētu būt nedaudz citāds.

## 4. Kuras divas kolonnas izrādījās svarīgākās?

1. `spuras_garums_mm` (svarīgums 0,55)
2. `knabja_garums_mm` (svarīgums 0,36)

Tas ir loģiski. Gentoo pingvīni ir lielākie, un tiem ir daudz garākas spuras (vidēji 217 mm pret ~190–196 mm pārējām sugām), tāpēc koks ar pirmo jautājumu "vai spura ir garāka par 207,5 mm?" praktiski atdala Gentoo. Adelie un Chinstrap spuras ir līdzīgas, bet Adelie knābis ir daudz īsāks (vidēji 38,8 mm pret 48,8 mm), tāpēc otrais jautājums par knābja garumu atdala tās. Dzimuma svarīgums ir 0, jo dzimums ietekmē izmēru visām sugām vienādi un sugu neatšķir.

## 5. Viena rinda, kurā modelis kļūdās

| id | sala | knābja garums | knābja augstums | spura | masa | dzimums | patiesā suga | prognoze |
|---|---|---|---|---|---|---|---|---|
| N10A2 | Torgersen | 46,0 mm | 21,5 mm | 194 mm | 4200 g | tēviņš | **Adelie** | **Chinstrap** |

Kāpēc kļūda: spura ir 194 mm (≤ 207,5), tāpēc koks pareizi nosprieda, ka tas nav Gentoo. Tālāk koks skatās knābja garumu: ja tas ir > 43,35 mm, tas saka "Chinstrap". Šim tēviņam knābis ir 46,0 mm – tas ir **garākais knābis no visiem Adelie pingvīniem datos** (Adelie vidēji 38,8 mm), tātad netipisks, liels īpatnis. Interesanti, ka Chinstrap pingvīni datos dzīvo tikai uz Dream salas, bet šis pingvīns ir no Torgersen salas – ja koks šajā zarā būtu jautājis par salu, tas nekļūdītos. Tā kā koka dziļums ierobežots līdz 3, šis jautājums šajā zarā netika uzdots.

## 6. Ko ar šo modeli NEDRĪKST darīt?

Šo modeli **nedrīkst izmantot, lai noteiktu pingvīnu sugu citās vietās** (piemēram, citās Antarktīdas salās vai zoodārzā) **vai citām pingvīnu sugām** (piemēram, imperatorpingvīniem). Modelis zina tikai trīs sugas un jebkuram pingvīnam piešķirs vienu no tām, pat ja tas ir pavisam cita suga. Turklāt tas izmanto salas kodu (Biscoe/Dream/Torgersen), kas ārpus šīm trim salām nav jēdzīgs, un tas ir mācīts tikai uz 2007.–2009. gada datiem no vienas vietas – citur pingvīnu izmēri var atšķirties. Tāpat to nedrīkst izmantot nopietniem zinātniskiem vai dabas aizsardzības lēmumiem bez cilvēka pārbaudes, jo tas kļūdās ~5 % gadījumu.

## Pašvērtējums

Izdevās izveidot pilnu ķēdi no neapstrādātiem datiem līdz modelim, kas ievērojami pārspēj bāzes līniju, un saprast, kāpēc tieši spuras un knābja garums ir svarīgākie. Neizdevās pārbaudīt, cik stabils ir rezultāts, jo testa kopa ir maza un izmantoju tikai vienu sadalījumu treniņa un testa daļā. Nākamreiz izmantotu krossvalidāciju (vairākus sadalījumus) un salīdzinātu vairākus modeļus, piemēram, lēmumu koku ar dažādu dziļumu un loģistisko regresiju.
