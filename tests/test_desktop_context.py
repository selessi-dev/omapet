import subprocess
import unittest

from integrations.desktop_context import observe, parse_active_window, parse_session_hints, parse_workspace, unavailable_context


def completed(stdout, returncode=0):
    return subprocess.CompletedProcess([], returncode, stdout, "")


class DesktopContextTests(unittest.TestCase):
    def test_observe_exposes_only_complete_volatile_context(self):
        responses = iter((completed('{"fullscreen": 0, "at": [120, 240], "size": [800, 600], "title": "private title"}'),
                          completed('{"id": 3, "monitor": "DP-2", "lastwindowtitle": "private title"}'),
                          completed('[{"name": "DP-2", "x": 100, "y": 200}]'),
                          completed("IdleHint=no\nLockedHint=yes\n")))
        context = observe(runner=lambda _: next(responses), session_id="4")
        self.assertEqual(context, {"protocol": 1, "available": True, "locked": True,
                                   "fullscreen": False, "idle": "active", "workspace": 3,
                                   "monitor": "DP-2", "platform": {"x": 20, "y": 40, "width": 800, "height": 600}})

    def test_idle_context_is_not_persisted_or_inferred(self):
        responses = iter((completed("{}"), completed('{"id": 1, "monitor": "DP-2"}'),
                          completed('[{"name": "DP-2", "x": 0, "y": 0}]'),
                          completed("IdleHint=yes\nLockedHint=no\n")))
        context = observe(runner=lambda _: next(responses), session_id="4")
        self.assertEqual(context["idle"], "idle")
        self.assertFalse(context["fullscreen"])

    def test_fullscreen_suppresses_window_platform(self):
        responses = iter((completed('{"fullscreen": 2}'), completed('{"id": 1, "monitor": "DP-2"}'),
                          completed('[{"name": "DP-2", "x": 0, "y": 0}]'),
                          completed("IdleHint=no\nLockedHint=no\n")))
        context = observe(runner=lambda _: next(responses), session_id="4")
        self.assertTrue(context["fullscreen"])
        self.assertIsNone(context["platform"])

    def test_unknown_monitor_fails_closed(self):
        responses = iter((completed('{"fullscreen": 0, "at": [0, 0], "size": [1, 1]}'),
                          completed('{"id": 1, "monitor": "missing"}'), completed("[]"),
                          completed("IdleHint=no\nLockedHint=no\n")))
        self.assertEqual(observe(runner=lambda _: next(responses), session_id="4"), unavailable_context())

    def test_missing_session_and_failed_commands_fail_closed(self):
        self.assertEqual(observe(runner=lambda _: self.fail("must not run"), session_id=""), unavailable_context())
        self.assertEqual(observe(runner=lambda _: completed("", returncode=1), session_id="4"), unavailable_context())

    def test_invalid_or_incomplete_responses_fail_closed(self):
        for active, session in (("[]", "IdleHint=no\nLockedHint=no\n"),
                                ("{", "IdleHint=no\nLockedHint=no\n"),
                                ("{}", "IdleHint=no\n"),
                                ("{\"fullscreen\": true}", "IdleHint=no\nLockedHint=no\n")):
            with self.subTest(active=active, session=session):
                responses = iter((completed(active), completed('{"id": 1, "monitor": "DP-2"}'),
                                  completed('[{"name": "DP-2", "x": 0, "y": 0}]'), completed(session)))
                self.assertEqual(observe(runner=lambda _: next(responses), session_id="4"), unavailable_context())

    def test_parsers_reject_unknown_values(self):
        with self.assertRaises(ValueError):
            parse_active_window('{"fullscreen": "yes"}')
        with self.assertRaises(ValueError):
            parse_session_hints("IdleHint=maybe\nLockedHint=no\n")
        with self.assertRaises(ValueError):
            parse_workspace('{"id": "1", "monitor": "DP-2"}')


if __name__ == "__main__":
    unittest.main()
