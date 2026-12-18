# 02_modelis.py - apmāca modeli, kas pēc ķermeņa mērījumiem prognozē pingvīna sugu

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("tirs.csv")

# Modelis strādā tikai ar skaitļiem, tāpēc tekstu kolonnas pārvēršam par skaitļu kodiem.
df["sala_kods"] = df["sala"].map({"Biscoe": 0, "Dream": 1, "Torgersen": 2})
df["dzimums_kods"] = df["dzimums"].map({"female": 0, "male": 1})

pazimes = ["knabja_garums_mm", "knabja_augstums_mm", "spuras_garums_mm",
           "masa_g", "sala_kods", "dzimums_kods"]
X = df[pazimes]   # ievaddati - no tiem modelis mācās
y = df["suga"]    # mērķis - to modelis mēģina uzminēt

# 75% datu treniņam, 25% testam; stratify saglabā sugu proporcijas abās daļās,
# random_state=42 nodrošina, ka katrā palaišanā sadalījums ir vienāds.
X_tren, X_test, y_tren, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
print(f"Treniņa rindas: {len(X_tren)}, testa rindas: {len(X_test)}")

# Lēmumu koks ar ierobežotu dziļumu (3 līmeņi), lai to varētu saprast un tas neiekaltu treniņa datus.
modelis = DecisionTreeClassifier(max_depth=3, random_state=42)
modelis.fit(X_tren, y_tren)

prognozes = modelis.predict(X_test)
modela_precizitate = accuracy_score(y_test, prognozes)

# Bāzes līnija: vienmēr nosaucam biežāko sugu treniņa datos.
biezaka = y_tren.mode()[0]
bazes_precizitate = (y_test == biezaka).mean()

print()
print(f"Modeļa precizitāte uz testa datiem: {modela_precizitate:.3f}")
print(f"Bāzes līnija (vienmēr '{biezaka}'):   {bazes_precizitate:.3f}")
starpiba = modela_precizitate - bazes_precizitate
if starpiba > 0:
    print(f"Modelis pārspēj bāzes līniju par {starpiba * 100:.1f} procentpunktiem.")
else:
    print("Modelis NEPĀRSPĒJ bāzes līniju!")

# Kolonnu svarīgums: cik lielā mērā katra kolonna palīdzēja kokam sadalīt sugas.
svarigums = pd.Series(modelis.feature_importances_, index=pazimes).sort_values(ascending=False)
print()
print("Kolonnu svarīgums:")
print(svarigums.round(3).to_string())
print(f"Divas svarīgākās kolonnas: {svarigums.index[0]} un {svarigums.index[1]}")

# Izdrukājam testa rindas, kurās modelis kļūdījās (vajadzīgs rezultati.md analīzei).
kludas = X_test[prognozes != y_test].copy()
kludas["patiesa_suga"] = y_test[prognozes != y_test]
kludas["prognoze"] = prognozes[prognozes != y_test]
print()
print(f"Kļūdainās testa rindas ({len(kludas)}):")
print(kludas.to_string())
