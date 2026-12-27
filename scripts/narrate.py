"""Prepare a fresh project using local Kokoro and Whisper models or a recorded voice."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.io.wavfile import write
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('project',type=Path)
    parser.add_argument('--kokoro',type=Path,help='Directory containing the ONNX model and voice bank')
    parser.add_argument('--whisper',required=True,type=Path,help='Local faster-whisper model directory')
    args=parser.parse_args();p=args.project
    wav=p/'voice.wav'
    if args.kokoro:
        if wav.exists():raise FileExistsError('Keep the existing recording or select a fresh project.')
        from kokoro_onnx import Kokoro
        k=Kokoro(str(args.kokoro/'kokoro-v1.0.onnx'),str(args.kokoro/'voices-v1.0.bin'))
        script=json.loads((p/'script.json').read_text(encoding='utf-8'))
        voice=script['narrator'];parts=[np.zeros(4800)]
        for row in script['lines']:
            y,sr=k.create(row['text'],voice=voice['voice'],speed=voice.get('speed',1),lang='en-gb' if voice['voice'].startswith('b') else 'en-us')
            parts.extend([y,np.zeros(round(sr*row.get('gap',.25)))])
        write(wav,sr,np.concatenate(parts).astype('f'))
    from faster_whisper import WhisperModel
    engine=WhisperModel(str(args.whisper),device='cpu',compute_type='int8',local_files_only=True)
    lines,info=engine.transcribe(str(wav),language='en',word_timestamps=True)
    words=[dict(w=w.word.strip(),s=round(w.start,3),e=round(w.end,3)) for line in lines for w in line.words]
    if not words:raise ValueError('No aligned speech found.')
    (p/'words.json').write_text(json.dumps(words,indent=2))
    cues=[];chunk=[]
    for i,word in enumerate(words):
        chunk.append(word)
        if i==len(words)-1 or word['w'][-1] in '.,?!' or len(chunk)==3:
            start=max(cues[-1][1] if cues else 0,round(chunk[0]['s']*30))
            stop=max(start+1,round(min(word['e']+.1,words[i+1]['s'] if i<len(words)-1 else info.duration)*30))
            cues.append([start,stop,' '.join(w['w'] for w in chunk)])
            chunk=[]
    if not (p/'edit.json').exists():
        (p/'edit.json').write_text(json.dumps(dict(captions=cues,chords=[[i, [73.42,58.27,65.41,55][i//3%4],2.2] for i in range(0,int(info.duration)+1,3)]),indent=2))
    print('Minimum frames',int(np.ceil(info.duration*30)),'Words',len(words))
if __name__=='__main__':main()
