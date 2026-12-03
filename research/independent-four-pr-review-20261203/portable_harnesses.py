from pathlib import Path
import shutil
R=Path(__file__).resolve().parent;D=R/'history/initial-harnesses';D.mkdir(parents=True,exist_ok=True)
for n in ['setup_linux.py','independent.py','rebase89.py','extra_checks.py','mcp_mutations.py']:
 p=R/n
 if not (D/n).exists():shutil.copyfile(p,D/n)
 s=(D/n).read_text().replace('from pathlib import Path','import os\nfrom pathlib import Path',1).replace("Path('/tmp/chuggie-four-pr-review-20261203')","Path(os.environ.get('CHUGGIE_REVIEW_ROOT','/tmp/chuggie-four-pr-review-20261203'))")
 if n=='extra_checks.py':
  s=s.replace("V='/tmp/recompute-review.U82tTHCi/venv/bin/python'","V=os.environ.get('CHUGGIE_PYTHON','python3')")
  s=s.replace("':/tmp/recompute-review.U82tTHCi/venv/bin:/home/msi/.foundry/bin:'", "':'+str(Path(shutil.which(V)).parent)+':'")
 p.write_text(s,encoding='utf-8',newline='\n')
