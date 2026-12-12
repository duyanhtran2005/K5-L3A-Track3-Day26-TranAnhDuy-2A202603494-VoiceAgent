"""Độ trễ từ cuối lượt theo Pipecat đến khi transport bắt đầu phát."""

from __future__ import annotations

from glob import glob
from math import ceil
from pathlib import Path
from statistics import mean

from pipecat.frames.frames import (
    BotStartedSpeakingFrame,
    UserStartedSpeakingFrame,
    UserStoppedSpeakingFrame,
)
from pipecat.observers.base_observer import BaseObserver, FramePushed
from pipecat.processors.frame_processor import FrameDirection

from .transcript import TranscriptLogger, read_transcript


class LatencyObserver(BaseObserver):
    def __init__(self, transcript: TranscriptLogger):
        super().__init__(observe_every_push=False)
        self.transcript = transcript
        self.stop_ns: int | None = None

    async def on_push_frame(self, data: FramePushed):
        if data.direction != FrameDirection.DOWNSTREAM:
            return
        if isinstance(data.frame, UserStartedSpeakingFrame):
            self.stop_ns = None
        elif isinstance(data.frame, UserStoppedSpeakingFrame):
            self.stop_ns = data.timestamp
        elif isinstance(data.frame, BotStartedSpeakingFrame) and self.stop_ns is not None:
            elapsed = (data.timestamp - self.stop_ns) / 1e9
            self.transcript.write(
                "metric",
                "turn_latency",
                stop_ns=self.stop_ns,
                start_ns=data.timestamp,
                seconds=elapsed,
            )
            self.stop_ns = None


def cmd_latency(args):
    paths = sorted({Path(p) for pattern in args.paths for p in glob(pattern)})
    values = sorted(
        row["seconds"]
        for path in paths
        for row in read_transcript(path)
        if row.get("role") == "metric" and row["text"] == "turn_latency"
    )
    if not values:
        print("Chưa có lượt đo trong các transcript đã chọn.")
        return 1
    p90 = values[ceil(0.9 * len(values)) - 1]
    print(f"n={len(values)}  mean={mean(values):.3f} s  p90={p90:.3f} s")
    return 0
