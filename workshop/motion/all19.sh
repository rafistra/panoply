cd /home/claude/zirah; python3 gerak/pack_all.py; cd gerak
(for z in templar hospitaller1250 sersan; do ZIR=$z python3 clip_z.py; done >/tmp/a1 2>&1) & (for z in hospitaller teutonik; do ZIR=$z python3 clip_z.py; done >/tmp/a2 2>&1) & wait; grep -h Error /tmp/a1 /tmp/a2
python3 export_model.py; cd /tmp/mo; node condense.mjs ${1:-.6} $2
