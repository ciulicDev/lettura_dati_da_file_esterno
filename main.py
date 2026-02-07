import csv

utenti = []

with open("utenti.csv", newline="") as file:
    lettore = csv.DictReader(file)
    for riga in lettore:
        utenti.append({
            "nome": riga["nome"],
            # "attivo": riga["attivo"] scritto cosi il valore è una stringa non un booleano
            "attivo": riga["attivo"] == "True" #cosi trasformi il valore in booleano, equivale a ? :
        })

#inizializzazione contatore
attivi = 0

for utente in utenti:
    if utente["attivo"]:
        attivi += 1
        print(f"Ciao {utente["nome"]}, account attivo")

#report finale
print(f"Totale utenti attivi: {attivi}")

#SCRITTURA DI CSV
#import csv

utenti = [{"nome": "Anna", "eta": 25}, {"nome": "Marco", "eta": 40}]

with open("utenti_out.csv", "w", newline="") as f:
    campi = ["nome", "eta"]
    writer = csv.DictWriter(f, fieldnames=campi)
    writer.writeheader()
    writer.writerows(utenti)