import logging

from interactive_ai_chat.audio.input import AudioInput
from interactive_ai_chat.audio.output import AudioOutput

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    with AudioInput() as audio_input, AudioOutput() as audio_output:
        # Stream direct audio from input to output
        logger.info("Streaming audio from input to output...")
        try:
            while True:
                audio_data = audio_input.read_audio_stream()
                audio_output.write_audio_data(audio_data)
        except KeyboardInterrupt:
            logger.info("Stopping audio streaming...")


if __name__ == "__main__":
    main()
