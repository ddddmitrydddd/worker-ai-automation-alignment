from pathlib import Path
import subprocess,sys
p=Path(__file__).resolve().parents[1]; out=p/'results'; out.mkdir(exist_ok=True)
for name in ['18_supply','19_controls','19b_coverage','20_robustness','21_thresholds','22_mismatch','23_matching_audit','24_final_models','figures']:
 with (out/(name+'.txt')).open('w') as f: subprocess.run([sys.executable,str(p/'src'/(name+'.py'))],stdout=f,check=True)
