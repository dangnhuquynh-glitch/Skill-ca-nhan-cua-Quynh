"""Chuẩn bị 1 file livestream nguồn: tách tiếng, dựng bảng đồng bộ tiếng–hình, cao độ giọng, chép lời.
Dùng: python3 prep_source.py KEY /duong/dan/file.mp4 [--no-asr]
Tạo ra (trong /home/claude/v/):
  audio/KEY.wav      16 kHz mono (giải mã liên tục, dùng cho nhận dạng giọng + cao độ)
  audio/KEYraw.wav   48 kHz mono (giải mã liên tục, dùng để trộn tiếng clip)
  KEY_map.npy        bảng [giờ tiếng liên tục -> giờ hình] từ pts gói tiếng (chống lệch)
  KEY_f0.npy         cao độ giọng (20 điểm/giây) để đoán ai nói
  tr/KEY_small.jsonl chép lời faster-whisper small, có mốc từng chữ
In ra các chỗ mất tiếng (gap) để biết từ đâu tiếng bắt đầu trôi.
"""
import sys, json, subprocess, numpy as np, os
K, SRC = sys.argv[1], sys.argv[2]
V = '/home/claude/v'; os.makedirs(f'{V}/audio', exist_ok=True); os.makedirs(f'{V}/tr', exist_ok=True)

# 1) tách tiếng (ffmpeg giải mã liên tục: các chỗ hụt tiếng bị "dồn" lại)
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-vn','-ac','1','-ar','16000',f'{V}/audio/{K}.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-vn','-ac','1','-ar','48000',f'{V}/audio/{K}raw.wav'],check=True)

# 2) bảng đồng bộ từ pts từng gói tiếng
sr = int(subprocess.run(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=sample_rate',
        '-of','csv=p=0',SRC],capture_output=True,text=True).stdout.strip())
out = subprocess.run(['ffprobe','-v','error','-select_streams','a:0','-show_entries','packet=pts_time,duration_time',
        '-of','csv=p=0',SRC],capture_output=True,text=True).stdout.split()
pts = []; dur = []
for line in out:
    p = line.split(',')
    if p[0] in ('', 'N/A'): continue
    pts.append(float(p[0])); dur.append(float(p[1]) if len(p) > 1 and p[1] not in ('', 'N/A') else 1024/sr)
pts = np.maximum.accumulate(np.array(pts)); dur = np.array(dur)
fs = 1024  # số mẫu mỗi gói AAC; codec khác thì đổi (mp3: 1152)
collapsed = np.arange(len(pts)) * fs / sr  # giờ tiếng sau khi giải mã liên tục
dur = np.full(len(pts), fs / sr)
gaps = np.where(np.diff(pts) - dur[:-1] > 0.05)[0]
for g in gaps: print(f'MẤT TIẾNG tại {pts[g]:.2f}s (≈{int(pts[g]//60)}:{pts[g]%60:04.1f}), dài {pts[g+1]-pts[g]-dur[g]:.3f}s')
keep = np.unique(np.concatenate([np.arange(0, len(pts), 20), gaps, gaps + 1, [len(pts) - 1]]))
np.save(f'{V}/{K}_map.npy', np.vstack([collapsed[keep], pts[keep]]))
print('offset đầu', round(pts[0]-collapsed[0], 3), '| offset cuối', round(pts[-1]-collapsed[-1], 3))

# 3) cao độ giọng
subprocess.run(['python3','/home/claude/f0.py',K],check=True)

# 4) chép lời small
if '--no-asr' not in sys.argv:
    from faster_whisper import WhisperModel
    m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=2)
    segs, _ = m.transcribe(f'{V}/audio/{K}.wav', language='vi', beam_size=2, word_timestamps=True, vad_filter=True)
    with open(f'{V}/tr/{K}_small.jsonl','w') as f:
        for s in segs:
            f.write(json.dumps(dict(s=round(s.start,2), e=round(s.end,2), t=s.text,
                    w=[[round(w.start,2), round(w.end,2), w.word] for w in s.words]), ensure_ascii=False) + '\n')
    print('chép lời xong')
