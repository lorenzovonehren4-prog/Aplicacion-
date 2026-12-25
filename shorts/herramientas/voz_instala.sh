#!/bin/bash
# Instala la voz gratis (Qwen3-TTS, Apache-2.0) en /root/voz-qwen: unos 5 GB, 2 minutos. No hace nada si ya está.
# Con "diseno" baja también el modelo que inventa voces nuevas a partir de una descripción.
D=/root/voz-qwen; mkdir -p $D; export SSL_CERT_FILE=${SSL_CERT_FILE:-/root/.ccr/ca-bundle.crt} HF_HUB_DISABLE_XET=1
[ -f $D/q/.listo ] || { python3 -m venv --system-site-packages $D/q && $D/q/bin/pip install -q 'transformers==4.57.3' 'accelerate==1.12.0' qwen-tts faster-whisper num2words scipy soundfile && touch $D/q/.listo; }
baja(){ [ -f $D/$2/.listo ] || { $D/q/bin/python -c "from huggingface_hub import snapshot_download as d; d('Qwen/Qwen3-TTS-12Hz-1.7B-$1', local_dir='$D/$2')" && touch $D/$2/.listo; }; }
baja Base base; [ "$1" = diseno ] && baja VoiceDesign vd; ls $D
