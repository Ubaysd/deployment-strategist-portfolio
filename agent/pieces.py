PIECES = {
    "vol": "récépissé de dépôt de plainte, liste des biens volés, factures ou photos",
    "cambriolage": "récépissé de dépôt de plainte, liste des biens volés, factures ou photos",
    "dégât des eaux": "constat amiable dégât des eaux, photos des dommages, factures",
}


def pieces(type_sinistre):
    return PIECES.get(type_sinistre.lower(), "photos des dommages, factures des biens abîmés")


if __name__ == "__main__":
    assert "récépissé" in pieces("Vol")
    assert "constat amiable" in pieces("dégât des eaux")
    print(pieces("incendie"))
    print("Tests OK")