"""CLI ve notebook için aynı doğrulanmış CPU tahmin yolu."""
from pathlib import Path
import hashlib
import json
import math
import torch
from .model import Encoder, KGGraphSAGE

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CHECKPOINT = ROOT / 'artifacts/residual_epoch4.pt'


def verify_metadata(root=ROOT):
    root = Path(root)
    manifest = json.loads((root / 'metadata/model_manifest.json').read_text(encoding='utf-8'))
    for name, expected in manifest['metadata_sha256'].items():
        path = root / 'metadata' / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f'Metadata doğrulaması başarısız: {name}. Dosya manifestle eşleşmiyor; kontrol atlanmadı.')
    return manifest


def validate_patient(raw, encoder):
    if not isinstance(raw, dict):
        raise ValueError('Hasta girdisi bir JSON nesnesi olmalı.')
    age = raw.get('age')
    if isinstance(age, bool) or not isinstance(age, (int, float)) or not math.isfinite(age) or not 0 <= age <= 120:
        raise ValueError('age, 0–120 aralığında sonlu bir sayı olmalı.')
    if raw.get('sex') not in ['M', 'F']:
        raise ValueError('sex alanı M veya F olmalı.')
    tokens = raw.get('tokens')
    if not isinstance(tokens, list) or not tokens or any(not isinstance(t, str) or t not in encoder.tid for t in tokens):
        raise ValueError('tokens, metadata içinde tanımlı DDXPlus tokenlarından oluşan boş olmayan bir liste olmalı.')
    # Gerçek tanı dahil başka hiçbir alan model girdisine geçirilmez.
    return {'age': age, 'sex': raw['sex'], 'tokens': list(tokens)}


def prepare_patient(input_path, root=ROOT):
    verify_metadata(root)
    encoder = Encoder(Path(root) / 'metadata')
    raw = json.loads(Path(input_path).read_text(encoding='utf-8-sig'))
    patient = validate_patient(raw, encoder)
    return patient, encoder, encoder.graph(patient)


def predict_patient(input_path, checkpoint=DEFAULT_CHECKPOINT, root=ROOT):
    checkpoint = Path(checkpoint)
    if not checkpoint.is_file():
        raise FileNotFoundError(f'Model ağırlıkları bulunamadı: {checkpoint}. residual_epoch4.pt dosyasını artifacts/ klasörüne yerleştirin; arşiv olarak açmayın.')
    manifest = verify_metadata(root)
    if hashlib.sha256(checkpoint.read_bytes()).hexdigest() != manifest['checkpoint_sha256']:
        raise ValueError('Checkpoint SHA256 doğrulaması başarısız. Beklenen model dosyasıyla eşleşmiyor; kontrol atlanmadı.')
    patient, encoder, graph = prepare_patient(input_path, root)
    torch.set_num_threads(4)
    model = KGGraphSAGE(encoder, graph.edge_types)
    ck = torch.load(checkpoint, map_location='cpu', weights_only=True)
    for field, expected in [('classes', encoder.classes), ('evidence_codes', encoder.codes), ('value_tokens', encoder.tokens)]:
        if ck.get(field) != expected:
            raise ValueError(f'Checkpoint sıralama kontrolü başarısız: {field}.')
    model.load_state_dict(ck['model_state'])
    model.eval()
    with torch.inference_mode():
        logits = model(graph)[0]
        scores = logits.softmax(0)  # Önce tüm 49 sınıf; ilk 5 yeniden normalize edilmez.
        indices = logits.topk(5).indices
        values = scores[indices]
    return {'epoch': ck['epoch'], 'top5': [
        {'disease': encoder.classes[i], 'score': v}
        for i, v in zip(indices.tolist(), values.tolist())
    ], 'note': 'Uncalibrated model scores; synthetic-data research model.'}
