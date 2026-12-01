#!/usr/bin/env python3
"""共享工具：路径、CSV 读写、文本/隐私清洗、模型名归一、渠道分类、域名归一与网络限速。"""
import csv
import os
import re
import ssl
import sys
import threading
import time
import urllib.error
import urllib.request
from urllib.parse import urlsplit

csv.field_size_limit(sys.maxsize)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def path(*p):
    return os.path.join(ROOT, *p)


RELAYS = path('data', 'relays', 'relays.csv')
MODELS = path('data', 'relays', 'relay-models.csv')
ALIASES = path('data', 'relays', 'aliases.csv')
SOURCES = path('data', 'raw', 'sources')
PRICE_CHANGES_DIR = path('data', 'relays', 'price-changes')

RELAY_COLS = ['domain', 'api_host', 'name', 'system', 'version', 'topup_cny_per_usd', 'discovered_via', 'veridrop_score', 'n_models', 'families',
              'aliases', 'backend_group', 'http_status', 'latency_ms', 'last_checked', 'tags', 'notes', 'fail_streak', 'tls_ok']
MODEL_COLS = ['domain', 'model', 'model_base', 'billing', 'input_usd_m', 'output_usd_m', 'call_usd',
              'group', 'group_ratio', 'model_ratio', 'source', 'flag', 'last_checked',
              'cache_read_usd_m', 'channel_type', 'n_groups', 'max_input_usd_m']
ALIAS_COLS = ['alias', 'canonical', 'reason', 'discovered_via']
ANNOTATIONS = path('data', 'relays', 'annotations.csv')
ANNOT_COLS = ['domain', 'tag', 'note', 'source', 'date']
PRICE_CHANGE_COLS = ['date', 'domain', 'model', 'model_base', 'billing', 'event', 'old_price', 'new_price']

HTTP_UA = 'ai-relay-atlas/1.0 (+https://github.com/ruruamour/ai-relay-atlas)'
_CTRL_WS_RX = re.compile(r'[\x00-\x1f\x7f\s]+')


def clean_text(val, max_len=None):
    """移除控制字符与内嵌换行，合并多余空白，保证 CSV 单行整洁。"""
    if val is None:
        return ''
    s = _CTRL_WS_RX.sub(' ', str(val)).strip()
    if max_len is not None and len(s) > max_len:
        s = s[:max_len].rstrip()
    return s


# ---------------- 隐私 / 联系方式 / 公告清洗 ----------------
CONTACT_PATTERNS = [
    re.compile(r'(?:联系|客服|售后|官方|交流|站长|通知)?\s*QQ(?:群)?\s*[:：]?\s*\d{5,12}', re.I),
    re.compile(r'(?:微信|vx|wx|wechat)\s*[:：]\s*[A-Za-z0-9_-]{5,32}', re.I),
    re.compile(r'(?:https?://)?t\.me/[A-Za-z0-9_/+]{3,}', re.I),
    re.compile(r'\b[\w.+-]+@[\w-]+\.[A-Za-z]{2,}\b'),
    re.compile(r'(?:电话|手机|tel|phone)\s*[:：]?\s*(?:\+?86[- ]?)?1[3-9]\d{9}\b', re.I),
]


def has_contact(*vals):
    """检测是否包含个人联系方式（QQ、微信、邮箱、Telegram、手机号）。"""
    for v in vals:
        s = str(v or '')
        if any(rx.search(s) for rx in CONTACT_PATTERNS):
            return True
    return False


def strip_contacts(val):
    """从站名等文本中剥离联系方式，并清理残留分隔符。"""
    s = clean_text(val)
    if not s:
        return ''
    for rx in CONTACT_PATTERNS:
        s = rx.sub('', s)
    s = re.sub(r'\s*[|｜/·\-—]+\s*$', '', s)
    s = re.sub(r'^\s*[|｜/·\-—]+\s*', '', s)
    return clean_text(s)


