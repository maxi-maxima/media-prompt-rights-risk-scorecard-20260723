import json, subprocess, sys, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
class CliTest(unittest.TestCase):
    def run_cli(self,*args):
        return subprocess.run([sys.executable,'-m','media_prompt_rights_risk_scorecard_20260723',*args],cwd=ROOT,text=True,capture_output=True,check=True).stdout

    def test_score(self):
        data=json.loads(self.run_cli('examples/prompt.txt')); self.assertGreaterEqual(data['risk_score'],40)
