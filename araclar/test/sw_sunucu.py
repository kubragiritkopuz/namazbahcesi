import http.server,sys,functools
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control','max-age=0, must-revalidate')  # GitHub Pages'in 10 dk sonrasını taklit eder
        super().end_headers()
    def log_message(self,f,*a): sys.stderr.write('"GET %s" %s\n'%(self.path,a[1] if len(a)>1 else ''))
d,port=sys.argv[1],int(sys.argv[2])
http.server.ThreadingHTTPServer(('',port),functools.partial(H,directory=d)).serve_forever()
