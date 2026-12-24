from aiglitch_check.core import frame_timestamps, checklist_markdown, CHECKPOINTS

def test_timestamps():
    assert frame_timestamps(10, 0.5) == [i * 0.5 for i in range(20)]
    assert frame_timestamps(0.3, 0.5) == [0.0]

def test_checklist_covers_checkpoints():
    md = checklist_markdown("clip.mp4", [0.0, 0.5])
    for _, title, _ in CHECKPOINTS: assert title in md
