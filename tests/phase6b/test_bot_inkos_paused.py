"""InkOS-paused mode (2026-09-29): the author writes chapters directly with
Claude Code, so every bot action that calls InkOS (regen / revise / approve)
must refuse, and the command menu must only list the read-only commands."""
import asyncio
import datetime
import json

import pytest
from telegram import CallbackQuery, Chat, Message, Update, User

from src.telegram import actions, bot

CHAT_ID = 123456789


@pytest.fixture(autouse=True)
def _patch_repo_root(monkeypatch, tmp_path):
    monkeypatch.setattr(bot, "REPO_ROOT", tmp_path)
    monkeypatch.setenv("TELEGRAM_CHAT_ID", str(CHAT_ID))
    return tmp_path


def _set_paused(repo_root, value: bool) -> None:
    (repo_root / "config.yaml").write_text(f"inkos_paused: {str(value).lower()}\n", encoding="utf-8")


def _command_update(text: str) -> Update:
    chat = Chat(id=CHAT_ID, type="private")
    message = Message(message_id=1, date=datetime.datetime.now(), chat=chat, text=text)
    return Update(update_id=1, message=message)


def _callback_update(data: str) -> Update:
    user = User(id=CHAT_ID, first_name="A", is_bot=False)
    chat = Chat(id=CHAT_ID, type="private")
    message = Message(message_id=1, date=datetime.datetime.now(), chat=chat, text="card")
    query = CallbackQuery(id="1", from_user=user, chat_instance="x", data=data, message=message)
    return Update(update_id=1, callback_query=query)


class _Ctx:
    args: list[str] = []


def _record_replies(monkeypatch) -> list[str]:
    sent: list[str] = []

    async def fake_reply_text(self, text, *a, **k):
        sent.append(text)

    async def fake_answer(self, *a, **k):
        return None

    async def fake_edit(self, text, *a, **k):
        sent.append(text)

    monkeypatch.setattr(Message, "reply_text", fake_reply_text)
    monkeypatch.setattr(CallbackQuery, "answer", fake_answer)
    monkeypatch.setattr(CallbackQuery, "edit_message_text", fake_edit)
    return sent


def _one_pending_chapter(repo_root) -> None:
    chapters = repo_root / "books" / "aethon" / "chapters"
    chapters.mkdir(parents=True)
    (chapters / "index.json").write_text(
        json.dumps([{"number": 5, "title": "T", "status": "audit-failed"}]), encoding="utf-8"
    )


def test_inkos_paused_reads_config_flag(tmp_path):
    assert bot._inkos_paused() is False  # no config.yaml at all
    _set_paused(tmp_path, True)
    assert bot._inkos_paused() is True
    _set_paused(tmp_path, False)
    assert bot._inkos_paused() is False


def test_regen_command_refuses_when_paused(monkeypatch, tmp_path):
    _set_paused(tmp_path, True)
    _one_pending_chapter(tmp_path)
    sent = _record_replies(monkeypatch)
    called: list[int] = []
    monkeypatch.setattr(actions, "regen_chapter", lambda *a: called.append(1))

    asyncio.run(bot._regen_command(_command_update("/regen"), _Ctx()))

    assert called == []
    assert sent and "paused" in sent[0].lower()


@pytest.mark.parametrize("data", ["approve_chapter:5", "regen_chapter:5", "revise_chapter:5"])
def test_inkos_callbacks_refuse_when_paused(monkeypatch, tmp_path, data):
    _set_paused(tmp_path, True)
    sent = _record_replies(monkeypatch)
    called: list[int] = []
    for name in ("approve_chapter", "regen_chapter", "revise_chapter"):
        monkeypatch.setattr(actions, name, lambda *a, **k: called.append(1))

    asyncio.run(bot._callback_query_handler(_callback_update(data), _Ctx()))

    assert called == []
    assert sent and "paused" in sent[0].lower()


def test_build_bot_commands_lists_only_read_only_commands_when_paused():
    names = {c.command for c in bot.build_bot_commands(inkos_paused=True)}
    assert names == {"status", "chapter", "book", "query"}


def test_build_bot_commands_default_is_unchanged():
    names = {c.command for c in bot.build_bot_commands()}
    assert {"regen", "skip", "pause", "resume"} <= names


def test_post_init_uses_paused_flag_from_config(monkeypatch, tmp_path):
    _set_paused(tmp_path, True)
    application = bot.build_application("123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11")
    calls = []

    class FakeBot:
        async def set_my_commands(self, commands):
            calls.append({c.command for c in commands})

    application.bot = FakeBot()
    asyncio.run(bot._post_init(application))

    assert calls == [{"status", "chapter", "book", "query"}]
