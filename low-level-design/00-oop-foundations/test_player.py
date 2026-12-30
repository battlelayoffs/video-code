"""Rules agreed in the video, run against every version that should keep them."""

import subprocess
import sys
from dataclasses import FrozenInstanceError
from pathlib import Path

import pytest

import player as final
import step2_mistake
import step2_player
import step3_player
import step3_set_volume
import step4_no_guard
import step4_player
import step6_player
import step7_inside
import step7_player
from errors import NothingToPlayError, PlayerError
from exercise_solution import PlayCounter
from fake_speaker import FakeSpeaker
from library import Library, NotFoundError
from screen import skip_button
from step5_radio import RadioPlayer
from step8_modes import next_index

HERE = Path(__file__).parent


def with_song(make_player):
    def build(module):
        player = make_player(module)
        player.add(module.Song("Song A", 95))
        return player
    return build


one_song = lambda m: m.Player(m.Song("Song A", 95))
queued = with_song(lambda m: m.Player())
with_speaker = with_song(lambda m: m.Player(FakeSpeaker()))

ALL = [
    pytest.param(step2_player, one_song, id="step2"),
    pytest.param(step3_set_volume, one_song, id="step3-set-volume"),
    pytest.param(step3_player, one_song, id="step3"),
    pytest.param(step4_no_guard, queued, id="step4-no-guard"),
    pytest.param(step4_player, queued, id="step4"),
    pytest.param(step6_player, queued, id="step6"),
    pytest.param(step7_inside, queued, id="step7-inside"),
    pytest.param(step7_player, with_speaker, id="step7"),
    pytest.param(final, with_speaker, id="final"),
]
GUARDED = ALL[2:]
QUEUE = [
    pytest.param(step4_player.Player, id="step4"),
    pytest.param(step6_player.Player, id="step6"),
    pytest.param(step7_inside.Player, id="step7-inside"),
    pytest.param(lambda: step7_player.Player(FakeSpeaker()), id="step7"),
    pytest.param(lambda: final.Player(FakeSpeaker()), id="final"),
]


@pytest.mark.parametrize("module, build", ALL)
def test_skip_moves_and_never_passes_the_end(module, build):
    player = build(module)
    assert [player.skip_forward(30) for _ in range(4)] == [30, 60, 90, 95]


@pytest.mark.parametrize("module, build", ALL)
@pytest.mark.parametrize("seconds", [0, -5])
def test_skip_must_be_above_zero(module, build, seconds):
    player = build(module)
    with pytest.raises(ValueError):
        player.skip_forward(seconds)
    assert player.skip_forward(1) == 1


def test_step2_volume_is_open():
    player = one_song(step2_player)
    player.volume = 900
    assert player.volume == 900


@pytest.mark.parametrize("module, build", GUARDED)
def test_volume_stays_in_range(module, build):
    player = build(module)
    for level in (0, 100):
        player.set_volume(level)
        assert player.volume == level
    for level in (-1, 101, 900):
        with pytest.raises(ValueError):
            player.set_volume(level)
    assert player.volume == 100
    with pytest.raises(AttributeError):
        player.volume = 900


@pytest.mark.parametrize("module, build", GUARDED)
def test_play_button(module, build):
    player = build(module)
    seen = [player.state]
    for _ in range(3):
        player.press_play()
        seen.append(player.state)
    s = module.State
    assert seen == [s.STOPPED, s.PLAYING, s.PAUSED, s.PLAYING]


def test_forgetting_self_stops_at_the_first_skip():
    with pytest.raises(UnboundLocalError):
        one_song(step2_mistake).skip_forward(30)


def test_frozen_song():
    song = step2_player.Song("Song A", 95)
    with pytest.raises(FrozenInstanceError):
        song.seconds = 5


def test_step4_without_a_guard_shows_pythons_own_error():
    player = step4_no_guard.Player()
    assert player.now is None
    with pytest.raises(AttributeError, match="NoneType"):
        player.skip_forward(30)


@pytest.mark.parametrize("make", QUEUE)
def test_empty_queue_is_a_named_error_and_changes_nothing(make):
    player = make()
    before = player.state
    assert player.now is None
    for action in (player.press_play, lambda: player.skip_forward(30)):
        with pytest.raises(NothingToPlayError):
            action()
    assert player.state == before


