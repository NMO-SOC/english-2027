# Serves the project folder from disk to Playwright pages under a fake github.io host (so the site runs in its live, read-only mode)
import mimetypes,os,urllib.parse
ROOT=r"C:\Users\NMO\Claude\Projects\2027 Term Planner"
HOST="plans.github.io"
def attach(ctx):
    def h(route):
        u=urllib.parse.urlparse(route.request.url); p=urllib.parse.unquote(u.path)
        f=os.path.join(ROOT,*p.strip("/").split("/")) if p!="/" else os.path.join(ROOT,"index.html")
        if os.path.isfile(f):
            route.fulfill(status=200,body=open(f,"rb").read(),content_type=(mimetypes.guess_type(f)[0] or "application/octet-stream")+("; charset=utf-8" if f.endswith((".html",".js",".css")) else ""))
        else: route.fulfill(status=404,body="")
    ctx.route(f"https://{HOST}/**",h)