NOTICE_TAG_RX = re.compile(
    r'(?:服务器|站点|服务|本站).{0,16}(?:到期|迁移|停运|停止运行|暂停服务|已关闭|跑路)|'
    r'(?:已停运|已停止运行|请看.{0,8}公告.{0,8}迁移)',
    re.I,
)


def detect_notice_tag(val):
    """从站名/公告文本中提取结构化风险标签（如迁移/停运）。"""
    return '迁移/停运' if NOTICE_TAG_RX.search(str(val or '')) else ''


def annotations():
    """人工标注：域名 → [(tag, note, source)]。掺水/假模型等判断写在这里，重建不会丢。"""
    out = {}
    for r in read_csv(ANNOTATIONS):
        d = (r.get('domain') or '').strip()
        if d:
            out.setdefault(d, []).append((r.get('tag', '').strip(), r.get('note', '').strip(), r.get('source', '').strip()))
    return out


def iter_csv(p):
    """逐行读取 CSV，文件缺失时返回空迭代器。"""
    try:
        fh = open(p, newline='', encoding='utf-8')
    except FileNotFoundError:
        return
    with fh:
        yield from csv.DictReader(fh)


def read_csv(p):
    return list(iter_csv(p))


def write_csv(p, cols, rows):
    parent = os.path.dirname(p)
    if parent:
        os.makedirs(parent, exist_ok=True)
    tmp = p + '.tmp'
    with open(tmp, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction='ignore', lineterminator='\n')
        w.writeheader()
        for r in rows:
            cleaned = {c: (clean_text(r.get(c, '')) if isinstance(r.get(c, ''), str) else r.get(c, '')) for c in cols}
            w.writerow(cleaned)
    os.replace(tmp, p)


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def fmt(v):
    """数字转紧凑字符串（不用科学计数法），None -> ''。"""
    if v is None or v == '':
        return ''
    try:
        x = float(v)
    except (TypeError, ValueError):
        return str(v)
    if x == 0:
        return '0'
    s = ('%.6g' % x) if 1e-4 <= abs(x) < 1e15 else ('%.10f' % x)
    return s.rstrip('0').rstrip('.') if '.' in s and 'e' not in s else s


# ---------------- 模型名 ----------------
_FAMILY_KW = re.compile(r'(chatgpt|gpt|claude|gemini|gemma|grok|mimo|deepseek|qwen|qwq|glm|kimi|moonshot|'
                        r'doubao|minimax|abab|llama|mistral|ernie|hunyuan)')
_BRACKETS = re.compile(r'[\[\(（【][^\]\)）】]*[\]\)）】]')
_DROP = {'high', 'low', 'medium', 'xhigh', 'minimal', 'none', 'auto', 'thinking', 'nothinking',
         'maxthinking', 'think', 'nothink', 'reasoning', 'free', 'official', 'latest', 'all', 'feed',
         'bl', 'cc', 'cli', 'gcp', 'vertex', 'aistudio', 'anti', 'antigravity', 'search', 'count', 'token'}
_DATE = [re.compile(r'-\d{8}$'), re.compile(r'-2[0-9](0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])$'), re.compile(r'-\d{4}-\d{2}-\d{2}$'), re.compile(r'-\d{2}-\d{2}$'),
         re.compile(r'-\d{4}$'), re.compile(r'-(thinking|think)-\d+k?$'), re.compile(r'-\d+(\.\d+)?k$')]

_DOT_VER_FAMILIES = ('gpt-', 'gemini-', 'deepseek-', 'grok-', 'glm-', 'kimi-', 'mimo-')


