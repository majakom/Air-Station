from pathlib import Path
from pydantic import BaseModel

class CertificatesData(BaseModel):
    ca_crt: Path = Path("")
    client_crt: Path = Path("")
    client_key: Path = Path("")
