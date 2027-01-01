# alat bersama paket keretamesir: isi mughal/toolkit.py dengan folder sendiri, ditambah alat bersama zirah Timur Tengah
# jalankan dari akar repo: .venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/keretamesir/<skrip>.py
exec(compile(open('/home/claude/zirah/bengkel/mughal/toolkit.py').read().replace("bengkel/mughal/'","bengkel/keretamesir/'"),'mughal/toolkit.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/assemble.py').read(),'assemble.py','exec'))
for f_ in("lamellar.py","garments.py","ancient.py"): exec(compile(open("/home/claude/zirah/bengkel/"+f_).read(),f_,"exec"))
