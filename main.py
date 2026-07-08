

import numpy as np 
import matplotlib.pyplot as plt 
  
def signal_generator(freq,time):
    signal = np.sin(2*np.pi*freq*time) 
    return signal 
    
def noisy_signal_generator(time,signal):
    noise = np.random.normal(0,2,len(time))
    noisy_signal = signal+noise 
    return noisy_signal

def moving_average_filter(signal,window):
    h1=np.ones(window)/window
    filtered=np.convolve(signal,h1,mode='same')
    return filtered

# plotting both clean and noise signal in one plot                
def plotter(time,signal,noisy_signal,filtered):
    plt.figure(figsize=(10,5))
    plt.plot(time,signal,label='clean')
    plt.plot(time,noisy_signal,alpha=0.5,label='noisy')
    plt.plot(time,filtered,label='filtered')
    plt.xlabel('time')
    plt.ylabel('amplitude')
    plt.legend()
    plt.show()



t=np.linspace(0,10,1000)
f=5
sig = signal_generator(f,t)
noisy_sig=noisy_signal_generator(t,sig)
filtered_signal=moving_average_filter(noisy_sig,10)

plotter(t,sig,noisy_sig,filtered_signal)