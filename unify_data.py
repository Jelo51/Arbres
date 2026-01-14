import json
import os

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(data, filepath):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def main():
    # Chemins des fichiers
    paris_path = 'data-raw/paris.json'
    hds_path = 'data-raw/hauts-de-seine.json'
    output_path = 'data/arbres.json'

    unified_data = []

    # 1. Traitement des données de PARIS
    if os.path.exists(paris_path):
        print("Traitement des données de Paris...")
        paris_data = load_json(paris_path)
        
        for item in paris_data:
            fields = item.get('fields', {})
            
            # Filtre : On ne garde que les arbres remarquables
            # Dans l'OpenData Paris, le champ est souvent "remarquable" (1 ou 0 / OUI ou NON)
            is_remarquable = fields.get('remarquable')
            if is_remarquable not in ['1', 1, 'OUI', 'Oui', 'true', True]:
                continue

            arbre = {
                "source": "Paris",
                "id_original": item.get('recordid'),
                "genre": fields.get('genre'),
                "espece": fields.get('espece'),
                "libelle": fields.get('libelle_francais'),
                "hauteur": fields.get('hauteur_m'),
                "circonference": fields.get('circonference_cm'),
                "adresse": fields.get('adresse'),
                "geo": fields.get('geo_point_2d') # [lat, lon]
            }
            unified_data.append(arbre)

    # 2. Traitement des données des HAUTS-DE-SEINE
    if os.path.exists(hds_path):
        print("Traitement des données des Hauts-de-Seine...")
        hds_data = load_json(hds_path)
        
        for item in hds_data:
            fields = item.get('fields', {})
            
            # Ces données sont déjà filtrées comme "remarquables" par la source
            arbre = {
                "source": "Hauts-de-Seine",
                "id_original": item.get('recordid'),
                "genre": fields.get('genre'),
                "espece": fields.get('espece'),
                "libelle": fields.get('nom_francais') or fields.get('nom_commun'),
                "hauteur": fields.get('hauteur_m'),
                "circonference": fields.get('circonference_cm'),
                "adresse": f"{fields.get('rue', '')}, {fields.get('commune', '')}",
                "geo": fields.get('geo_point_2d')
            }
            unified_data.append(arbre)

    # 3. Sauvegarde
    print(f"Nombre total d'arbres remarquables récupérés : {len(unified_data)}")
    save_json(unified_data, output_path)
    print(f"Fichier généré avec succès : {output_path}")

if __name__ == '__main__':
    main()