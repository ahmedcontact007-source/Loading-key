def charger_cle_gemini(cle_gemini):
    import os
    from dotenv import load_dotenv

    load_dotenv()
    cle_gemini= os.environ.get(cle_gemini)

    if cle_gemini == None:
        print("La clé Gemini n'est pas définie dans les variables d'environnement")
        return None
    else:
        print("La clé Gemini est définie dans les variables d'environnement")
        return cle_gemini

    

print(charger_cle_gemini("GEMINI-API-KEY"))




