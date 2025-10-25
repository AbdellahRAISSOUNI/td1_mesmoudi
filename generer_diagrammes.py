#!/usr/bin/env python3
"""
Script de génération automatique des diagrammes PlantUML
Projet USI - Tour-Opérateur - Paiement
"""

import os
import subprocess
import sys
from pathlib import Path

# Configuration
PLANTUML_JAR = "plantuml-1.2023.12.jar"  # À télécharger depuis GitHub
OUTPUT_FORMATS = ["png", "svg", "pdf"]

def download_plantuml():
    """Télécharge PlantUML si non présent"""
    if not os.path.exists(PLANTUML_JAR):
        print(f"📥 Téléchargement de PlantUML...")
        url = f"https://github.com/plantuml/plantuml/releases/download/v1.2023.12/{PLANTUML_JAR}"
        try:
            import urllib.request
            urllib.request.urlretrieve(url, PLANTUML_JAR)
            print(f"✅ PlantUML téléchargé : {PLANTUML_JAR}")
        except Exception as e:
            print(f"❌ Erreur téléchargement : {e}")
            print("💡 Téléchargez manuellement depuis : https://plantuml.com/download")
            return False
    return True

def find_puml_files():
    """Trouve tous les fichiers .puml dans le répertoire courant"""
    puml_files = []
    for file in Path(".").glob("*.puml"):
        puml_files.append(str(file))
    return sorted(puml_files)

def generate_diagram(puml_file, format="png"):
    """Génère un diagramme dans le format spécifié"""
    cmd = ["java", "-jar", PLANTUML_JAR, f"-t{format}", puml_file]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {puml_file} → {format.upper()}")
            return True
        else:
            print(f"❌ {puml_file} → {format.upper()}: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Erreur {puml_file} : {e}")
        return False

def main():
    print("🚀 GÉNÉRATION DES DIAGRAMMES PLANTUML")
    print("=" * 50)

    # Vérification PlantUML
    if not download_plantuml():
        return

    # Recherche des fichiers
    puml_files = find_puml_files()
    if not puml_files:
        print("❌ Aucun fichier .puml trouvé")
        return

    print(f"📁 Fichiers trouvés ({len(puml_files)}) :")
    for file in puml_files:
        print(f"   - {file}")

    print(f"\n🎯 Formats de sortie : {', '.join(OUTPUT_FORMATS)}")
    print("-" * 50)

    # Génération pour chaque format
    total_success = 0
    total_attempts = 0

    for format in OUTPUT_FORMATS:
        print(f"\n📄 Génération format {format.upper()} :")
        format_success = 0

        for puml_file in puml_files:
            if generate_diagram(puml_file, format):
                format_success += 1
            total_attempts += 1

        print(f"   → {format_success}/{len(puml_files)} générés")

    print("\n" + "=" * 50)
    print("📊 RÉCAPITULATIF :")
    print(f"   • Fichiers .puml : {len(puml_files)}")
    print(f"   • Formats : {len(OUTPUT_FORMATS)}")
    print(f"   • Diagrammes générés : {total_success}")
    print(f"   • Total tentatives : {total_attempts}")

    # Vérification des fichiers générés
    print(f"\n📋 FICHIERS GÉNÉRÉS :")
    generated_files = []
    for format in OUTPUT_FORMATS:
        for puml_file in puml_files:
            base_name = Path(puml_file).stem
            output_file = f"{base_name}.{format}"
            if os.path.exists(output_file):
                size = os.path.getsize(output_file)
                generated_files.append(output_file)
                print(f"   ✅ {output_file} ({size:,} octets)")

    print(f"\n🎉 Génération terminée !")
    print(f"   → {len(generated_files)} fichiers créés")
    print(f"   → Formats : {', '.join(OUTPUT_FORMATS)}")

    if generated_files:
        print(f"\n💡 Utilisez ces diagrammes dans votre présentation !")
        print(f"   📁 Rapport : {len([f for f in generated_files if 'BPMN' in f or 'Rapport' in f])} diagrammes")
        print(f"   📊 Présentation : {len([f for f in generated_files if 'Cible' in f or 'Matrice' in f])} diagrammes")

if __name__ == "__main__":
    main()
