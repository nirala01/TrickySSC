for s in $@; do for f in pg/$s/p??.png; do b=${f%.png}; [ -f ${b}h.tsv ] || { python3 -c "
import sys
from PIL import Image
Image.open(sys.argv[1]).convert('RGB').split()[0].save('/tmp/'+sys.argv[2]+'.png')" $f $s; OMP_THREAD_LIMIT=1 tesseract /tmp/$s.png ${b}h -l hin --psm 6 tsv 2>/dev/null; }; done; done
