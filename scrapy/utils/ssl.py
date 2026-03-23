from typing import Any, Optional
import OpenSSL._util as pyOpenSSLutil
import OpenSSL.SSL
import OpenSSL.version
from OpenSSL.crypto import X509Name
from scrapy.utils.python import to_unicode

def ffi_buf_to_string(buf: Any) -> str:
    pass

def x509name_to_string(x509name: X509Name) -> str:
    pass

def get_temp_key_info(ssl_object: Any) -> Optional[str]:
    pass

def get_openssl_version() -> str:
    pass