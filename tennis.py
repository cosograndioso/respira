'''Generazione dei Dati: Utilizzare NumPy per generare una serie temporale
di 365 giorni di dati, simulando il numero di visitatori giornalieri in
un parco. Assumere che il numero medio di visitatori sia 2000 con una
deviazione standard di 500. Inoltre, aggiungere un trend crescente nel
tempo per simulare l'aumento della popolarità del parco.

Creazione del DataFrame: Creare un DataFrame pandas con le date come
indice e il numero di visitatori come colonna.

Analisi dei Dati: Calcolare il numero medio di visitatori per mese e la
deviazione standard.

Visualizzazione dei Dati:

Creare un grafico a linee del numero di visitatori giornalieri.

Aggiungere al grafico la media mobile a 7 giorni per mostrare la
tendenza settimanale.

Creare un secondo grafico che mostri la media mensile dei visitatori.'''


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt



def main():

    giorni = 365

    np.random.seed(42)


    visitatori = np.random.normal( 2000, 500, size=giorni)

    trend = np.linspace(0, 500, giorni)
    final_visitatori = visitatori + trend


    date = pd.date_range(start='2025-01-01', periods=giorni, freq='D')
    print(date)
    df = pd.DataFrame({ 'Visitatori': final_visitatori  }, index=date)
    print("\n")
    print(df.head())
    df1 = df.copy()



    statistiche_mensili = df1['Visitatori'].resample('ME').agg(['mean', 'std'])

    statistiche_mensili.collums = ["media_mesilere", "deviazione_standard_mesilere"]

    print("\n")
    print("mensile vist")
    print(statistiche_mensili)


    plt.figure(figsize=(12, 6))
    plt.plot(df.index, df['Visitatori'], alpha=0.3, label='Visitatori Giornalieri', color='gray')
    plt.show()
    statistiche_mensili.columns = ["media_mensile", "deviazione_standard"]

    # --- VISUALIZZAZIONE DEI DATI ---
    # Creiamo una figura con due grafici sovrapposti (2 righe, 1 colonna)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))

    # 1. GRAFICO A LINEE (Giornaliero + Media Mobile)
    ax1.plot(df.index, df['Visitatori'], alpha=0.3, label='Visitatori Giornalieri', color='gray')

    # Calcolo media mobile a 7 giorni
    media_mobile = df['Visitatori'].rolling(window=7).mean()
    ax1.plot(df.index, media_mobile, color='red', linewidth=2, label='Tendenza Settimanale (Media Mobile 7gg)')

    ax1.set_title('Andamento Giornaliero Visitatori Parco', fontsize=14)
    ax1.set_ylabel('N. Visitatori')
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # 2. GRAFICO A BARRE (Media Mensile)
    # Usiamo i nomi dei mesi come etichette
    mesi = statistiche_mensili.index.strftime('%B')
    ax2.bar(mesi, statistiche_mensili['media_mensile'], color='skyblue', edgecolor='black', alpha=0.8)

    ax2.set_title('Media Visitatori per Mese', fontsize=14)
    ax2.set_ylabel('Media Visitatori')
    ax2.set_xlabel('Mese')
    plt.xticks(rotation=45)  # Ruota i nomi dei mesi per leggerli meglio

    # Ottimizzazione spazi tra i grafici
    plt.tight_layout()
    plt.show()













if __name__ == "__main__":
    main()




