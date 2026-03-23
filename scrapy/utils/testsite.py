from urllib.parse import urljoin
from twisted.web import resource, server, static, util

class SiteTest:

    def setUp(self):
        pass

    def tearDown(self):
        pass

    def url(self, path):
        pass

class NoMetaRefreshRedirect(util.Redirect):

    def render(self, request):
        pass

def test_site():
    pass
if __name__ == '__main__':
    from twisted.internet import reactor
    port = reactor.listenTCP(0, test_site(), interface='127.0.0.1')
    print(f'http://localhost:{port.getHost().port}/')
    reactor.run()