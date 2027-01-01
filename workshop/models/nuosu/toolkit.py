# alat bersama paket nuosu: isi mughal/toolkit.py dengan folder sendiri, ditambah assemble.py
# jalankan dari akar repo: .venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/nuosu/<skrip>.py
exec(compile(open('/home/claude/zirah/bengkel/mughal/toolkit.py').read().replace("bengkel/mughal/'","bengkel/nuosu/'"),'mughal/toolkit.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/assemble.py').read(),'assemble.py','exec'))
for f_ in("lamellar.py","garments.py"): exec(compile(open("/home/claude/zirah/bengkel/"+f_).read(),f_,"exec"))
