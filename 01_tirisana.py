# 01_tirisana.py - nolasa neapstrādātos pingvīnu datus un saglabā sakārtotu failu tirs.csv
# Oriģinālais fails dati/penguins_raw.csv netiek mainīts.

import pandas as pd

AVOTS = "dati/penguins_raw.csv"
REZULTATS = "tirs.csv"

# Nolasām oriģinālo failu; teksts "NA" šajā failā nozīmē trūkstošu vērtību, tāpēc pandas to pārvērš par NaN.
df = pd.read_csv(AVOTS, na_values=["NA", ""])
sakuma_rindas = len(df)
print(f"Rindas sākumā: {sakuma_rindas}")

izmestas = {}  # šeit krājam, cik rindu izmests katra iemesla dēļ

# Pārsaucam garos kolonnu nosaukumus ar atstarpēm un mērvienībām iekavās, lai ar tiem būtu ērti strādāt kodā.
df = df.rename(columns={
    "Species": "suga",
    "Island": "sala",
    "Individual ID": "id",
    "Date Egg": "datums",
    "Culmen Length (mm)": "knabja_garums_mm",
    "Culmen Depth (mm)": "knabja_augstums_mm",
    "Flipper Length (mm)": "spuras_garums_mm",
    "Body Mass (g)": "masa_g",
    "Sex": "dzimums",
})

# Atstājam tikai vajadzīgās kolonnas: studyName, Region un Stage ir praktiski vienādas visām rindām,
# bet izotopu kolonnās (Delta 15 N / 13 C) trūkst 13-14 vērtību un sugai tās nav vajadzīgas.
df = df[["suga", "sala", "id", "datums", "knabja_garums_mm", "knabja_augstums_mm",
         "spuras_garums_mm", "masa_g", "dzimums"]]

# Sugu nosaukumi ir gari un nekonsekventi ("Adelie Penguin (Pygoscelis adeliae)" vs "Gentoo penguin ..."),
# tāpēc paturam tikai pirmo vārdu: Adelie, Gentoo, Chinstrap.
df["suga"] = df["suga"].str.split().str[0]

# Kolonna "Date Egg" ir nolasīta kā teksts, nevis datums, tāpēc pārvēršam to par īstu datuma tipu.
df["datums"] = pd.to_datetime(df["datums"], errors="coerce")

# Dzimums failā ir rakstīts ar lielajiem burtiem (MALE/FEMALE), pārvēršam vienotā mazo burtu formātā.
df["dzimums"] = df["dzimums"].str.strip().str.lower()

# Izmetam pilnīgus dublikātus, ja tādi ir (piemēram, ja kāds ieraksts nejauši ievadīts divreiz).
pirms = len(df)
df = df.drop_duplicates()
izmestas["pilnīgi dublikāti"] = pirms - len(df)

# Izmetam rindas, kurās nav neviena ķermeņa mērījuma - tie ir pingvīni ar piezīmi "Adult not sampled",
# un bez mērījumiem modelim no šīm rindām nav ko mācīties.
merijumi = ["knabja_garums_mm", "knabja_augstums_mm", "spuras_garums_mm", "masa_g"]
pirms = len(df)
df = df.dropna(subset=merijumi)
izmestas["nav ķermeņa mērījumu"] = pirms - len(df)

# Izmetam rindas bez dzimuma: dažiem pingvīniem laboratorija dzimumu nenoteica ("Sexing primers did not
# amplify"), un minēt to nevaram, jo tēviņi un mātītes pēc izmēra būtiski atšķiras.
pirms = len(df)
df = df.dropna(subset=["dzimums"])
izmestas["nav dzimuma"] = pirms - len(df)

# Izmetam rindas ar fiziski neiespējamām vērtībām (≤0), lai kļūdaini ievadīti skaitļi nesabojātu modeli.
pirms = len(df)
df = df[(df[merijumi] > 0).all(axis=1)]
izmestas["neiespējamas (≤0) vērtības"] = pirms - len(df)

# Saglabājam tīros datus jaunā failā; index=False, lai failā neparādās lieka numuru kolonna.
df.to_csv(REZULTATS, index=False)

print("Izmestas rindas pa iemesliem:")
for iemesls, skaits in izmestas.items():
    print(f"  {iemesls}: {skaits}")
print(f"Kopā izmestas: {sakuma_rindas - len(df)}")
print(f"Rindas beigās: {len(df)}")
print(f"Saglabāts: {REZULTATS}")
