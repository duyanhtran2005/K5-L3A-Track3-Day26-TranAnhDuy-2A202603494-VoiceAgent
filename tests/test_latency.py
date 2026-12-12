from types import SimpleNamespace

from pipecat.frames.frames import (
    BotStartedSpeakingFrame,
    UserStartedSpeakingFrame,
    UserStoppedSpeakingFrame,
)
from pipecat.observers.base_observer import FramePushed
from pipecat.processors.frame_processor import FrameDirection

from voice_agent.latency import LatencyObserver, cmd_latency
from voice_agent.transcript import TranscriptLogger, read_transcript


async def test_latency_skips_greeting_stale_turn_and_broadcast_copy(tmp_path, capsys):
    log = TranscriptLogger("test", tmp_path)
    observer = LatencyObserver(log)
    assert not observer.observe_every_push
    up, down = FrameDirection.UPSTREAM, FrameDirection.DOWNSTREAM
    events = [
        (BotStartedSpeakingFrame, down),
        (UserStoppedSpeakingFrame, down),
        (UserStartedSpeakingFrame, down),
        (BotStartedSpeakingFrame, down),
        (UserStoppedSpeakingFrame, down),
        (BotStartedSpeakingFrame, up),
        (BotStartedSpeakingFrame, down),
        (BotStartedSpeakingFrame, down),
    ]
    for t, (cls, direction) in enumerate(events):
        await observer.on_push_frame(FramePushed(None, None, cls(), direction, t * 10**9))
    assert [row["seconds"] for row in read_transcript(log.path)] == [2.0]
    assert cmd_latency(SimpleNamespace(paths=[str(tmp_path / "*.jsonl")])) == 0
    assert "p90=2.000" in capsys.readouterr().out
