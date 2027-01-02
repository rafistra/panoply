# alat bersama paket Champa: isi mughal/toolkit.py dengan folder sendiri, ditambah assemble.py
# jalankan dari akar repo: .venv/bin/python -X utf8 workshop/models/run.py workshop/models/champa/<skrip>.py
exec(compile(open('/home/claude/zirah/bengkel/mughal/toolkit.py').read().replace("bengkel/mughal/'","bengkel/champa/'"),'mughal/toolkit.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/assemble.py').read(),'assemble.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/carry_kit.py').read(),'carry_kit.py','exec'))