def test_library():
    library = Library()
    song = final.Song("Song B", 200)
    library.add(song)
    assert library.find("Song B") is song
    with pytest.raises(NotFoundError):
        library.find("Song Z")


def test_two_items_with_one_title_the_later_one_wins():
    library = Library()
    library.add(final.Song("Song B", 200))
    library.add(final.Song("Song B", 10))
    assert library.find("Song B").seconds == 10


def test_step5_radio_skips_into_the_future():
    radio = RadioPlayer("Radio X")
    radio.press_play()
    assert radio.skip_forward(30) == 30


@pytest.mark.parametrize("module, player", [
    (step6_player, step6_player.Player()),
    (step7_player, step7_player.Player(FakeSpeaker())),
    (final, final.Player(FakeSpeaker())),
], ids=["step6", "step7", "final"])
def test_live_radio_refuses_and_the_same_screen_says_so(module, player, capsys):
    player.add(module.LiveRadio("Radio X"))
    skip_button(player, 30)
    assert capsys.readouterr().out == "Sorry: Radio X is live\n"
    with pytest.raises(module.CannotSkipError):
        player.skip_forward(30)


def test_every_named_error_is_a_player_error():
    for error in (NothingToPlayError, NotFoundError, final.CannotSkipError):
        assert issubclass(error, PlayerError)


def make(rule=final.in_order, count=3):
    speaker = FakeSpeaker()
    player = final.Player(speaker, rule)
    for name in "ABC"[:count]:
        player.add(final.Song(f"Song {name}", 95))
    return player, speaker


def test_fake_speaker_hears_play_pause_and_next():
    player, speaker = make()
    player.press_play()
    player.next_item()
    player.press_play()
    assert speaker.heard == ["Song A", "Song B", "stop"]


def test_in_order_goes_back_to_the_first_and_position_resets():
    player, _ = make()
    player.skip_forward(30)
    titles = []
    for _ in range(3):
        player.next_item()
        titles.append(player.now.title)
    assert titles == ["Song B", "Song C", "Song A"]
    assert player.skip_forward(10) == 10


def test_repeat_one_stays():
    player, _ = make(final.repeat_one)
    player.next_item()
    assert player.now.title == "Song A"


def test_the_mode_version_hides_a_typo():
    assert next_index("repeat one", 0, 3) == 0
    assert next_index("repeat-one", 0, 3) == 1


def test_next_on_an_empty_queue():
    player, _ = make(count=0)
    with pytest.raises(NothingToPlayError):
        player.next_item()


def test_listeners_and_the_exercise():
    player, _ = make(count=2)
    counter, titles = PlayCounter(), []
    player.on_change(titles.append)
    player.on_change(counter.hear)
    for _ in range(3):
        player.next_item()
    assert titles == ["Song B", "Song A", "Song B"]
    assert (counter.count("Song A"), counter.count("Song B"), counter.count("Song Z")) == (1, 2, 0)


def test_step3_set_volume_checks_but_the_field_is_still_open():
    player = one_song(step3_set_volume)
    with pytest.raises(ValueError):
        player.set_volume(900)
    assert player.volume == 50
    player.volume = 900
    assert player.volume == 900


def test_a_class_without_the_promised_method_cannot_be_created():
    class Podcast(final.Playable):
        title = "Podcast P"

    with pytest.raises(TypeError, match="land_at"):
        Podcast()


def test_adding_the_same_title_again_sets_its_likes_back_to_zero():
    library = Library()
    library.add(final.Song("Song B", 200))
    library.like("Song B")
    library.add(final.Song("Song B", 10))
    assert library.find("Song B").seconds == 10
    assert library.like("Song B") == 1


def test_a_rule_that_returns_a_place_outside_the_queue_is_not_caught():
    player, _ = make(lambda index, count: count, count=2)
    player.next_item()
    with pytest.raises(IndexError):
        player.now


