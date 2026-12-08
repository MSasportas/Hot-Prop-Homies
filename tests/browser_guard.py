"""Browser-test prerequisites. Locally a missing browser skips the test; in CI (GitHub sets CI=true) it fails, so a green run always means the checks ran."""
import os
import unittest

IN_CI = bool(os.environ.get("CI"))


def require_playwright(sync_playwright):
    """Class decorator: skip without playwright locally, fail in CI."""
    if sync_playwright:
        return lambda cls: cls
    if IN_CI:
        def fail(cls):
            def test_playwright_is_installed(self):
                self.fail("playwright is not installed")
            return type(cls.__name__, (unittest.TestCase,), {"test_playwright_is_installed": test_playwright_is_installed})
        return fail
    return unittest.skip("playwright not installed")


def launch_chromium(play, server):
    """Launch chromium for a test class; cleans up and skips (locally) or raises (CI) when it cannot start."""
    try:
        return play.chromium.launch()
    except Exception as err:
        play.stop()
        server.shutdown()
        if IN_CI:
            raise
        raise unittest.SkipTest("chromium not available: %s" % str(err).splitlines()[0])
