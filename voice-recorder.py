import sounddevice as sd
from scipy.io.wavfile import write
import wavio as wv
import numpy as np
freq = 44100 
duration = int(input("Durée de l'enregistrement (en secondes): "))
input ("Appuyez sur Entrée pour commencer l'enregistrement")
print ("Enregistrement en cours...")
recording = sd.rec (int ( duration * freq), samplerate = freq, channels = 2)
