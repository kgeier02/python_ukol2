import requests

# BONUS: funkce pro vyhledání právní formy z číselníku

def find_legal_form(kod, polozky_ciselniku):
    for polozka in polozky_ciselniku:
        # porovnání kódů jako stringů
        if polozka["kod"] == str(kod):
            # získání českého názvu z vnořené struktury
            return polozka["nazev"][0]["nazev"]
    return "Neznámá forma"

#=========================================================================================

# požadavky POST - společné nastavení
headers = {
    "accept": "application/json",
    "Content-Type": "application/json",
}

# načtení číselníku právních forem
ciselnik_data = '{"kodCiselniku": "PravniForma", "zdrojCiselniku": "res"}'
ciselnik_res = requests.post(
    "https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ciselniky-nazevniky/vyhledat",
    headers=headers,
    data=ciselnik_data
)

data_ciselniku = ciselnik_res.json()
polozky_ciselniku = data_ciselniku["ciselniky"][0]["polozkyCiselniku"]

#=========================================================================================

# část 1: vyhledávání podle IČO
print("--- Část 1 ---")
ico = input("Zadejte IČO subjektu: ")

# odeslání požadavku s dosazeným IČO
url_ico = f"https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/{ico}"
odpoved_ico = requests.get(url_ico)
data_ico = odpoved_ico.json()

# vytažení dat ze slovníku
obchodni_jmeno = data_ico["obchodniJmeno"]
adresa = data_ico["sidlo"]["textovaAdresa"]

# výpis výsledku
print(obchodni_jmeno)
print(adresa)

#=========================================================================================

# část 2 + bonus: vyhledávání podle názvu
print("\n--- Část 2 + bonus ---")
nazev_subjektu = input("Zadejte název subjektu: ")

# složení JSON řetězce s proměnnou od uživatele
vyhledat_data = f'{{"obchodniJmeno": "{nazev_subjektu}"}}'

# odeslání požadavku pro vyhledávání
odpoved_vyhledat = requests.post(
    "https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/vyhledat",
    headers=headers,
    data=vyhledat_data)
data_vyhledat = odpoved_vyhledat.json()

pocet_celkem = data_vyhledat["pocetCelkem"]
subjekty = data_vyhledat["ekonomickeSubjekty"]

print(f"Nalezeno subjektů: {pocet_celkem}")

# procházení nalezených subjektů a výpis
for subjekt in subjekty:
    jmeno = subjekt["obchodniJmeno"]
    ico_subjektu = subjekt["ico"]
    kod_pravni_formy = subjekt["pravniForma"]

    pravni_forma_text = find_legal_form(kod_pravni_formy, polozky_ciselniku)

    print(f"{jmeno}, {ico_subjektu}, {pravni_forma_text}")