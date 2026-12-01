import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import common  # noqa: E402


class CommonTests(unittest.TestCase):
    def test_model_base_unifies_version_separators_and_glued_digits(self):
        cases = {
            'claude-opus4-8': 'claude-opus-4-8',
            'claude-opus-4.6': 'claude-opus-4-6',
            'claude-sonnet5-5': 'claude-sonnet-5-5',
            '[AWS] claude-sonnet-4-5-20250929-thinking': 'claude-sonnet-4-5',
            'gpt-5-6-sol': 'gpt-5.6-sol',
            'gpt5.6sol': 'gpt-5.6-sol',
            'gpt-5.6sol': 'gpt-5.6-sol',
            'gpt-image2': 'gpt-image-2',
            'gpt-image-2-5-sunburst': 'gpt-image-2.5-sunburst',
            'gpt-6astra': 'gpt-6-astra',
            'gpt-35-turbo': 'gpt-3.5-turbo',
            'gemini-3-8-flash': 'gemini-3.8-flash',
            'gemini4-argon': 'gemini-4-argon',
            'deepseek-v4-1-flash': 'deepseek-v4.1-flash',
            'deepseek-v4pro': 'deepseek-v4-pro',
            'deepseekv4flash': 'deepseek-v4-flash',
            'grok-4-6': 'grok-4.6',
            'grok.4.6': 'grok-4.6',
            'grok4.5': 'grok-4.5',
            'glm-5-3-flash': 'glm-5.3-flash',
            'glm5.2': 'glm-5.2',
            'kimi-k2-5': 'kimi-k2.5',
            'doubao-seed-2.1-pro': 'doubao-seed-2-1-pro',
            'doubao-seed-2-1-pro': 'doubao-seed-2-1-pro',
            'qwen-3.8-max': 'qwen3.8-max',
            'qwen3-8-max': 'qwen3.8-max',
            'qwen-3-8-max': 'qwen3.8-max',
            'qwen-plus': 'qwen-plus',
            'mimo-v2-5-pro': 'mimo-v2.5-pro',
        }
        for raw, expected in cases.items():
            with self.subTest(raw=raw):
                self.assertEqual(common.model_base(raw), expected)

    def test_family_classification(self):
        self.assertEqual(common.family('gpt-6.1-sol'), 'openai')
        self.assertEqual(common.family('claude-opus-5-5'), 'claude')
        self.assertEqual(common.family('gemini-4-argon'), 'gemini')
        self.assertEqual(common.family('grok-4.6'), 'grok')
        self.assertEqual(common.family('deepseek-v4.1-flash'), 'deepseek')
        self.assertEqual(common.family('qwen3.8-max'), 'qwen')
        self.assertEqual(common.family('doubao-seed-2-1-pro'), 'doubao')
        self.assertEqual(common.family('flux-pro'), 'media')
        self.assertEqual(common.family('unknown-custom'), 'other')

    def test_text_contact_and_name_sanitization(self):
        self.assertEqual(common.clean_text('v1.0.0\n\t  rc1\r\n'), 'v1.0.0 rc1')
        self.assertTrue(common.has_contact('联系QQ：2146917709'))
        self.assertTrue(common.has_contact('Sub2API | 客服QQ:7284705'))
        self.assertTrue(common.has_contact('support@example.com'))
        self.assertTrue(common.has_contact('https://t.me/somegroup'))
        self.assertFalse(common.has_contact('Levogat API'))

        self.assertEqual(common.strip_contacts('MyAPI | 客服QQ:1234567'), 'MyAPI')
        self.assertEqual(common.detect_notice_tag('网站服务器11月中旬到期 请看网站公告进行迁移'), '迁移/停运')
        self.assertEqual(common.detect_notice_tag('Midalo AI'), '')

        self.assertTrue(common.is_generic_name('Sub2API - AI API Gateway'))
        self.assertTrue(common.is_generic_name('New API'))
        self.assertTrue(common.is_non_relay_name('微信服务器'))
        self.assertEqual(common.clean_site_name('Sub2API - AI API Gateway'), '')
        self.assertEqual(common.clean_site_name('Sub2API | 客服QQ:7284705'), '')
        self.assertEqual(
            common.clean_site_name('AwesomeAPI | 全模型聚合中转平台支持 GPT Claude Gemini DeepSeek 全系列模型接入', from_title=True),
            'AwesomeAPI',
        )

    def test_channel_classification(self):
        self.assertEqual(common.classify_channel('Claude-Kiro-逆向', 'claude-opus-5'), '逆向')
        self.assertEqual(common.classify_channel('官转直连', 'gpt-6-sol'), '官转')
        self.assertEqual(common.classify_channel('纯AZ', 'gpt-5.6-sol'), 'AZ')
        self.assertEqual(common.classify_channel('AWS-Bedrock', 'claude-sonnet-5'), 'AWS')
        self.assertEqual(common.classify_channel('号池分组', 'claude-opus-5'), '号池')
        self.assertEqual(common.classify_channel('限时特价', 'gpt-6-sol'), '特价')
        self.assertEqual(common.classify_channel('default', '[Cursor] claude-opus-5'), '逆向')
        self.assertEqual(common.classify_channel('default', 'gpt-6-sol'), '')


if __name__ == '__main__':
    unittest.main()
