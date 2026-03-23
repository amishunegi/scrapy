from typing import Any
from twisted.internet import defer
from twisted.internet.base import ThreadedResolver
from twisted.internet.interfaces import IHostnameResolver, IHostResolution, IResolutionReceiver, IResolverSimple
from zope.interface.declarations import implementer, provider
from scrapy.utils.datatypes import LocalCache
dnscache: LocalCache[str, Any] = LocalCache(10000)

@implementer(IResolverSimple)
class CachingThreadedResolver(ThreadedResolver):
    """
    Default caching resolver. IPv4 only, supports setting a timeout value for DNS requests.
    """

    def __init__(self, reactor, cache_size, timeout):
        super().__init__(reactor)
        dnscache.limit = cache_size
        self.timeout = timeout

    @classmethod
    def from_crawler(cls, crawler, reactor):
        pass

    def install_on_reactor(self):
        pass

    def getHostByName(self, name: str, timeout=None):
        pass

    def _cache_result(self, result, name):
        pass

@implementer(IHostResolution)
class HostResolution:

    def __init__(self, name):
        self.name = name

    def cancel(self):
        pass

@provider(IResolutionReceiver)
class _CachingResolutionReceiver:

    def __init__(self, resolutionReceiver, hostName):
        self.resolutionReceiver = resolutionReceiver
        self.hostName = hostName
        self.addresses = []

    def resolutionBegan(self, resolution):
        pass

    def addressResolved(self, address):
        pass

    def resolutionComplete(self):
        pass

@implementer(IHostnameResolver)
class CachingHostnameResolver:
    """
    Experimental caching resolver. Resolves IPv4 and IPv6 addresses,
    does not support setting a timeout value for DNS requests.
    """

    def __init__(self, reactor, cache_size):
        self.reactor = reactor
        self.original_resolver = reactor.nameResolver
        dnscache.limit = cache_size

    @classmethod
    def from_crawler(cls, crawler, reactor):
        pass

    def install_on_reactor(self):
        pass

    def resolveHostName(self, resolutionReceiver, hostName: str, portNumber=0, addressTypes=None, transportSemantics='TCP'):
        pass