def test_a_failing_speaker_leaves_the_state_at_playing():
    class NoSoundCard(FakeSpeaker):
        def play(self, title, position):
            raise RuntimeError("no sound card")

    player = final.Player(NoSoundCard())
    player.add(final.Song("Song A", 95))
    with pytest.raises(RuntimeError):
        player.press_play()
    assert player.state == final.State.PLAYING


def test_the_screen_does_not_catch_a_wrong_number_of_seconds():
    player, _ = make()
    with pytest.raises(ValueError):
        skip_button(player, 0)


def test_likes_count_up_and_unknown_titles_stop():
    library = Library()
    library.add(final.Song("Song B", 200))
    assert [library.like("Song B"), library.like("Song B")] == [1, 2]
    with pytest.raises(NotFoundError):
        library.like("Song Z")


def test_the_first_song_is_not_announced():
    player, speaker = make(count=2)
    counter = PlayCounter()
    player.on_change(counter.hear)
    player.press_play()
    assert speaker.heard == ["Song A"] and counter.count("Song A") == 0
    player.next_item()
    assert counter.count("Song B") == 1


def test_repeat_one_announces_the_same_title_again():
    player, _ = make(final.repeat_one, count=2)
    counter = PlayCounter()
    player.on_change(counter.hear)
    player.next_item()
    player.next_item()
    assert counter.count("Song A") == 2


def test_a_failing_listener_stops_the_ones_after_it():
    player, _ = make(count=2)
    heard = []

    def broken(title):
        raise RuntimeError(title)

    player.on_change(broken)
    player.on_change(heard.append)
    with pytest.raises(RuntimeError):
        player.next_item()
    assert heard == []


def test_exercise_needs_the_check_for_a_missing_title():
    counts = {}
    with pytest.raises(KeyError):
        counts["Song A"] = counts["Song A"] + 1


RUNS = {
    "step1_lists.py": "Song A is 200 seconds long",
    "main1.py": "Song A / Song B",
    "main1_frozen.py": "FrozenInstanceError: cannot assign to field 'seconds'",
    "main2_mistake.py": "UnboundLocalError: cannot access local variable 'position'",
    "main2_guard.py": "ValueError: Skip more than zero seconds",
    "main3_start.py": "State.STOPPED",
    "main4_error.py": "NothingToPlayError: Add something to play first",
    "main6_song.py": "95",
    "main7_inside.py": "Playing Song A from 0",
    "main8_listeners.py": "Lock screen: Song B\nHeadphones say: Song B",
    "main2.py": "30\n60\n90\n95",
    "main3_open.py": "Volume: 900",
    "main3_set.py": "ValueError: Volume goes from 0 to 100",
    "main3_volume.py": "Volume: 50\n",
    "main3_state.py": "State.PLAYING\nState.PAUSED\nState.PLAYING",
    "main4_no_guard.py": "'NoneType' object has no attribute 'seconds'",
    "main4.py": "Sorry: Add something to play first\nNow at 30",
    "main9_library.py": "NotFoundError: Song Z",
    "main9_likes.py": "1\n2",
    "main9.py": "1 1 0",
    "main6_radio.py": "CannotSkipError: Radio X is live",
    "step5_refuses.py": "NotImplementedError: Radio is live",
    "main5.py": "Now at 30",
    "main6.py": "Now at 30\nSorry: Radio X is live",
    "main7.py": "['Song A', 'stop']",
    "step8_modes.py": "Next: 1",
    "main8_brackets.py": "missing 2 required positional arguments",
    "main8_rules.py": "Playing Song A from 0\nPlaying Song B from 0\nPlaying Song A from 0\nPlaying Song A from 0",
}


def test_setting_the_volume_from_outside_stops():
    run = subprocess.run([sys.executable, "main3_volume.py"], cwd=HERE, capture_output=True, text=True)
    assert "property 'volume' of 'Player' object has no setter" in run.stderr


@pytest.mark.parametrize("name", RUNS)
def test_every_run_on_screen_prints_what_the_screen_shows(name):
    run = subprocess.run([sys.executable, name], cwd=HERE, capture_output=True, text=True)
    assert RUNS[name] in run.stdout + run.stderr


def test_every_main_file_is_covered():
    assert {p.name for p in HERE.glob("main*.py")} <= set(RUNS)
