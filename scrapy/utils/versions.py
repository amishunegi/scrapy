import platform
import sys
from typing import List, Tuple
import cryptography
import cssselect
import lxml.etree
import parsel
import twisted
import w3lib
import scrapy
from scrapy.utils.ssl import get_openssl_version

def scrapy_components_versions() -> List[Tuple[str, str]]:
    pass