def model_base(name):
    """把渠道标签、思考档位、日期等去掉，统一版本号格式，得到用于分组的基础模型名。原名仍保留在 model 列。"""
    s = (name or '').strip().lower()
    s = _BRACKETS.sub('', s)
    s = s.split('/')[-1]
    s = re.sub(r'[\s_]+', '-', s)
    m = _FAMILY_KW.search(s)
    if m and m.start() > 0:
        s = s[m.start():]
    # 修补常见粘连写法（如 gpt5.6sol、claude-opus4-8、gemini4-argon、grok.4.6、deepseek-v4pro）
    s = re.sub(r'^(gpt|gemini|grok|glm|mimo)\.?(\d)', r'\1-\2', s)
    s = re.sub(r'^gpt-image(\d)', r'gpt-image-\1', s)
    s = re.sub(r'^(claude-(?:opus|sonnet|haiku|fable|mythos))(\d)', r'\1-\2', s)
    s = re.sub(r'^deepseek(v\d)', r'deepseek-\1', s)
    s = re.sub(r'^(gpt-\d+(?:\.\d+)?)(sol|terra|astra|luna|mini|nano|pro|turbo|flash)\b', r'\1-\2', s)
    s = re.sub(r'^(deepseek-v\d+(?:\.\d+)?)(pro|flash|chat|reasoner|coder)\b', r'\1-\2', s)
    s = re.sub(r'^gpt-35(-|$)', r'gpt-3.5\1', s)
    while True:
        old = s
        for rx in _DATE:
            s = rx.sub('', s)
        parts = s.rsplit('-', 1)
        if len(parts) == 2 and parts[1] in _DROP and parts[0]:
            s = parts[0]
        if s == old:
            break
    # 版本号分隔符按主流家族习惯统一，避免小数点与连字符分裂成多个榜单
    if s.startswith(('claude', 'doubao-')):
        s = re.sub(r'(\d)\.(\d)', r'\1-\2', s)
    elif s.startswith(_DOT_VER_FAMILIES):
        # 例如 gpt-5-6-sol -> gpt-5.6-sol, gemini-3-8-flash -> gemini-3.8-flash, kimi-k2-5 -> kimi-k2.5
        s = re.sub(r'((?:^|[-vk])(?:\d))-(\d)(?=-|$)', r'\1.\2', s)
    elif s.startswith(('qwen-', 'qwen')):
        # 统一 qwen-3.8-max / qwen3-8-max / qwen-3-8-max -> qwen3.8-max；保留 qwen-plus / qwen-max 等非数字开头名
        s = re.sub(r'^qwen-(\d)', r'qwen\1', s)
        s = re.sub(r'^(qwen\d)-(\d)(?=-|$)', r'\1.\2', s)
    s = re.sub(r'-{2,}', '-', s).strip('-.')
    return s or (name or '').strip().lower()


FAMILIES = [  # (code, 显示名, 正则) —— 顺序即判定优先级
    ('openai', 'OpenAI', re.compile(r'^(gpt|chatgpt|o\d|dall-e|sora|tts-|whisper|text-embedding|codex|omni-moderation|computer-use|davinci|babbage)')),
    ('claude', 'Claude', re.compile(r'^claude')),
    ('gemini', 'Gemini', re.compile(r'^(gemini|nano-banana|imagen|veo)')),
    ('grok', 'Grok', re.compile(r'^grok')),
    ('mimo', 'MiMo', re.compile(r'^mimo')),
    ('deepseek', 'DeepSeek', re.compile(r'^deepseek')),
    ('qwen', 'Qwen', re.compile(r'^(qwen|qwq|qvq|wan\d|wanx)')),
    ('glm', 'GLM', re.compile(r'^(glm|chatglm|cogview|cogvideo)')),
    ('kimi', 'Kimi', re.compile(r'^(kimi|moonshot)')),
    ('doubao', '豆包', re.compile(r'^(doubao|seed)')),
    ('minimax', 'MiniMax', re.compile(r'^(minimax|abab|hailuo|speech-\d)')),
    ('hunyuan', '混元', re.compile(r'^(hunyuan|hy\d)')),
    ('llama', 'Llama', re.compile(r'^(llama|meta-llama|codellama)')),
    ('media', '图像/视频/音频', re.compile(r'^(flux|midjourney|mj[-_]|suno|kling|vidu|pixverse|happyhorse|runway|luma|'
                                     r'stable-diffusion|sd3|sdxl|recraft|ideogram|z-image|seedance|jimeng|udio|elevenlabs)')),
]
FAMILY_NAME = {c: n for c, n, _ in FAMILIES}
FAMILY_NAME['other'] = '其他'
FAMILY_ORDER = [c for c, _, _ in FAMILIES] + ['other']


