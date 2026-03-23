import re
import time
from http.cookiejar import CookieJar as _CookieJar
from http.cookiejar import DefaultCookiePolicy
from scrapy.utils.httpobj import urlparse_cached
from scrapy.utils.python import to_unicode
IPV4_RE = re.compile('\\.\\d+$', re.ASCII)

class CookieJar:

    def __init__(self, policy=None, check_expired_frequency=10000):
        self.policy = policy or DefaultCookiePolicy()
        self.jar = _CookieJar(self.policy)
        self.jar._cookies_lock = _DummyLock()
        self.check_expired_frequency = check_expired_frequency
        self.processed = 0

    def extract_cookies(self, response, request):
        pass

    def add_cookie_header(self, request):
        pass

    @property
    def _cookies(self):
        pass

    def clear_session_cookies(self, *args, **kwargs):
        pass

    def clear(self, domain=None, path=None, name=None):
        pass

    def __iter__(self):
        return iter(self.jar)

    def __len__(self):
        return len(self.jar)

    def set_policy(self, pol):
        pass

    def make_cookies(self, response, request):
        pass

    def set_cookie(self, cookie):
        pass

    def set_cookie_if_ok(self, cookie, request):
        pass

def potential_domain_matches(domain):
    """Potential domain matches for a cookie

    >>> potential_domain_matches('www.example.com')
    ['www.example.com', 'example.com', '.www.example.com', '.example.com']

    """
    pass

class _DummyLock:

    def acquire(self):
        pass

    def release(self):
        pass

class WrappedRequest:
    """Wraps a scrapy Request class with methods defined by urllib2.Request class to interact with CookieJar class

    see http://docs.python.org/library/urllib2.html#urllib2.Request
    """

    def __init__(self, request):
        self.request = request

    def get_full_url(self):
        pass

    def get_host(self):
        pass

    def get_type(self):
        pass

    def is_unverifiable(self):
        """Unverifiable should indicate whether the request is unverifiable, as defined by RFC 2965.

        It defaults to False. An unverifiable request is one whose URL the user did not have the
        option to approve. For example, if the request is for an image in an
        HTML document, and the user had no option to approve the automatic
        fetching of the image, this should be true.
        """
        pass

    @property
    def full_url(self):
        pass

    @property
    def host(self):
        pass

    @property
    def type(self):
        pass

    @property
    def unverifiable(self):
        pass

    @property
    def origin_req_host(self):
        pass

    def has_header(self, name):
        pass

    def get_header(self, name, default=None):
        pass

    def header_items(self):
        pass

    def add_unredirected_header(self, name, value):
        pass

class WrappedResponse:

    def __init__(self, response):
        self.response = response

    def info(self):
        pass

    def get_all(self, name, default=None):
        pass