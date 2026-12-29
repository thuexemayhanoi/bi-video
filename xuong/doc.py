"""Đọc lời cho một hay nhiều tập bằng giọng Bi đã khóa.
    VIENEU_DIR=<thư mục có vieneu_tts.py> ~/.vieneu-tts/venv/bin/python xuong/doc.py <thư mục tạm của tập> [...]
Mỗi thư mục có loi.txt (mỗi đoạn cách nhau dòng trống là một cụm). Ra giong.flac, giong.json. Cụm nào đã đọc và không đổi chữ thì dùng lại."""
import sys, json, hashlib, pathlib, importlib.util, tempfile, time
G = pathlib.Path(__file__).resolve().parent.parent; s = importlib.util.spec_from_file_location('dg', G / 'cong-cu/doc-giong-mc.py'); dg = importlib.util.module_from_spec(s); s.loader.exec_module(dg); np, sf, vt, tp, SR = dg.np, dg.sf, dg.vt, dg.tp, dg.SR
may = vt.Engine(dg.N['precision']); lex = tp.Lexicon.load(None); giong = dg.pha_giong(may.tts); mau = may.speaker_embedding(sf.read(dg.BI / 'mau-goc-mc.flac', dtype='float32')[0]); asr = vt.make_asr(type('A', (), dict(asr=True, asr_model=None, threads=0))); khoa = hashlib.md5(json.dumps(dg.C, sort_keys=True).encode()).hexdigest()[:8]
seed_goc = list(dg.N['seed'])
for d in map(pathlib.Path, sys.argv[1:]):
    # Keep approved voice/QA thresholds; try extra seeds only for new social episodes.
    tap = json.loads((d / 'phim.json').read_text('utf8')).get('tap', 0) if (d / 'phim.json').exists() else 0
    dg.N['seed'] = seed_goc + [11, 23, 47, 61, 73, 89, 101, 113] if 901 <= int(tap) <= 920 else seed_goc
    # A retry of the held episodes gets more candidates, not weaker QA.
    if int(tap) in (905, 906, 912):
        dg.N['seed'] += [127, 139, 151, 163, 179, 191, 211, 223, 239, 251, 263, 277, 293, 307, 317, 331, 347, 359, 373, 389, 401, 419, 431, 443]
    social = 921 <= int(tap) <= 930
    if social:
        # First accepted take wins. Only try additional candidates after all original seeds fail.
        dg.N['seed'] = seed_goc + [11,23,47,61,73,89,101,113,127,139,151,163,179,191,211,223,239,251,263,277,293,307,317,331,347,359,373,389,401,419,431,443]
    t0 = time.time(); kho = d / 'cum'; kho.mkdir(exist_ok=True); phan, moc, t = [], [], 0.; L = [q.strip() for q in (d / 'loi.txt').read_text('utf8').split('\n\n') if q.strip()]
    for i, chu in enumerate(L):
        h = hashlib.md5((khoa + chu).encode()).hexdigest()[:14]; f = kho / f'{h}.npy'
        if f.exists() and (not social or (f.with_suffix('.json').exists() and json.loads(f.with_suffix('.json').read_text())['dat'])): x = np.load(f); kq = json.loads((kho / f'{h}.json').read_text('utf8'))
        else:
            x, kq = dg.doc_cau(may, giong, mau, asr, lex, tp.to_spoken(chu, lex))
            # The long-form candidate search did not resolve this one sentence in 905.
            # Keep its words and group count, try a natural phrase boundary and test
            # the concatenated audio against the *same* locked voice/ASR criteria.
            if int(tap) == 905 and chu == 'Mít kê ghế lên, úp chiếc mũ len che kín dòng chữ.' and not kq['dat']:
                for parts in (('Mít kê ghế lên,', 'úp chiếc mũ len che kín dòng chữ.'), ('Mít kê ghế lên, úp chiếc mũ len', 'che kín dòng chữ.')):
                    clips = [dg.doc_cau(may, giong, mau, asr, lex, tp.to_spoken(part, lex)) for part in parts]
                    if not all(k['dat'] for _, k in clips):
                        continue
                    joined = np.concatenate([clips[0][0], np.zeros(int(.10 * SR), np.float32), clips[1][0]])
                    f0 = dg.cao_do(joined)
                    lech = abs(12 * np.log2(f0 / dg.CH['f0_hz'])) if f0 else 99
                    giong_mau = float(mau @ may.speaker_embedding(joined))
                    sai = dg.aq.cer(may.norm(tp.to_spoken(chu, lex)), may.norm(tp.to_spoken(asr.transcribe(joined, SR), lex)))
                    if lech <= dg.CH['lech_f0_toi_da_nua_cung'] and giong_mau >= dg.CH['giong_mau_toi_thieu'] and sai <= dg.CH['sai_loi_toi_da']:
                        x, kq = joined, dict(seed=[k['seed'] for _, k in clips], f0=round(f0), giong_mau=round(giong_mau, 2), sai_loi=round(sai, 2), dat=True, phrase_join=True, phrase_qa=[k for _, k in clips])
                        break
            # Final narrowly scoped retry: punctuation/prosody only; words remain unchanged.
            # Keep the original text and require the same exact reference ASR/speaker/pitch gates.
            if int(tap) == 905 and chu == 'Mít kê ghế lên, úp chiếc mũ len che kín dòng chữ.' and not kq['dat']:
                temperature0 = dg.N['temperature']; seeds0 = dg.N['seed']
                try:
                    dg.N['seed'] = seed_goc + [449, 457, 463, 479, 487, 499, 503, 509, 521, 523, 541, 547, 557, 563, 569, 571]
                    variants = (chu, 'Mít kê ghế lên. Úp chiếc mũ len che kín dòng chữ.', 'Mít kê ghế lên; úp chiếc mũ len che kín dòng chữ.')
                    for temperature in (max(.1, temperature0 * .8), min(1.0, temperature0 * 1.15), temperature0):
                        dg.N['temperature'] = temperature
                        for variant in variants:
                            candidate, result = dg.doc_cau(may, giong, mau, asr, lex, tp.to_spoken(variant, lex))
                            f0 = dg.cao_do(candidate)
                            lech = abs(12 * np.log2(f0 / dg.CH['f0_hz'])) if f0 else 99
                            giong_mau = float(mau @ may.speaker_embedding(candidate))
                            sai = dg.aq.cer(may.norm(tp.to_spoken(chu, lex)), may.norm(tp.to_spoken(asr.transcribe(candidate, SR), lex)))
                            if lech <= dg.CH['lech_f0_toi_da_nua_cung'] and giong_mau >= dg.CH['giong_mau_toi_thieu'] and sai <= dg.CH['sai_loi_toi_da']:
                                x, kq = candidate, dict(seed=result['seed'], f0=round(f0), giong_mau=round(giong_mau, 2), sai_loi=round(sai, 2), dat=True, prosody_retry=True, temperature=temperature)
                                break
                        if kq['dat']: break
                finally:
                    dg.N['temperature'] = temperature0
                    dg.N['seed'] = seeds0
            if social and not kq['dat']:
                # Same script, blend, temperature, speed and thresholds. Never accept an unchecked fallback.
                old_seeds = dg.N['seed']
                try:
                    for start in (451, 499, 547):
                        dg.N['seed'] = list(range(start,start+48,2))
                        take, info = dg.doc_cau(may, giong, mau, asr, lex, tp.to_spoken(chu, lex))
                        if info['dat']:
                            x, kq = take, dict(info, social_retry=True)
                            break
                finally:
                    dg.N['seed'] = old_seeds
            # Narrow 926/930 repair: exact words, locked speaker, unchanged acceptance tests.
            if int(tap) in (926, 930) and not kq['dat'] and any(kw in chu for kw in ('Đến vũng bùn, Bi nghĩ ra cách', 'Phao nhúc nhích. Bi nín thở', 'Bi nhấc chai mồi lên rồi thả lại.')):
                temp0, seeds0 = dg.N['temperature'], dg.N['seed']
                try:
                    dg.N['seed'] = list(range(601, 641, 2))
                    variants = (chu, chu.replace('Phao nhúc nhích. Bi nín thở, chờ ông ra hiệu. Bỗng', 'Phao nhúc nhích; Bi nín thở chờ ông ra hiệu. Bỗng'), chu.replace('Đến vũng bùn,', 'Đến vũng bùn.'), chu.replace('Bi nhấc chai mồi lên rồi thả lại. Chai thứ hai', 'Bi nhấc chai mồi lên, rồi thả lại. Chai thứ hai'))
                    for temperature in (max(.1, temp0 * .85), min(1.0, temp0 * 1.12)):
                        dg.N['temperature'] = temperature
                        for variant in dict.fromkeys(variants):
                            candidate, info = dg.doc_cau(may, giong, mau, asr, lex, tp.to_spoken(variant, lex))
                            f0 = dg.cao_do(candidate)
                            lech = abs(12 * np.log2(f0 / dg.CH['f0_hz'])) if f0 else 99
                            similarity = float(mau @ may.speaker_embedding(candidate))
                            error = dg.aq.cer(may.norm(tp.to_spoken(chu, lex)), may.norm(tp.to_spoken(asr.transcribe(candidate, SR), lex)))
                            if lech <= dg.CH['lech_f0_toi_da_nua_cung'] and similarity >= dg.CH['giong_mau_toi_thieu'] and error <= dg.CH['sai_loi_toi_da']:
                                x, kq = candidate, dict(seed=info['seed'], f0=round(f0), giong_mau=round(similarity, 2), sai_loi=round(error, 2), dat=True, prosody_retry=True, temperature=temperature)
                                break
                        if kq['dat']: break
                    if not kq['dat']:
                        # Rejoin natural sentence boundaries and test both constituent clips and the full take.
                        import re
                        parts = [p.strip() for p in re.split(r'(?<=[.!?])\s+', chu) if p.strip()]
                        if len(parts) >= 2:
                            for split in range(1, len(parts)):
                                chunks = (' '.join(parts[:split]), ' '.join(parts[split:]))
                                clips = [dg.doc_cau(may, giong, mau, asr, lex, tp.to_spoken(part, lex)) for part in chunks]
                                if not all(info['dat'] for _, info in clips): continue
                                candidate = np.concatenate([clips[0][0], np.zeros(int(.10 * SR), np.float32), clips[1][0]])
                                f0 = dg.cao_do(candidate)
                                lech = abs(12 * np.log2(f0 / dg.CH['f0_hz'])) if f0 else 99
                                similarity = float(mau @ may.speaker_embedding(candidate))
                                error = dg.aq.cer(may.norm(tp.to_spoken(chu, lex)), may.norm(tp.to_spoken(asr.transcribe(candidate, SR), lex)))
                                if lech <= dg.CH['lech_f0_toi_da_nua_cung'] and similarity >= dg.CH['giong_mau_toi_thieu'] and error <= dg.CH['sai_loi_toi_da']:
                                    x, kq = candidate, dict(seed=[info['seed'] for _, info in clips], f0=round(f0), giong_mau=round(similarity, 2), sai_loi=round(error, 2), dat=True, phrase_join=True, phrase_qa=[info for _, info in clips])
                                    break
                finally:
                    dg.N['temperature'], dg.N['seed'] = temp0, seeds0
            np.save(f, x)
            (kho / f'{h}.json').write_text(json.dumps(kq), 'utf8')
        if phan: phan.append(np.zeros(int(.3 * SR), np.float32)); t += .3
        moc.append(dict(bat_dau=round(t, 3), ket_thuc=round(t + len(x) / SR, 3), chu=chu, **kq)); phan.append(x); t += len(x) / SR
        if not kq['dat']: print('  nghe lại:', chu[:60], kq, flush=True)
    with tempfile.TemporaryDirectory() as tam: dg.lam_am(np.concatenate(phan), str(d / 'giong.wav'), tam)
    y, _ = sf.read(d / 'giong.wav'); sf.write(d / 'giong.flac', y, SR, subtype='PCM_16'); (d / 'giong.wav').unlink(); (d / 'giong.json').write_text(json.dumps(moc, ensure_ascii=False, indent=1), 'utf8')
    print(f"{d.name}: {t:.1f} giây lời, {sum(m['dat'] for m in moc)}/{len(moc)} cụm đạt, đọc mất {time.time() - t0:.0f} giây", flush=True)
