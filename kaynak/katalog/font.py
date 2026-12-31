"""python3 font.py <kisa-ad> <latin.woff2> <latin-ext.woff2>: Latin + Türkçe harfleri ayırıp ornek/katalog/yazi/ içine koyar"""
import sys,subprocess,os
K='/home/claude/web-vitrudio-site/ornek/katalog/yazi/'; ad,l,x=sys.argv[1:4]
subprocess.check_call(['pyftsubset',l,'--unicodes=U+0020-007E,U+00A0-00FF,U+2013,U+2014,U+2018,U+2019,U+201C,U+201D,U+2022,U+2026,U+2190-2193,U+00D7,U+2212','--flavor=woff2','--layout-features=*',f'--output-file={K}{ad}.woff2'])
subprocess.check_call(['pyftsubset',x,'--unicodes=U+011E-011F,U+0130-0131,U+015E-015F,U+20BA','--flavor=woff2','--layout-features=*',f'--output-file={K}{ad}-tr.woff2'])
print([(f,os.path.getsize(K+f)//1024) for f in(ad+'.woff2',ad+'-tr.woff2')])
