import logging
from typing import Self

import pyaudio


class AudioInput:
    """Manages capturing audio from a microphone (or other input devices)

    :param input_device: Input device to use
    :param format: Audio format to use. Default = pyaudio.paInt16
    :param channels: Number of audio channels to use. Default = 1
    :param rate: Audio rate to use. Default = 44100
    :param frames_per_buffer: Number of audio frames to capture. Default = 1024
    """

    def __init__(
        self,
        input_device: int | None = None,
        *,
        format: int = pyaudio.paInt16,
        channels: int = 1,
        rate: int = 44100,
        frames_per_buffer: int = 1024,
    ) -> None:
        self.input_device = input_device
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

    @property
    def is_active(self) -> bool:
        """Checks if the audio stream is currently active"""

        return self.stream is not None and self.stream.is_active()

    def open_audio_stream(self) -> None:
        """Open and initialize input audio stream"""

        self.logger.debug("Opening audio stream...")
        self.pyaudio = pyaudio.PyAudio()
        self.stream = self.pyaudio.open(
            rate=self.rate,
            channels=self.channels,
            format=self.format,
            input=True,
            input_device_index=self.input_device,
            frames_per_buffer=self.frames_per_buffer,
        )
        self.stream.start_stream()

    def read_audio_stream(self, num_frames: int | None = None) -> bytes:
        """Reads audio data from the input stream"""

        if self.stream is None:
            raise RuntimeError("Input audio stream is not open. Open stream first")

        num_frames = num_frames or self.frames_per_buffer
        self.logger.debug(
            "Reading %s frames from audio stream...",
            num_frames or self.frames_per_buffer,
        )

        return self.stream.read(num_frames)

    def close_audio_stream(self) -> None:
        """Closes and terminate input audio stream"""

        self.logger.debug("Closing input audio stream...")
        if self.stream is not None:
            self.stream.stop_stream()
            self.stream.close()
            self.stream = None

        if self.pyaudio is not None:
            self.pyaudio.terminate()
            self.pyaudio = None
