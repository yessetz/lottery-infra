"""Compare API output and committed cross-repository consumers byte for byte."""
from pathlib import Path
import hashlib
import subprocess
import tempfile

root=Path(__file__).resolve().parents[2]
api=root/'lottery-api'
web=root/'lottery-web'
analysis=root/'lottery-analysis'
subprocess.run(['make','-C',str(api),'build'],check=True)
for kind,filename,consumer in [('public','openapi-v1.json',web),('worker','worker-v1.json',analysis)]:
    actual=subprocess.check_output(['docker','run','--rm','lottery-api-test','python','-m','app.contracts',kind])
    assert actual==(api/'contracts'/filename).read_bytes(),f'API schema drift: {filename}'
    assert actual==(consumer/'contracts'/filename).read_bytes(),f'Consumer schema drift: {filename}'
    print(f'{filename}: {hashlib.sha256(actual).hexdigest()}')
with tempfile.TemporaryDirectory() as directory:
    generated=Path(directory)/'schema.ts'
    subprocess.run(['npm','exec','--','openapi-typescript','contracts/openapi-v1.json','-o',str(generated)],cwd=web,check=True)
    assert generated.read_bytes()==(web/'src/api/generated/schema.ts').read_bytes(),'Generated client drift'
print('All API and worker contracts match their consumers')
