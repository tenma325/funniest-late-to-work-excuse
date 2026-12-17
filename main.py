"""遅刻の言い訳を一行で仕立てる試みの記録。

良い遅刻の言い訳は、嘘くささではなく
「今どき本当にありそう」という感覚で笑わせる。
目覚まし時計でさえアップデートと再起動と
利用規約への同意を求める時代なら、寝坊の責任を
機械の側に少しだけ預けることができる。
上司にそのまま声に出して言える短さと、
言い訳なのに筋が通って聞こえる順序を意識し、
プログラムは一行であることと長さを確かめて
から書き出す。
"""

from pathlib import Path

ENTRY = "Sorry I'm late — my alarm clock updated overnight, restarted, and then asked me to accept new terms and conditions before it would ring."


def excuse_blame_target(text: str) -> str:
    """Return what the excuse quietly blames for the lateness.

    The brief rewards an excuse that sounds ridiculous yet
    believable, so the helper checks that the line shifts
    the blame onto an everyday device (the alarm clock)
    rather than onto a wild, implausible disaster, and
    labels the line accordingly.
    """
    lowered = text.lower()
    if "alarm clock" in lowered:
        return "alarm-clock"
    return "other"


def excuse_signature(text: str = ENTRY) -> str:
    """Return a short signature built from the line's shape.

    The signature mixes the blame-target label with the
    total character length, so a draft that changes either
    the culprit or the wording produces a new label.
    """
    return f"late-{excuse_blame_target(text)}-{len(text)}c"


def manager_ready(text: str = ENTRY) -> bool:
    """Return True when the line can be said aloud to a manager.

    A late excuse only lands if it can be delivered in one
    breath, in a meeting doorway, without any setup. The
    check keeps the line to a single sentence-sized burst
    that opens with the apology itself, so the speaker can
    say it exactly as written and stop there.
    """
    return text.startswith("Sorry") and len(text) <= 200


def believability_note() -> str:
    """Return a short note on why the excuse almost works.

    Everyone has watched a phone or laptop refuse to work
    until an update, a restart and a fresh consent click
    were done. Moving that exact ritual into the alarm
    clock makes the lateness feel oddly plausible.
    """
    return "The update ritual is real; only the clock is new."


def main() -> None:
    # Verify the single-line shape and the alarm-clock anchor.
    assert len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.startswith("Sorry I'm late")
    assert excuse_blame_target(ENTRY) == "alarm-clock"
    assert manager_ready()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {excuse_signature()})")
    print(believability_note())


if __name__ == "__main__":
    main()
