"""Basic behaviour of lang_judge and the --lang option. Sentences are hand-written.  python scripts/test_lang_judge.py"""
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import guard_reply  # noqa: E402
import lang_judge as J  # noqa: E402

EN = "Now let me check the remaining tests before moving on."
SAMPLES = {
    "ko": "설정 파일을 읽고 테스트를 다시 돌려 보겠습니다.",
    "ja": "設定ファイルを読んで、テストをもう一度実行します。",
    "zh": "我先读取配置文件，然后重新运行这些测试。",
    "ar": "سأقرأ ملف الإعدادات ثم أعيد تشغيل الاختبارات.",
    "hi": "मैं पहले सेटिंग फ़ाइल पढ़ूँगा और फिर टेस्ट दोबारा चलाऊँगा।",
    "ru": "Сначала я прочитаю файл настроек, а затем снова запущу тесты.",
    "es": "Voy a leer el archivo de configuración y luego ejecuto las pruebas de nuevo.",
    "pt": "Vou ler o arquivo de configuração e depois executo os testes de novo, isso não é um problema.",
    "fr": "Je vais lire le fichier de configuration et relancer les tests dans ce dossier.",
    "de": "Ich lese jetzt die Konfigurationsdatei und führe die Tests noch einmal aus, das ist nicht der Fehler.",
    "en": EN,
}


class Problems(unittest.TestCase):
    def test_own_language_passes(self):
        for lang, s in SAMPLES.items():
            self.assertEqual(J.problems(s, lang), [], lang)

    def test_english_inside_another_language_is_caught(self):
        for lang in SAMPLES:
            if lang != "en":
                self.assertTrue(J.problems(SAMPLES[lang] + "\n\n" + EN, lang), lang)

    def test_another_language_inside_english_is_caught(self):
        for lang in ("ko", "ja", "zh", "ar", "hi", "ru", "es", "de"):
            self.assertTrue(J.problems(EN + "\n\n" + SAMPLES[lang], "en"), lang)

    def test_other_script_is_caught(self):
        self.assertTrue(J.problems(SAMPLES["ko"], "ar"))
        self.assertTrue(J.problems(SAMPLES["ja"], "hi"))
        self.assertTrue(J.problems(SAMPLES["zh"], "ja"))

    def test_code_quotes_and_values_are_skipped(self):
        self.assertEqual(J.problems("오류는 `KeyError: missing key in the table`입니다.", "ko"), [])
        self.assertEqual(J.problems("커밋 제목은 \"Share the fallback chain across locales\"입니다.", "ko"), [])
        self.assertEqual(J.problems("```\nthis is a code block with the words\n```\n고쳤습니다.", "ko"), [])
        self.assertEqual(J.problems("| 항목 | 값 |\n|---|---|\n| 작성자 | notify-bot release team |", "ko"), [])

    def test_unknown_code_returns_nothing(self):
        self.assertEqual(J.problems(EN, "vi"), [])


class Option(unittest.TestCase):
    def test_check_without_lang_is_unchanged(self):
        self.assertEqual(guard_reply.check(EN), [])
        self.assertEqual(guard_reply.check(SAMPLES["ko"] + " " + EN), [])

    def test_check_with_lang(self):
        self.assertTrue(any(i.startswith("reply-language") for i in guard_reply.check(EN, "ko")))
        self.assertEqual(guard_reply.check(SAMPLES["ko"], "ko"), [])
        self.assertTrue(guard_reply.check(EN + "\n\n" + SAMPLES["ko"], "en"))

    def _run(self, script, *args, text=None):
        return subprocess.run([sys.executable, "-B", os.path.join(HERE, script), *args], input=text,
                              capture_output=True, text=True, encoding="utf-8")

    def test_cli(self):
        self.assertEqual(self._run("guard_reply.py", "--lang", "ko", "-", text=EN).returncode, 1)
        self.assertEqual(self._run("guard_reply.py", "--lang", "en", "-", text=EN).returncode, 0)
        self.assertEqual(self._run("guard_reply.py", "-", text=EN).returncode, 0)
        r = self._run("guard_reply.py", "--lang", "xx", "-", text=EN)
        self.assertEqual(r.returncode, 2)
        self.assertIn("supported", r.stdout)
        self.assertEqual(self._run("guard.py", "--lang", "xx", HERE).returncode, 2)


if __name__ == "__main__":
    unittest.main()
