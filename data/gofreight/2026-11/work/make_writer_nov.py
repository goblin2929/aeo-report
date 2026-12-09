# Builds write_nov_report.py from the parts (pre + October CSS/chart template + November body).
W='/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/'
pre=open(W+'_writer_pre.py').read()
css=open(W+'_tpl_css.txt').read().replace('GoFreight AEO October 2026','GoFreight AEO November 2026')
body=open(W+'_writer_body.txt').read()
js=open(W+'_tpl_js.txt').read()
tail="""{genai_js}
</script>
</body>
</html>'''
for outdir in ['/Users/ekiriandra/seo-projects/novastacks/clients/gofreight/output/reports','/Users/ekiriandra/seo-projects/aeo-report']:
    open(outdir+'/gofreight_november_2026_report.html','w',encoding='utf-8').write(HTML)
print('WROTE gofreight_november_2026_report.html len',len(HTML))
"""
assert "'''" not in css+body+js
open(W+'write_nov_report.py','w').write(pre+"\nHTML = f'''"+css+body+js+tail)
print('ok')
