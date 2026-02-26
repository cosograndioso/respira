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



    visitatori = np.random.normal( 2000, 500, size=giorni)
    np.random.seed(42)

    trend = np.linspace(0, 500, giorni)
    final_visitatori = visitatori + trend


    date = pd.date_range(start='2025-01-01', periods=giorni, freq='D')
    print(date)
    df = pd.DataFrame({ 'visitatori': final_visitatori  }, index=date)






   # df.plot()
    #plt.show()

