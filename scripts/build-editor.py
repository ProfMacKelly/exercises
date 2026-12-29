from pathlib import Path
import base64,re
root=Path(__file__).resolve().parents[1]
shell=(root/'z_editor.html').read_text(encoding='utf-8')
logo=base64.b64encode((root/'scale-dark-books.png').read_bytes()).decode('ascii')
shell=shell.replace('src="scale-dark-books.png"', 'src="data:image/png;base64,'+logo+'"')
shell=re.sub(r'<script defer src="[^"]+"></script>','',shell)
css='\n'.join((root/'assets'/name).read_text(encoding='utf-8') for name in ['fonts.css','styles.css','editor.css','theme.css','juris-tokens.css','juris-navigation.css','juris-pilot.css'])
shell=re.sub(r'<link rel="stylesheet" href="[^"]+">','',shell)
shell=shell.replace('</head>','<style>'+css+'</style></head>')
js='\n'.join((root/'assets'/name).read_text(encoding='utf-8') for name in ['tree.js','model.js','markdown.js','export-template.js','export.js','editor.js'])
js=re.sub(r'</script',lambda m:'<\\/script',js,flags=re.IGNORECASE)
shell=shell.replace('</body>','<script>'+js+'</script></body>')
(root/'exercise-editor.html').write_text(shell,encoding='utf-8',newline='\n')