def family(base):
    for code, _, rx in FAMILIES:
        if rx.match(base or ''):
            return code
    return 'other'


# 疑似密钥：个别站把 API Key 误填进模型名/分组名，入库前丢弃
SECRET_RX = re.compile(r'sk-[A-Za-z0-9]{32,}|sk-ant-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{35}|gh[pousr]_[A-Za-z0-9]{30,}|'
                       r'github_pat_[A-Za-z0-9_]{30,}|xai-[A-Za-z0-9]{30,}|AKIA[A-Z0-9]{16}|'
                       r'eyJ[A-Za-z0-9_-]{20,}\.eyJ[A-Za-z0-9_-]{20,}', re.I)


def has_secret(*vals):
    return any(SECRET_RX.search(v or '') for v in vals)


PROMO_RX = re.compile(r'福利|特价|特惠|免费|free|公益|限时|体验|白嫖|award|活动|赠送|测试|test|试用', re.I)
RANK_EXCLUDED_FLAGS = frozenset({'promo', 'zero', 'default', 'low'})

# ---------------- 渠道分类与分组归一 ----------------
_CHANNEL_RULES = [
    ('逆向', re.compile(r'逆向|reverse|cursor|kiro|windsurf|augment|warp|antigravity|web2api|2api|\bcli\b', re.I)),
    ('号池', re.compile(r'号池|\bpool\b|拼车|共享号|cookie|session|team号|plus号|pro号', re.I)),
    ('AZ', re.compile(r'纯az|\baz\b|azure', re.I)),
    ('AWS', re.compile(r'\baws\b|bedrock', re.I)),
    ('GCP', re.compile(r'\bgcp\b|vertex', re.I)),
    ('官转', re.compile(r'官转|官方|官渠|official|直连|直出|正价|原价|enterprise|企业', re.I)),
    ('特价', PROMO_RX),
]


def normalize_group(group):
    """分组名聚合用规范化键（去空白并小写），保留展示原值在 group 列。"""
    return clean_text(group).lower()


def classify_channel(group, model=''):
    """依据分组名（辅以模型名渠道标签）归类渠道类型，无法明确归类时返回空字符串。"""
    g = clean_text(group)
    m = clean_text(model)
    for label, rx in _CHANNEL_RULES:
        if g and rx.search(g):
            return label
    # 若分组未明示，检查原始模型名里的方括号/前缀渠道标记
    if m:
        for label, rx in _CHANNEL_RULES[:6]:
            if rx.search(m):
                return label
    return ''


# ---------------- 域名与站名 ----------------
IP_RE = re.compile(r'^\d{1,3}(\.\d{1,3}){3}(:\d+)?$')
GEN_PREFIX = {'api', 'new', 'sub', 'vip', 'ai', 'www', 'cn', 'hk', 'gw', '2api', 'api2', 'api3', 'us', 'sg',
              'hk2', 'jp', 'tw', 'v2', 'v3', 'relay', 'llm', 'proxy', 'gw2', 'openai', 'claude', 'gemini',
              'grok', 'gpt', 'ai2', 'mirror', 'sub2api', 'sub2', 'code', 'cc', 'router', 'newapi', 'oneapi',
              'direct', 'cdn'}
