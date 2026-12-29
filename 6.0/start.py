"""Start Studio and the player on loopback only."""
import os,sys,threading,webbrowser,time,urllib.request,subprocess
from pathlib import Path
home=Path(__file__).resolve().parent
os.chdir(home)
if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(errors='replace')
if sys.version_info<(3,10):raise SystemExit('Python 3.10+ required')
if not (home/'Nebula-V6.0.html').exists():
 if (home/'build.py').exists():subprocess.run([sys.executable,'build.py'],check=True)
 else:raise SystemExit('Keep Nebula-V6.0.html in this folder.')
sys.path.insert(0,str(home/'backend'))
import server
httpd=server.ThreadingHTTPServer(('127.0.0.1',server.PORT),server.Handler)
server.init()
url='http://127.0.0.1:'+str(server.PORT)+'/'
print('NEBULA 6.0   |   Local Studio\n\nStudio   '+url+'\nPlayer   '+url+'app\n\nCtrl+C to quit',flush=True)
if '--no-browser' not in sys.argv:threading.Timer(.5,lambda:webbrowser.open(url)).start()
try:httpd.serve_forever()
except KeyboardInterrupt:pass
finally:httpd.server_close()
