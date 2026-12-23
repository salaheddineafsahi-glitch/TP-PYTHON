from data import artifacts


def search_artifact(inventory_id):
    for a in artifacts:
        if a["inventory_id"] == inventory_id:
            print("Inventory ID    :", a["inventory_id"])
            print("Title           :", a["title"])
            print("Creator         :", a["creator"])
            print("Period          :", a["period"])
            print("Category        :", a["category"])
            print("Estimated value :", a["estimated_value"])
            return
    print("Erreur : cette pièce n'existe pas.")


def display_most_valuable():
    if len(artifacts) == 0:
        print("Le catalogue est vide.")
        return
    best = artifacts[0]
    for a in artifacts:
        if a["estimated_value"] > best["estimated_value"]:
            best = a
    print("Pièce la plus valorisée :", best["title"], "-", best["creator"], "-", best["estimated_value"])


def display_artifacts():
    if len(artifacts) == 0:
        print("Le catalogue est vide.")
        return
    for a in artifacts:
        print("Inventory ID    :", a["inventory_id"])
        print("Title           :", a["title"])
        print("Creator         :", a["creator"])
        print("Period          :", a["period"])
        print("Category        :", a["category"])
        print("Estimated value :", a["estimated_value"])
        print("-" * 40)


def display_top_period():
    if len(artifacts) == 0:
        print("Le catalogue est vide.")
        return
    counts = {}
    for a in artifacts:
        counts[a["period"]] = counts.get(a["period"], 0) + 1
    top = max(counts, key=counts.get)
    print("Période la plus représentée :", top, "(", counts[top], "pièces )")