SYSTEMS = ('New-API', 'Sub2API', 'New-API/One-API')  # 最后一个：有 /api/status 但价格不公开
_GENERIC = {
    'newapi', 'oneapi', 'sub2api', 'api', 'voapi', 'veloera', 'donehub', 'aiapi', 'openai', 'chatgpt',
    'loading...', 'loading', 'vite+react', 'reactapp', 'aiapigateway',
    'sub2apiaiapi gateway'.replace(' ', ''), 'newapiaiapi gateway'.replace(' ', ''),
    'oneapiaiapi gateway'.replace(' ', ''), 'sub2apigateway', 'newapigateway',
    'home', 'index', 'login', 'dashboard', '',
}
NON_RELAY_NAMES = {'微信服务器', 'wechatserver'}


def _norm_name_key(n):
    return re.sub(r'[\s\-_|｜·:：/]+', '', (n or '').lower())


def is_generic_name(n):
    return _norm_name_key(n) in _GENERIC


def is_non_relay_name(n):
    return _norm_name_key(n) in NON_RELAY_NAMES


_TITLE_SPLIT_RX = re.compile(r'\s*(?:[|｜—–]| - |：)\s*')


def clean_site_name(name, *, from_title=False, max_len=80):
    """清洗站名：去控制字符/换行、剥离联系方式、拦截通用占位名，必要时裁剪过长 SEO 标题。"""
    s = strip_contacts(name)
    if not s or is_generic_name(s) or is_non_relay_name(s):
        return ''
    if from_title and len(s) > 45:
        head = _TITLE_SPLIT_RX.split(s, 1)[0].strip()
        if 2 <= len(head) <= 45 and not is_generic_name(head):
            s = head
    if len(s) > max_len:
        s = s[:max_len].rstrip()
    return '' if (is_generic_name(s) or is_non_relay_name(s)) else s


TOPUP_RANGE = (0.3, 15)  # 合理的"元 / 1 美元额度"；超出多半是配置错误或单位不同，视为未公开


def valid_topup(v):
    v = num(v)
    return v if (v is not None and TOPUP_RANGE[0] <= v <= TOPUP_RANGE[1]) else None


def topup_map():
    """站点 → 充值价（元 / 1 美元额度），仅限站点公开、开启在线充值、且数值在合理区间的。"""
    out = {}
    for r in iter_csv(RELAYS):
        v = valid_topup(r.get('topup_cny_per_usd'))
        if v:
            out[r['domain']] = v
    return out


# ---------------- 限速与 TLS 校验 HTTP 助手 ----------------
class HostThrottle:
    """按主机限速，避免对同一目标短时间突发并发请求。"""

    def __init__(self, min_interval=0.5):
        self.min_interval = min_interval
        self._lock = threading.Lock()
        self._last = {}

    def wait(self, host):
        if self.min_interval <= 0:
            return
        with self._lock:
            now = time.monotonic()
            prev = self._last.get(host, 0.0)
            wait_s = prev + self.min_interval - now
            target = max(now, prev + self.min_interval)
            self._last[host] = target
        if wait_s > 0:
            time.sleep(wait_s)


_SSL_VERIFIED = ssl.create_default_context()
_SSL_UNVERIFIED = ssl.create_default_context()
_SSL_UNVERIFIED.check_hostname = False
_SSL_UNVERIFIED.verify_mode = ssl.CERT_NONE


def fetch_with_tls(url, *, headers=None, timeout=10, max_bytes=8_000_000,
                   allow_insecure_fallback=True, throttle=None):
    """优先校验证书；若证书校验失败且允许回退，记录 tls_ok=False 后重试，返回 (status, body, tls_ok, final_url)。"""
    host = (urlsplit(url).hostname or '').lower()
    if throttle is not None and host:
        throttle.wait(host)
    hdrs = {'User-Agent': HTTP_UA}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs)
    is_https = url.lower().startswith('https://')

    def _open(ctx):
        with urllib.request.urlopen(req, timeout=timeout, context=ctx if is_https else None) as r:
            return r.status, r.read(max_bytes), r.geturl()

    try:
        st, body, final_url = _open(_SSL_VERIFIED)
        return st, body, (True if is_https else None), final_url
    except urllib.error.URLError as e:
        if is_https and allow_insecure_fallback and isinstance(e.reason, ssl.SSLCertVerificationError):
            if throttle is not None and host:
                throttle.wait(host)
            st, body, final_url = _open(_SSL_UNVERIFIED)
            return st, body, False, final_url
        raise


