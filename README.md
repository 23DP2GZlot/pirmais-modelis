# Pirmais modelis no nulles – pingvīnu sugas prognozēšana

Šis projekts paņem neapstrādātus Palmer Penguins datus (344 pingvīni no Antarktīdas), tos iztīra un apmāca lēmumu koka modeli, kas pēc ķermeņa mērījumiem prognozē pingvīna sugu (Adelie, Gentoo vai Chinstrap). Rezultātu skaidrojums ir failā `rezultati.md`.

## Struktūra

```
dati/
  penguins_raw.csv   – oriģinālie dati, tādi, kā lejupielādēti
  AVOTS.txt          – saite, lejupielādes datums, licence
01_tirisana.py       – datu tīrīšana, izveido tirs.csv
02_modelis.py        – modeļa apmācība un novērtēšana
tirs.csv             – iztīrītie dati
rezultati.md         – rezultātu interpretācija un pašvērtējums
README.md
```

## Vajadzīgās bibliotēkas

- Python 3.9 vai jaunāks
- pandas
- scikit-learn

Uzstādīšana:

```
pip install pandas scikit-learn
```

## Kā palaist

No projekta galvenās mapes:

```
python 01_tirisana.py
python 02_modelis.py
```

Pirmais skripts izdrukā rindu skaitu pirms/pēc tīrīšanas un izveido `tirs.csv`. Otrais izdrukā modeļa precizitāti blakus bāzes līnijai, divas svarīgākās kolonnas un testa rindas, kurās modelis kļūdījās.
