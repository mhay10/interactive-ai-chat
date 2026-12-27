import logging
import wave

from interactive_ai_chat.audio.input import AudioInput

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    # Read audio data
    logger.info("Starting audio recording...")
    audio_input = AudioInput()
    audio_input.open_audio_stream()

    # Record for 5 seconds
    if audio_input.pyaudio is not None:
        sample_width = audio_input.pyaudio.get_sample_size(audio_input.format)

    frames = audio_input.read_audio_stream(num_frames=audio_input.rate * 5)

    # Write to wav file
    logger.info("Writing audio data to output.wav...")
    with wave.open("output.wav", "wb") as wf:
        wf.setnchannels(audio_input.channels)
        wf.setframerate(audio_input.rate)
        wf.setsampwidth(sample_width)
        wf.writeframes(frames)


if __name__ == "__main__":
    main()
