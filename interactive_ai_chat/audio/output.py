import logging
from typing import Self

import pyaudio


class AudioOutput:
    """Manager outputting audio to speakers (or other output devices)

    :param output_device: Input device to use
    :param format: Audio format to use. Default = pyaudio.paInt16
    :param channels: Number of audio channels to use. Default = 1
    :param rate: Audio rate to use. Default = 44100
    :param frames_per_buffer: Number of audio frames to capture. Default = 1024
    """

    def __init__(
        self,
        output_device: int | None = None,
        *,
        format: int = pyaudio.paInt16,
        channels: int = 1,
        rate: int = 44100,
        frames_per_buffer: int = 1024,
    ) -> None:
        self.output_device = output_device
        self.format = format
        self.channels = channels
        self.rate = rate
        self.frames_per_buffer = frames_per_buffer

        self.pyaudio: pyaudio.PyAudio | None = None
        self.stream: pyaudio.Stream | None = None
        self.logger = logging.getLogger(__name__)

    def __enter__(self) -> Self:
        self.open_audio_stream()
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close_audio_stream()

    def open_audio_stream(self) -> None:
        """Open and initialize output audio stream"""

        self.logger.debug("Opening output audio stream...")
        self.pyaudio = pyaudio.PyAudio()
        self.stream = self.pyaudio.open(
            rate=self.rate,
            channels=self.channels,
            format=self.format,
            output=True,
            output_device_index=self.output_device,
            frames_per_buffer=self.frames_per_buffer,
        )
        self.stream.start_stream()

    def write_audio_data(self, data: bytes) -> None:
        """Writes audio data to the output stream"""

        if self.stream is None:
            raise RuntimeError("Output audio stream is not open. Open stream first")

        self.stream.write(data)

    def stream_audio_data(self, stream: pyaudio.Stream) -> None:
        """Streams audio data from a given stream"""

        if self.stream is None:
            raise RuntimeError("Output audio stream is not open. Open stream first")

        while stream.is_active():
            data = stream.read(self.frames_per_buffer)
            self.write_audio_data(data)

    def close_audio_stream(self) -> None:
        """Close and terminate output audio stream"""

        self.logger.debug("Closing output audio stream...")
        if self.stream is not None:
            self.stream.stop_stream()
            self.stream.close()
            self.stream = None

        if self.pyaudio is not None:
            self.pyaudio.terminate()
            self.pyaudio = None
