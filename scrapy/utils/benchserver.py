import random
from urllib.parse import urlencode
from twisted.web.resource import Resource
from twisted.web.server import Site

class Root(Resource):
    isLeaf = True

    def getChild(self, name, request):
        pass

    def render(self, request):
        pass

def _getarg(request, name, default=None, type=str):
    pass
if __name__ == '__main__':
    from twisted.internet import reactor
    root = Root()
    factory = Site(root)
    httpPort = reactor.listenTCP(8998, Site(root))

    def _print_listening():
        pass
    reactor.callWhenRunning(_print_listening)
    reactor.run()