_EXT = None
_EXT_PUB = None


def _ext():
    """含私有后缀（vercel.app、github.io 等托管平台视为后缀），离线，用内置后缀表。"""
    global _EXT
    if _EXT is None:
        import tldextract
        _EXT = tldextract.TLDExtract(suffix_list_urls=(), cache_dir=None, include_psl_private_domains=True)
    return _EXT


def _ext_pub():
    global _EXT_PUB
    if _EXT_PUB is None:
        import tldextract
        _EXT_PUB = tldextract.TLDExtract(suffix_list_urls=(), cache_dir=None)
    return _EXT_PUB


def on_paas(d):
    """是否托管在 vercel.app / github.io / workers.dev 这类公共平台的子域上。"""
    if IP_RE.match(d):
        return False
    r = _ext_pub()(d.split(':')[0])
    pub = getattr(r, 'top_domain_under_public_suffix', None) or r.registered_domain
    return bool(pub) and pub != registered(d)


def registered(d):
    """可注册域（eTLD+1）。IP 原样返回。"""
    if IP_RE.match(d):
        return d
    h = d.split(':')[0]
    r = _ext()(h)
    rd = getattr(r, 'top_domain_under_public_suffix', None) or r.registered_domain
    return rd or h


def base_host(d):
    """去掉 api./www./cn. 等通用前缀后的主机名，用于判断是否同一站。"""
    if IP_RE.match(d):
        return d
    h = d.split(':')[0]
    n_rd = len(registered(d).split('.'))
    labels = h.split('.')
    while len(labels) > n_rd and labels[0] in GEN_PREFIX:
        labels = labels[1:]
    return '.'.join(labels)


def brand(d):
    """品牌名：可注册域的第一段（openlux.ai / openlux.top -> openlux）。"""
    if IP_RE.match(d):
        return d
    return registered(d).split('.')[0]


# ---------------- DNS ----------------
WILDCARD_CACHE = os.path.join(SOURCES, 'wildcard-dns.json')


def _rand(n=10):
    import random
    import string
    return ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(n))


def resolves(host):
    import socket
    try:
        socket.getaddrinfo(host, 443, proto=socket.IPPROTO_TCP)
        return True
    except Exception:
        return False


def resolve_many(hosts, workers=256):
    """并发解析，返回能解析的集合。"""
    import concurrent.futures as cf
    hosts = list(hosts)
    ok = set()
    with cf.ThreadPoolExecutor(workers) as ex:
        for h, r in zip(hosts, ex.map(resolves, hosts)):
            if r:
                ok.add(h)
    return ok


def wildcard_map(hosts, recheck=False):
    """父域 → 是否泛解析（随机子域也能解析）。结果缓存在 data/raw/sources/wildcard-dns.json。"""
    import json
    cache = {}
    if os.path.exists(WILDCARD_CACHE) and not recheck:
        cache = json.load(open(WILDCARD_CACHE))
    todo = sorted(h for h in hosts if h not in cache)
    if todo:
        if resolves('zz%s.com' % _rand(16)):
            print('! DNS 解析器劫持了不存在的域名，跳过泛解析检测', file=sys.stderr)
            return cache
        print('泛解析检测', len(todo), '个主机…', file=sys.stderr, flush=True)
        probe = {h: 'zz%s.%s' % (_rand(), h) for h in todo}
        ok = resolve_many(probe.values(), workers=128)
        for h in todo:
            cache[h] = probe[h] in ok
        json.dump(cache, open(WILDCARD_CACHE, 'w'), indent=0, sort_keys=True)
    return cache
