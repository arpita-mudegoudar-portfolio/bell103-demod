Name: Arpita

A Bell 103 Demodulator was developed using Python. The code takes input of a 48kHz WAV audio file, processes it by dividing into 160 sample blocks and demodulates the audio for 2025Hz and 2225Hz tones using an I/Q Correlator. Depending on the tone detected, bits are demodulated and frames of 8N1 are created. Bits are processed LSB First and then converted to text format.

Testing was done using the given test files first and then the message.

Decoded message is saved in the MESSAGE.txt file.