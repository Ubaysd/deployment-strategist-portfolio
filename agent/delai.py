def delai (type_sinistre):
    if type_sinistre.lower() == "vol" or type_sinistre.lower() == "cambriolage":
        return 2
    return 5

if __name__ == "__main__":
    assert delai("vol") == 2
    assert delai("Vol") == 2
    assert delai("Cambriolage") == 2
    assert delai("incendie") == 5
    print("Tests OK")