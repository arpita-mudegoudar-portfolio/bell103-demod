import wave
import numpy as np

# --- Configuration ---
FS = 48000                # sample 
SAMPLES_PER_BIT = 160     # 300 baud
FREQ_ZERO = 2025          
FREQ_ONE = 2225           # mark (1)


# --- Read the WAV file ---
def read_wav(filename):
    with wave.open(filename, 'rb') as wf:
        assert wf.getnchannels() == 1, "Must be mono"
        assert wf.getframerate() == FS, "Sample rate must be 48kHz"

        frames = wf.readframes(wf.getnframes())
        samples = np.frombuffer(frames, dtype=np.int16)

        # convert to float [-1, 1]
        samples = samples.astype(np.float32) / 32768.0

    return samples


# --- Precompute reference signals ---
def make_reference(freq):
    n = np.arange(SAMPLES_PER_BIT)
    angle = 2 * np.pi * freq * n / FS
    cos_ref = np.cos(angle)
    sin_ref = np.sin(angle)
    return cos_ref, sin_ref


cos0, sin0 = make_reference(FREQ_ZERO)
cos1, sin1 = make_reference(FREQ_ONE)


# --- Tone power ---
def tone_power(block, cos_ref, sin_ref):
    I = np.dot(block, cos_ref)
    Q = np.dot(block, sin_ref)
    return I * I + Q * Q


# --- Decode bits ---
def decode_bits(samples):
    bits = []

    for i in range(0, len(samples), SAMPLES_PER_BIT):
        block = samples[i:i + SAMPLES_PER_BIT]

        if len(block) < SAMPLES_PER_BIT:
            break

        p0 = tone_power(block, cos0, sin0)
        p1 = tone_power(block, cos1, sin1)

        bit = 1 if p1 > p0 else 0
        bits.append(bit)

    return bits


# --- Convert bits to ASCII ---
def bits_to_text(bits):
    chars = []

    for i in range(0, len(bits), 10):
        frame = bits[i:i + 10]

        if len(frame) < 10:
            break

        start = frame[0]
        data = frame[1:9]
        stop = frame[9]

        
        if start != 0 or stop != 1:
            continue

        value = 0
        for j, b in enumerate(data):   # LSB first
            value |= (b << j)

        chars.append(chr(value))

    return ''.join(chars)


# --- Main ---
def main():
    samples = read_wav("message.wav")
    bits = decode_bits(samples)
    message = bits_to_text(bits)

    print("\nDecoded message:\n")
    print(message)

    with open("MESSAGE.txt", "w") as f:
        f.write(message)


if __name__ == "__main__":
    main()