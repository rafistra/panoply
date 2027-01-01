# alat bersama paket nanban: isi japan/toolkit.py dengan folder sendiri
# jalankan dari akar repo: .venv/bin/python -X utf8 workshop/models/run.py workshop/models/nanban/<skrip>.py
ID='nanban'
for _f in('toolkit','helmet','clothing','mask'): exec(compile(open('/home/claude/zirah/bengkel/japan/'+_f+'.py').read(),'japan/'+_f+'.py','exec'))
