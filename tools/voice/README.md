# Regenerating the voice files

The included MP3s were made with the open-source Kokoro text-to-speech model.

1. Install Python 3.10 or newer, then run: `pip install kokoro-onnx soundfile` and install `ffmpeg`.
2. Download `kokoro-v1.0.onnx` and `voices-v1.0.bin` from https://github.com/thewh1teagle/kokoro-onnx/releases (model-files-v1.0) into this folder.
3. Edit the wording in `scripts.py`. Commas and periods add natural pauses.
4. Run `python build.py af_heart out/female-voice` (female) or `python build.py am_michael out/male-voice` (male).

Other voices to try: `af_bella`, `af_nicole`, `am_fenrir`, `bf_emma` (British), `bm_george` (British).
