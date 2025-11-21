from http.client import HTTPResponse

def index(request):

def index(request):
    template = loader.get_template('index.html')
    bbs = Bb.objects.all()
    context = {'bbs': bbs}
    return  render(reqest, 'index.html', context)