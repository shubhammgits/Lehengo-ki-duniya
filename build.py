import sys,pathlib
d=pathlib.Path(sys.argv[1])
s=(d/'src.html').read_text(encoding='utf-8')
s=s.replace('<script>/*GSAP*/</script>','<script>'+(d/'lib/gsap.min.js').read_text(encoding='utf-8')+'</script>')
s=s.replace('<script>/*ST*/</script>','<script>'+(d/'lib/ScrollTrigger.min.js').read_text(encoding='utf-8')+'</script>')
(d/'index.html').write_text(s,encoding='utf-8')
print(len(s))
