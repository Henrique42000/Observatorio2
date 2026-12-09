import fs from 'fs';
import path from 'path';

const UA =
  'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36';

export interface TranscriptCue {
  idx: number;
  startSec: number;
  endSec: number;
  timeLabel: string;
  text: string;
}

export interface ParsedTranscript {
  format: 'vtt' | 'txt';
  cues: TranscriptCue[];
  durationSec: number | null;
  wordCount: number;
  rawText: string;
}

function round(v: number, d = 3): number {
  const p = 10 ** d;
  return Math.round((v || 0) * p) / p;
}

function stripAccents(s: string): string {
  return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
}

export function normText(s: string): string {
  return stripAccents(String(s || '').toLowerCase())
    .replace(/[\uFE0F\u200D]/g, '')
    .replace(/https?:\/\/\S+/g, ' ')
    .replace(/@[\w.-]+/g, ' ')
    .replace(/[^\p{L}\p{N}\s]/gu, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

export function tokenize(s: string): string[] {
  const n = normText(s);
  return n ? n.split(' ').filter((t) => t.length > 0) : [];
}

export function isPureAffective(text: string): boolean {
  const cleaned = String(text || '')
    .replace(/[\uFE0F\u200D]/g, '')
    .replace(/[\p{Extended_Pictographic}\p{Emoji_Presentation}\p{Symbol}\p{Punctuation}\s]/gu, '')
    .replace(/<3/g, '')
    .toLowerCase();
  if (cleaned.length === 0) return true;
  if (/^(k+|(rs)+|(ha)+|(he)+|(hi)+|(hu)+|(ua)+|(kk)+|lol|lmao|mds|pqp|vdd|slc|eita|nossa|aff+|oxi+|oxe+|opa+|uau+|kkk+[a-z]?)$/i.test(cleaned)) {
    return true;
  }
  return false;
}

export function shannonChar(text: string): number {
  const s = String(text || '').replace(/\s+/g, ' ').trim();
  if (!s) return 0;
  const freq = new Map<string, number>();
  for (const ch of s) freq.set(ch, (freq.get(ch) || 0) + 1);
  let h = 0;
  const n = s.length;
  for (const c of freq.values()) {
    const p = c / n;
    h -= p * Math.log2(p);
  }
  return h;
}

export function shannonWord(tokens: string[]): number {
  if (!tokens.length) return 0;
  const freq = new Map<string, number>();
  for (const t of tokens) freq.set(t, (freq.get(t) || 0) + 1);
  let h = 0;
  const n = tokens.length;
  for (const c of freq.values()) {
    const p = c / n;
    h -= p * Math.log2(p);
  }
  return h;
}

export function herdansC(tokens: string[]): number {
  const n = tokens.length;
  if (n <= 1) return 1.0;
  const v = new Set(tokens).size;
  if (v <= 1) return 0.0;
  return Math.log(v) / Math.log(n);
}

function gini(values: number[]): number {
  const n = values.length;
  if (n === 0) return 0;
  const sorted = [...values].sort((a, b) => a - b);
  const sum = sorted.reduce((a, b) => a + b, 0);
  if (sum === 0) return 0;
  let acc = 0;
  for (let i = 0; i < n; i++) acc += (2 * (i + 1) - n - 1) * sorted[i];
  return acc / (n * sum);
}

function median(values: number[]): number {
  if (!values.length) return 0;
  const s = [...values].sort((a, b) => a - b);
  const m = Math.floor(s.length / 2);
  return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
}

// ============================================================
// VTT / TXT Transcript Finder & Parser
// ============================================================

export function findTranscriptFile(rootDir: string, videoId: string): { path: string; relPath: string } | null {
  const transDir = path.join(rootDir, 'dados', 'transcricoes');
  const metaDir = path.join(rootDir, 'dados', 'meta');

  const candidates: Array<{ full: string; rel: string }> = [
    { full: path.join(transDir, `${videoId}.pt.vtt`), rel: `dados/transcricoes/${videoId}.pt.vtt` },
    { full: path.join(transDir, `${videoId}.pt-BR.vtt`), rel: `dados/transcricoes/${videoId}.pt-BR.vtt` },
    { full: path.join(transDir, `${videoId}.vtt`), rel: `dados/transcricoes/${videoId}.vtt` },
    { full: path.join(transDir, `${videoId}.txt`), rel: `dados/transcricoes/${videoId}.txt` },
    { full: path.join(metaDir, `info_${videoId}.pt.vtt`), rel: `dados/meta/info_${videoId}.pt.vtt` },
    { full: path.join(metaDir, `info_${videoId}.vtt`), rel: `dados/meta/info_${videoId}.vtt` },
  ];

  for (const c of candidates) {
    if (fs.existsSync(c.full)) return { path: c.full, relPath: c.rel };
  }

  if (fs.existsSync(transDir)) {
    for (const f of fs.readdirSync(transDir)) {
      if (f.includes(videoId) && (f.endsWith('.vtt') || f.endsWith('.txt') || f.endsWith('.srt'))) {
        return { path: path.join(transDir, f), relPath: `dados/transcricoes/${f}` };
      }
    }
  }
  return null;
}

function parseVttTime(str: string): number {
  const parts = str.trim().replace(',', '.').split(':');
  if (parts.length === 3) {
    return parseInt(parts[0], 10) * 3600 + parseInt(parts[1], 10) * 60 + parseFloat(parts[2]);
  }
  if (parts.length === 2) {
    return parseInt(parts[0], 10) * 60 + parseFloat(parts[1]);
  }
  return 0;
}

export function formatTimeLabel(sec: number): string {
  const total = Math.max(0, Math.floor(sec));
  const h = Math.floor(total / 3600);
  const m = Math.floor((total % 3600) / 60);
  const s = total % 60;
  return h > 0
    ? `${h}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`
    : `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

function decodeHtmlEntities(s: string): string {
  return s
    .replace(/&gt;/g, '>')
    .replace(/&lt;/g, '<')
    .replace(/&amp;/g, '&')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'")
    .replace(/&nbsp;/g, ' ');
}

export function parseTranscriptContent(rawContent: string, hintExt?: string): ParsedTranscript {
  const trimmed = rawContent.trim();
  const isVtt = hintExt === 'vtt' || /^WEBVTT/i.test(trimmed) || /\d{2}:\d{2}:\d{2}[.,]\d{3}\s+-->\s+\d{2}:\d{2}:\d{2}[.,]\d{3}/.test(trimmed);

  const cues: TranscriptCue[] = [];
  if (isVtt) {
    const blocks = trimmed.split(/\r?\n\r?\n+/);
    let lastCleanLine = '';
    for (const block of blocks) {
      const lines = block.split(/\r?\n/).map((l) => l.trim()).filter(Boolean);
      const timeIdx = lines.findIndex((l) => /-->/.test(l));
      if (timeIdx === -1) continue;
      const timeLine = lines[timeIdx];
      const tm = timeLine.match(/(\d{1,2}:?\d{2}:\d{2}[.,]\d{3})\s+-->\s+(\d{1,2}:?\d{2}:\d{2}[.,]\d{3})/);
      if (!tm) continue;
      const startSec = parseVttTime(tm[1]);
      const endSec = parseVttTime(tm[2]);
      // Skip 10ms duplicate bridge cues common in YouTube VTT
      if (endSec - startSec <= 0.05) continue;

      const textLines = lines
        .slice(timeIdx + 1)
        .map((l) => decodeHtmlEntities(l.replace(/<[^>]+>/g, '')).replace(/\s+/g, ' ').trim())
        .filter(Boolean);
      if (!textLines.length) continue;

      // Keep only lines that aren't identical to previous cue's line
      const freshLines = textLines.filter((l) => l !== lastCleanLine);
      const text = (freshLines.length ? freshLines : textLines).join(' ').trim();
      if (!text || text === lastCleanLine) continue;
      lastCleanLine = textLines[textLines.length - 1];

      cues.push({
        idx: cues.length + 1,
        startSec: round(startSec, 2),
        endSec: round(endSec, 2),
        timeLabel: formatTimeLabel(startSec),
        text,
      });
    }
  } else {
    // Support YouTube "Mostrar transcrição" copy-paste (`0:00\ntext` or `00:00 text` or plain lines)
    const lines = trimmed.split(/\r?\n/).map((l) => l.trim()).filter(Boolean);
    let pendingTime: number | null = null;
    for (const line of lines) {
      const soloTime = line.match(/^(\d{1,2}:\d{2}(?::\d{2})?)$/);
      if (soloTime) {
        pendingTime = parseVttTime(soloTime[1]);
        continue;
      }
      const inlineTime = line.match(/^(\d{1,2}:\d{2}(?::\d{2})?)\s+[-–—|]?\s*(.+)$/);
      if (inlineTime) {
        const s = parseVttTime(inlineTime[1]);
        cues.push({
          idx: cues.length + 1,
          startSec: s,
          endSec: s + 4,
          timeLabel: formatTimeLabel(s),
          text: inlineTime[2].trim(),
        });
        pendingTime = null;
      } else {
        const s = pendingTime ?? cues.length * 5;
        cues.push({
          idx: cues.length + 1,
          startSec: s,
          endSec: s + 4,
          timeLabel: formatTimeLabel(s),
          text: line,
        });
        pendingTime = null;
      }
    }
  }

  const fullText = cues.map((c) => c.text).join(' ');
  const wordCount = fullText ? fullText.split(/\s+/).filter(Boolean).length : 0;
  const maxEnd = cues.length ? Math.max(...cues.map((c) => c.endSec)) : null;

  return {
    format: isVtt ? 'vtt' : 'txt',
    cues,
    durationSec: maxEnd ? Math.round(maxEnd) : null,
    wordCount,
    rawText: rawContent,
  };
}

// ============================================================
// YouTube Public Collector (No API Key)
// ============================================================

export function extractYoutubeId(input: string): string | null {
  const s = String(input || '').trim();
  if (/^[A-Za-z0-9_-]{11}$/.test(s)) return s;
  const m =
    s.match(/[?&]v=([A-Za-z0-9_-]{11})/) ||
    s.match(/youtu\.be\/([A-Za-z0-9_-]{11})/) ||
    s.match(/youtube\.com\/(?:shorts|live|embed)\/([A-Za-z0-9_-]{11})/);
  return m ? m[1] : null;
}

const MONTHS_PT: Record<string, string> = {
  jan: '01', fev: '02', mar: '03', abr: '04', mai: '05', jun: '06',
  jul: '07', ago: '08', set: '09', out: '10', nov: '11', dez: '12',
};

function parseUploadDate(dateTxt: string | null): string | null {
  if (!dateTxt) return null;
  const m = String(dateTxt).toLowerCase().match(/(\d{1,2})\s+de\s+([a-z]{3})\.?\s+de\s+(\d{4})/);
  if (!m) return null;
  const mon = MONTHS_PT[m[2]];
  return mon ? `${m[3]}${mon}${m[1].padStart(2, '0')}` : null;
}

function parsePtCount(str: unknown): number {
  if (str == null) return 0;
  const s = String(str).replace(/\u00a0/g, ' ').trim().toLowerCase();
  if (!s) return 0;
  if (/^\d[\d.]*$/.test(s)) return parseInt(s.replace(/\./g, ''), 10);
  const m = s.match(/([\d,.]+)\s*(mil|mi|m|k)\b/i);
  if (m) {
    const n = parseFloat(m[1].replace(/\./g, '').replace(',', '.'));
    const u = m[2].toLowerCase();
    if (u === 'mil' || u === 'k') return Math.round(n * 1000);
    if (u === 'mi' || u === 'm') return Math.round(n * 1000000);
  }
  const digits = s.replace(/[^\d]/g, '');
  return digits ? parseInt(digits, 10) : 0;
}

function parseRelativeTime(raw: string, nowSec: number) {
  if (!raw) return { ts: nowSec, ts_min: nowSec, ts_max: nowSec, res: 86400, editado: false };
  const editado = /editado|edited/i.test(raw);
  const s = raw.replace(/\((editado|edited)\)/gi, '').trim().toLowerCase();
  let unit = 86400;
  let val = 1;
  const m = s.match(/(\d+)\s*(segund|minut|hor|dia|seman|m[eê]s|mes|ano|second|minute|hour|day|week|month|year)/i);
  if (m) {
    val = parseInt(m[1], 10);
    const u = m[2];
    if (u.startsWith('seg') || u.startsWith('sec')) unit = 1;
    else if (u.startsWith('min')) unit = 60;
    else if (u.startsWith('hor') || u.startsWith('hour')) unit = 3600;
    else if (u.startsWith('dia') || u.startsWith('day')) unit = 86400;
    else if (u.startsWith('sem') || u.startsWith('week')) unit = 7 * 86400;
    else if (u.startsWith('m')) unit = 30 * 86400;
    else if (u.startsWith('ano') || u.startsWith('year')) unit = 365 * 86400;
  }
  const ts_max = nowSec - val * unit;
  const ts_min = nowSec - (val + 1) * unit;
  return { ts: Math.round((ts_min + ts_max) / 2), ts_min, ts_max, res: unit, editado };
}

async function fetchJsonRetry(url: string, body?: unknown): Promise<any> {
  for (let attempt = 0; attempt < 3; attempt++) {
    try {
      const r = await fetch(url, {
        method: body ? 'POST' : 'GET',
        headers: body
          ? { 'Content-Type': 'application/json', 'User-Agent': UA, 'Accept-Language': 'pt-BR,pt;q=0.9' }
          : { 'User-Agent': UA, 'Accept-Language': 'pt-BR,pt;q=0.9' },
        body: body ? JSON.stringify(body) : undefined,
        signal: AbortSignal.timeout(15000),
      });
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      return await r.json();
    } catch (e) {
      if (attempt === 2) throw e;
      await new Promise((res) => setTimeout(res, 350 * (attempt + 1)));
    }
  }
}

// Deterministic 128-perm MinHash + LSH
const NUM_PERM = 128;
const PRIME = 4294967291;
const A_COEF = new Uint32Array(NUM_PERM);
const B_COEF = new Uint32Array(NUM_PERM);
{
  let seed = 20261208;
  const rnd = () => {
    seed = (seed * 1664525 + 1013904223) >>> 0;
    return seed;
  };
  for (let i = 0; i < NUM_PERM; i++) {
    A_COEF[i] = (rnd() % (PRIME - 1)) + 1;
    B_COEF[i] = rnd() % PRIME;
  }
}

function fnv1a(str: string): number {
  let h = 2166136261;
  for (let i = 0; i < str.length; i++) {
    h ^= str.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

function getShingles(norm: string): Set<string> {
  const tokens = norm.split(' ').filter(Boolean);
  const set = new Set<string>();
  if (tokens.length >= 4) {
    for (let i = 0; i <= tokens.length - 3; i++) {
      set.add(`${tokens[i]} ${tokens[i + 1]} ${tokens[i + 2]}`);
    }
  } else if (norm.length >= 12) {
    for (let i = 0; i <= norm.length - 4; i++) {
      set.add(norm.slice(i, i + 4));
    }
  }
  return set;
}

function minhashSig(shingleHashes: number[]): Uint32Array {
  const sig = new Uint32Array(NUM_PERM);
  sig.fill(0xffffffff);
  for (const x of shingleHashes) {
    for (let i = 0; i < NUM_PERM; i++) {
      const v =
        ((A_COEF[i] * (x & 0xffff) + (((A_COEF[i] * (x >>> 16)) % PRIME) * 65536) + B_COEF[i]) % PRIME) >>> 0;
      if (v < sig[i]) sig[i] = v;
    }
  }
  return sig;
}

function exactJaccard(a: Set<string>, b: Set<string>): number {
  if (!a.size || !b.size) return 0;
  const [small, big] = a.size <= b.size ? [a, b] : [b, a];
  let inter = 0;
  for (const x of small) if (big.has(x)) inter++;
  return inter / (a.size + b.size - inter);
}

const RE_TECNICO =
  /\b(artigo|art\.|c[oó]digo\s*penal|constitui[çc][aã]o|stf|ado\s*26|lei\s*7\.?716|inj[uú]ria|leg[ií]tima\s*defesa|les[aã]o\s*corporal|dolo|culpa|processo|jurisprud[eê]ncia|inqu[eé]rito|per[ií]cia|flagrante|argumento|estat[ií]stic|psicolog|linguagem\s*corporal|ret[oó]rica|fal[aá]cia|prova|contexto)\b/i;
const RE_ESCARNIO =
  /\b(kkk+|rsrs+|haha+|hehe+|ot[aá]ri[oa]|palha[çc][oa]|rid[ií]cul[oa]|vergonha|pat[eé]tic[oa]|lixo|nojent[oa]|covarde|chacota|meme|humilhad[oa]|apanhou|pipocou|arregou|correu|medroso|fraco|idiota|burr[oa]|imbecil|doente|maluc[oa]|surtad[oa]|descontrolad[oa]|esgoto|circo|piada|vagabund[oa]|frouxo)\b/i;
const RE_ELOGIO =
  /\b(parab[eé]ns|excelente|brilhante|diva|rainha|lenda|arraso[u]?|perfeit[oa]|maravilhos[oa]|amo\s*(demais|muito|esse|essa|voc[eê])|melhor\s*(canal|an[aá]lise|v[ií]deo|debate)|mandou\s*bem|l[uú]cid[oa]|sensat[oa]|respeito|apoio|gigante|brab[ao]|concordo\s*plenamente|obrigad[oa]|impec[aá]vel)\b/i;

function classifySentiment(text: string): 'neutro' | 'escarnio' | 'tecnico' | 'elogio' {
  if (RE_TECNICO.test(text)) return 'tecnico';
  const esc = RE_ESCARNIO.test(text);
  const elo = RE_ELOGIO.test(text);
  if (esc) return 'escarnio';
  if (elo) return 'elogio';
  return 'neutro';
}

const GENERAL_ACTORS: Array<{ name: string; re: RegExp }> = [
  { name: 'Lula / PT', re: /\b(lula|lulista|petista|\bpt\b)\b/i },
  { name: 'Bolsonaro / Bolsonarismo', re: /\bbolsonar\w*\b/i },
  { name: 'STF / Alexandre de Moraes', re: /\b(stf|alexandre\s*de\s*moraes|xand[aã]o|toffoli)\b/i },
  { name: 'MBL / Missão / Renan Santos', re: /\b(mbl|renan\s*santos|partido\s*miss[aã]o|arthur\s*do\s*val|kim\s*kataguiri)\b/i },
  { name: 'Nikolas Ferreira', re: /\bnikolas\b/i },
  { name: 'Nando Moura', re: /\bnando\s*moura\b/i },
  { name: 'Malévola Alves', re: /\bmal[eé]vol[ao]\b/i },
  { name: 'Engenheiro Léo', re: /\beng(enheiro)?\.?\s*l[eé]o\b/i },
  { name: 'RedCast / Júnior Masters', re: /\b(red\s*cast|j[uú]nior\s*masters)\b/i },
  { name: 'Pablo Marçal', re: /\bmar[çc]al\b/i },
  { name: 'Polícia / Justiça / Lei', re: /\b(pol[ií]cia|delegacia|boletim|pris[aã]o|processo|justi[çc]a|crime|advogad[oa]|juiz|mp|inqu[eé]rito)\b/i },
];

function parseTimestampCitations(text: string, durationSec: number | null) {
  const out: Array<{ minuto: string; segundos: number }> = [];
  const re = /\b(?:(\d{1,2}):)?(\d{1,2}):(\d{2})\b/g;
  let m: RegExpExecArray | null;
  while ((m = re.exec(text)) !== null) {
    const h = m[1] ? parseInt(m[1], 10) : 0;
    const min = parseInt(m[2], 10);
    const sec = parseInt(m[3], 10);
    if (sec >= 60 || (m[1] && min >= 60)) continue;
    const total = h * 3600 + min * 60 + sec;
    if (durationSec && total > durationSec + 60) continue;
    if (total === 0) continue;
    out.push({ minuto: formatTimeLabel(total), segundos: total });
  }
  return out;
}

function fmtDateHour(tsSec: number): string {
  const d = new Date((tsSec - 3 * 3600) * 1000);
  return `${d.toISOString().slice(0, 13).replace('T', ' ')}:00`;
}

function fmtDateFull(tsSec: number): string {
  const d = new Date((tsSec - 3 * 3600) * 1000);
  return d.toISOString().slice(0, 19).replace('T', ' ');
}

export async function collectAndAnalyzeVideo(
  rootDir: string,
  videoId: string,
  maxComments = 1800
): Promise<{
  id: string;
  title: string;
  channel: string;
  views: number | null;
  likes: number | null;
  uploadDate: string | null;
  reportedComments: number | null;
  collectedComments: number;
  liveChatCount: number;
  superchatsCount: number;
  achLabel: string;
  transcriptAvailable: boolean;
}> {
  const url = `https://www.youtube.com/watch?v=${videoId}`;
  const nowSec = Math.floor(Date.now() / 1000);

  const r = await fetch(url, {
    headers: { 'User-Agent': UA, 'Accept-Language': 'pt-BR,pt;q=0.9' },
    signal: AbortSignal.timeout(15000),
  });
  if (!r.ok) throw new Error(`Falha HTTP ${r.status} ao acessar YouTube`);
  const html = await r.text();
  const key = html.match(/"INNERTUBE_API_KEY":"([^"]+)"/)?.[1];
  const ver = html.match(/"INNERTUBE_CLIENT_VERSION":"([^"]+)"/)?.[1] || '2.20261206.00.00';
  const dm = html.match(/var ytInitialData = (\{[\s\S]+?\});<\/script>/);
  const idata = dm ? JSON.parse(dm[1]) : null;
  if (!idata) throw new Error('Vídeo indisponível ou privado');

  const contents = idata?.contents?.twoColumnWatchNextResults?.results?.results?.contents || [];
  const prim = contents.find((c: any) => c.videoPrimaryInfoRenderer)?.videoPrimaryInfoRenderer;
  const sec = contents.find((c: any) => c.videoSecondaryInfoRenderer)?.videoSecondaryInfoRenderer;
  let title: string | null = prim?.title?.runs?.map((x: any) => x.text).join('') || null;
  const viewTxt =
    prim?.viewCount?.videoViewCountRenderer?.viewCount?.simpleText ||
    prim?.viewCount?.videoViewCountRenderer?.viewCount?.runs?.map((x: any) => x.text).join('') ||
    null;
  const dateTxt: string | null = prim?.dateText?.simpleText || null;
  let channel: string | null = sec?.owner?.videoOwnerRenderer?.title?.runs?.[0]?.text || null;
  const channelId: string | null = sec?.owner?.videoOwnerRenderer?.navigationEndpoint?.browseEndpoint?.browseId || null;
  const desc: string = sec?.attributedDescription?.content || '';
  const likeMatch = JSON.stringify(prim?.videoActions || {}).match(/"likeButtonViewModel"[\s\S]{0,600}"title":"([^"]+)"/);
  const likeTxt = likeMatch?.[1] || null;
  const cs = contents.find((c: any) => c.itemSectionRenderer?.sectionIdentifier === 'comment-item-section');
  const commTok: string | null =
    cs?.itemSectionRenderer?.contents?.[0]?.continuationItemRenderer?.continuationEndpoint?.continuationCommand?.token || null;
  const chatTok: string | null =
    html.match(/"liveChatRenderer":[\s\S]{0,1200}?"continuation":"([^"]+)"/)?.[1] || null;

  if (!channel || !title) {
    try {
      const oe = await fetchJsonRetry(`https://www.youtube.com/oembed?url=${encodeURIComponent(url)}&format=json`);
      if (!title && oe.title) title = oe.title;
      if (!channel && oe.author_name) channel = oe.author_name;
    } catch {
      // ignore fallback failure
    }
  }

  const ctx = { client: { clientName: 'WEB', clientVersion: ver, hl: 'pt', gl: 'BR' } };
  const payloadMap = new Map<string, any>();
  const pinnedIds = new Set<string>();
  const replyTokens: string[] = [];
  let reportedComments: number | null = null;
  let newestTok: string | null = null;

  const ingestMutations = (resp: any) => {
    for (const m of resp?.frameworkUpdates?.entityBatchUpdate?.mutations || []) {
      const p = m?.payload?.commentEntityPayload;
      if (p?.properties?.commentId) payloadMap.set(p.properties.commentId, p);
    }
  };

  let nextTok: string | null = commTok;
  let pages = 0;
  while (nextTok && key && payloadMap.size < maxComments && pages < 70) {
    const resp = await fetchJsonRetry(`https://www.youtube.com/youtubei/v1/next?key=${key}`, {
      context: ctx,
      continuation: nextTok,
    }).catch(() => null);
    if (!resp) break;
    pages++;
    ingestMutations(resp);

    const endpoints = resp?.onResponseReceivedEndpoints || [];
    if (reportedComments === null) {
      for (const ep of endpoints) {
        const hdr = ep?.reloadContinuationItemsCommand?.continuationItems?.[0]?.commentsHeaderRenderer;
        const cntRuns = hdr?.countText?.runs?.[0]?.text || hdr?.commentsCount?.runs?.[0]?.text;
        if (cntRuns) reportedComments = parsePtCount(cntRuns);
        const sortItems = hdr?.sortMenu?.sortFilterSubMenuRenderer?.subMenuItems || [];
        if (sortItems[1]?.serviceEndpoint?.continuationCommand?.token) {
          newestTok = sortItems[1].serviceEndpoint.continuationCommand.token;
        }
      }
    }

    let foundNext: string | null = null;
    for (const ep of endpoints) {
      const items =
        ep?.reloadContinuationItemsCommand?.continuationItems ||
        ep?.appendContinuationItemsAction?.continuationItems ||
        [];
      for (const it of items) {
        const t = it?.continuationItemRenderer?.continuationEndpoint?.continuationCommand?.token;
        if (t) foundNext = t;
        const ctr = it?.commentThreadRenderer;
        if (ctr) {
          const cid = ctr.commentViewModel?.commentViewModel?.commentId;
          if (cid && ctr.commentViewModel?.commentViewModel?.pinnedText) pinnedIds.add(cid);
          for (const rc of ctr.replies?.commentRepliesRenderer?.contents || []) {
            const rt = rc?.continuationItemRenderer?.continuationEndpoint?.continuationCommand?.token;
            if (rt && replyTokens.length < 80) replyTokens.push(rt);
          }
        }
      }
    }
    nextTok = foundNext;
  }

  // Fetch replies
  let replyPages = 0;
  while (replyTokens.length > 0 && key && payloadMap.size < maxComments + 300 && replyPages < 80) {
    const batch = replyTokens.splice(0, 4);
    const resps = await Promise.all(
      batch.map((tok) =>
        fetchJsonRetry(`https://www.youtube.com/youtubei/v1/next?key=${key}`, { context: ctx, continuation: tok }).catch(() => null)
      )
    );
    for (const resp of resps) {
      if (!resp) continue;
      replyPages++;
      ingestMutations(resp);
    }
  }

  // If still short vs reportedComments, also pull "Mais recentes"
  if (newestTok && key && reportedComments && payloadMap.size < Math.min(maxComments, reportedComments * 0.85)) {
    let nt: string | null = newestTok;
    let np = 0;
    while (nt && np < 50 && payloadMap.size < maxComments) {
      const resp: any = await fetchJsonRetry(`https://www.youtube.com/youtubei/v1/next?key=${key}`, {
        context: ctx,
        continuation: nt,
      }).catch(() => null);
      if (!resp) break;
      np++;
      ingestMutations(resp);
      let found: string | null = null;
      for (const ep of resp?.onResponseReceivedEndpoints || []) {
        const items =
          ep?.reloadContinuationItemsCommand?.continuationItems ||
          ep?.appendContinuationItemsAction?.continuationItems ||
          [];
        for (const it of items) {
          const t = it?.continuationItemRenderer?.continuationEndpoint?.continuationCommand?.token;
          if (t) found = t;
        }
      }
      nt = found;
    }
  }

  const comments = Array.from(payloadMap.values()).map((p: any) => {
    const cid: string = p.properties.commentId;
    const isReply = cid.includes('.');
    const timeStr: string = p.properties.publishedTime || '';
    const rel = parseRelativeTime(timeStr, nowSec);
    const likeStr = p.toolbar?.likeCountNotliked || p.toolbar?.likeCountLiked || '0';
    return {
      id: cid,
      author: p.author?.displayName || '',
      author_id: p.author?.channelId || '',
      text: p.properties?.content?.content || '',
      likes: parsePtCount(likeStr),
      timestamp: rel.ts,
      parent_id: isReply ? cid.split('.')[0] : 'root',
      is_reply: isReply,
      is_pinned: pinnedIds.has(cid),
      author_is_uploader: Boolean(p.author?.isCreator),
      author_is_verified: Boolean(p.author?.isVerified),
      tempo_relativo: timeStr,
      capturado_em: nowSec,
      ts_min: rel.ts_min,
      ts_max: rel.ts_max,
      resolucao_seg: rel.res,
      editado: rel.editado,
      origem_timestampo: 'bracket_tempo_relativo',
    };
  });

  // Live chat replay
  let chatCount = 0;
  let superchatsCount = 0;
  const chatBuckets = new Map<string, number>();
  if (chatTok && key) {
    const chatLines: string[] = [];
    let cTok: string | null = chatTok;
    let cPages = 0;
    while (cTok && cPages < 40) {
      const cr: any = await fetchJsonRetry(`https://www.youtube.com/youtubei/v1/live_chat/get_live_chat_replay?key=${key}`, {
        context: ctx,
        continuation: cTok,
      }).catch(() => null);
      if (!cr) break;
      cPages++;
      const lcc = cr?.continuationContents?.liveChatContinuation;
      for (const act of lcc?.actions || []) {
        const ra = act?.replayChatItemAction;
        const offsetMs = parseInt(ra?.videoOffsetTimeMsec || '0', 10);
        for (const sub of ra?.actions || []) {
          const item = sub?.addChatItemAction?.item;
          const tm = item?.liveChatTextMessageRenderer;
          const pm = item?.liveChatPaidMessageRenderer;
          const m = tm || pm;
          if (!m) continue;
          const msg = (m.message?.runs || []).map((rn: any) => rn.text || rn.emoji?.shortcuts?.[0] || '').join('');
          const tsUsec = m.timestampUsec ? parseInt(m.timestampUsec, 10) : null;
          const tsSec = tsUsec ? Math.floor(tsUsec / 1e6) : null;
          const tsStr = tsSec ? new Date(tsSec * 1000).toISOString().replace('T', ' ').slice(0, 19) : '';
          const amountStr = pm?.purchaseAmountText?.simpleText || '';
          if (pm) superchatsCount++;
          if (offsetMs >= 0) {
            const min = Math.floor(offsetMs / 60000);
            const jKey = `${String(Math.floor(min / 60)).padStart(2, '0')}:${String(min % 60).padStart(2, '0')}`;
            chatBuckets.set(jKey, (chatBuckets.get(jKey) || 0) + 1);
          }
          chatLines.push(
            JSON.stringify({
              timestamp: tsStr,
              timestamp_usec: tsUsec ? Math.floor(tsUsec / 1000) : null,
              video_offset_ms: offsetMs,
              author: m.authorName?.simpleText || '',
              author_channel_id: m.authorExternalChannelId || '',
              message: msg,
              amount_value: amountStr ? parseFloat(amountStr.replace(/[^\d,]/g, '').replace(',', '.')) || 0 : 0,
              amount_string: amountStr,
              type: pm ? 'superchat' : 'chat',
            })
          );
        }
      }
      const nextCont: string | null = lcc?.continuations?.[0]?.liveChatReplayContinuationData?.continuation || null;
      cTok = nextCont && nextCont !== cTok ? nextCont : null;
    }
    if (chatLines.length > 0) {
      fs.mkdirSync(path.join(rootDir, 'dados', 'live'), { recursive: true });
      fs.writeFileSync(path.join(rootDir, 'dados', 'live', `live_chat_${videoId}_stream.jsonl`), chatLines.join('\n') + '\n');
      chatCount = chatLines.length;
    }
  }

  // Burst calculation on chatBuckets
  const counts = Array.from(chatBuckets.values());
  const chatMean = counts.reduce((a, b) => a + b, 0) / (counts.length || 1);
  const chatSd = Math.sqrt(counts.reduce((a, b) => a + (b - chatMean) ** 2, 0) / (counts.length || 1));
  const chatPicos: Array<{ minuto: string; janela: string; mensagens: number; zscore: number; z_score: number; fonte: string }> = [];
  if (chatSd > 0 && counts.length >= 5) {
    for (const [janela, cnt] of chatBuckets.entries()) {
      const z = (cnt - chatMean) / chatSd;
      if (z > 3.0) {
        const zr = round(z, 2);
        chatPicos.push({ minuto: janela, janela, mensagens: cnt, zscore: zr, z_score: zr, fonte: 'live_chat_replay' });
      }
    }
    chatPicos.sort((a, b) => b.zscore - a.zscore);
  }

  // Load Watchlist ICD-203
  const wlById = new Map<string, any>();
  const wlByHandle = new Map<string, any>();
  const botsPath = path.join(rootDir, 'dados', 'base_contas_inorganicas_bots.json');
  if (fs.existsSync(botsPath)) {
    const bots = JSON.parse(fs.readFileSync(botsPath, 'utf8'));
    for (const p of bots.perfis || []) {
      if (p.author_id) wlById.set(p.author_id, p);
      if (p.author) wlByHandle.set(String(p.author).toLowerCase().trim(), p);
    }
  }

  // Run 7-Layer Forensics
  const n = comments.length;
  const items = comments.map((c) => {
    const norm = normText(c.text);
    const tokens = tokenize(c.text);
    return {
      ...c,
      norm,
      tokens,
      affective: isPureAffective(c.text),
      hc: shannonChar(c.text),
      hw: shannonWord(tokens),
      hC: herdansC(tokens),
    };
  });

  const medRes = n ? median(items.map((i) => i.resolucao_seg || 86400)) : 86400;
  const bucketSeg = medRes <= 60 ? 60 : medRes <= 3600 ? 3600 : 86400;
  const distMap = new Map<string, number>();
  for (const it of items) {
    const keyD = bucketSeg >= 86400 ? fmtDateFull(it.timestamp).slice(0, 10) : fmtDateHour(it.timestamp);
    distMap.set(keyD, (distMap.get(keyD) || 0) + 1);
  }
  const distArr = Array.from(distMap.entries())
    .sort((a, b) => b[1] - a[1])
    .slice(0, 24)
    .map(([janela, mensagens]) => ({
      janela,
      unidade: bucketSeg >= 86400 ? 'd' : 'h',
      mensagens,
      pct: round((mensagens / (n || 1)) * 100, 2),
    }));
  const tsList = items.map((i) => i.timestamp);
  const minTs = tsList.length ? Math.min(...tsList) : null;
  const maxTs = tsList.length ? Math.max(...tsList) : null;

  let sumHc = 0, sumHw = 0, sumHC = 0, sint = 0, afet = 0, org = 0;
  for (const it of items) {
    sumHc += it.hc;
    sumHw += it.hw;
    sumHC += it.hC;
    if (it.affective) afet++;
    else if (it.hc < 2.2) sint++;
    else if (it.hc > 3.2) org++;
  }
  const entGlobal = {
    media_shannon_char: n ? round(sumHc / n, 3) : 0,
    media_shannon_palavra: n ? round(sumHw / n, 3) : 0,
    media_herdans_c: n ? round(sumHC / n, 3) : 0,
    sinteticos_estimados: sint,
    reacao_afetiva: afet,
    organicos_estimados: org,
  };

  // MinHash + LSH
  const eligible: Array<{ it: any; sh: Set<string>; sig: Uint32Array }> = [];
  for (const it of items) {
    if (it.norm.length < 12) continue;
    const sh = getShingles(it.norm);
    if (sh.size < 2) continue;
    eligible.push({ it, sh, sig: minhashSig(Array.from(sh).map(fnv1a)) });
  }
  const buckets = new Map<string, number[]>();
  for (let idx = 0; idx < eligible.length; idx++) {
    const sig = eligible[idx].sig;
    for (let b = 0; b < 16; b++) {
      const o = b * 8;
      const bk = `${b}:${sig[o]}_${sig[o + 1]}_${sig[o + 2]}_${sig[o + 3]}_${sig[o + 4]}_${sig[o + 5]}_${sig[o + 6]}_${sig[o + 7]}`;
      let arr = buckets.get(bk);
      if (!arr) { arr = []; buckets.set(bk, arr); }
      if (arr.length < 200) arr.push(idx);
    }
  }
  const parent = Int32Array.from({ length: eligible.length }, (_, i) => i);
  const find = (x: number): number => (parent[x] === x ? x : (parent[x] = find(parent[x])));
  const unite = (a: number, b: number) => {
    const ra = find(a);
    const rb = find(b);
    if (ra !== rb) parent[ra] = rb;
  };
  const checked = new Set<number>();
  let confirmedPairs = 0;
  for (const arr of buckets.values()) {
    if (arr.length < 2) continue;
    for (let i = 0; i < arr.length; i++) {
      for (let j = i + 1; j < arr.length; j++) {
        const a = Math.min(arr[i], arr[j]);
        const b = Math.max(arr[i], arr[j]);
        const pk = a * 100000 + b;
        if (checked.has(pk)) continue;
        checked.add(pk);
        if (exactJaccard(eligible[a].sh, eligible[b].sh) >= 0.75) {
          confirmedPairs++;
          unite(a, b);
        }
      }
    }
  }
  const groupsMap = new Map<number, any[]>();
  for (let i = 0; i < eligible.length; i++) {
    const grp = find(i);
    const arr = groupsMap.get(grp) || [];
    arr.push(eligible[i].it);
    groupsMap.set(grp, arr);
  }
  const scriptsConfirmados: any[] = [];
  const scriptsSuspeitos: any[] = [];
  const ruidoFiltrado: any[] = [];
  for (const g of groupsMap.values()) {
    if (g.length < 2) continue;
    const sample = g[0];
    const authors = new Set(g.map((x) => x.author_id || x.author));
    const vars = new Set(g.map((x) => x.norm));
    const entry = {
      texto_amostra: sample.text.slice(0, 220),
      ocorrencias: g.length,
      autores_distintos: authors.size,
      razao_autores: round(authors.size / g.length, 3),
      variacoes_distintas: vars.size,
      autores: Array.from(new Set(g.map((x) => x.author).filter(Boolean))).slice(0, 15),
    };
    if (isPureAffective(sample.text)) {
      ruidoFiltrado.push({ ...entry, categoria: 'RUIDO_RISADA' });
    } else if (authors.size >= 2 && sample.tokens.length >= 6 && sample.norm.length >= 32) {
      scriptsConfirmados.push({ ...entry, categoria: 'SCRIPT_POLITICO' });
    } else if (authors.size >= 2 && sample.tokens.length >= 3) {
      scriptsSuspeitos.push({ ...entry, categoria: 'SUSPEITO' });
    }
  }

  // Profiling authors
  const byAuthor = new Map<string, any[]>();
  for (const it of items) {
    const ak = it.author_id || (it.author || 'anon').toLowerCase();
    const arr = byAuthor.get(ak) || [];
    arr.push(it);
    byAuthor.set(ak, arr);
  }
  let autoresMsgUnica = 0;
  const topSpammers: any[] = [];
  const perfisSuspeitos: any[] = [];
  const cadastradas: any[] = [];
  for (const msgs of byAuthor.values()) {
    const first = msgs[0];
    const handle = first.author || first.author_id || 'anon';
    const aid = first.author_id || '';
    const wl = (aid && wlById.get(aid)) || wlByHandle.get(handle.toLowerCase().trim()) || null;
    if (wl) {
      cadastradas.push({
        autor: handle,
        author_id: aid,
        total_msgs_aqui: msgs.length,
        joined_date: wl.joined_date || '',
        imc_score: wl.score || 0,
        polo: wl.polo || null,
        status_certeza: wl.score >= 80 ? 'Militância Coordenada' : 'Watchlist ICD-203',
      });
    }
    if (msgs.length === 1) {
      autoresMsgUnica++;
      continue;
    }
    const avgHc = msgs.reduce((a, b) => a + b.hc, 0) / msgs.length;
    const avgHw = msgs.reduce((a, b) => a + b.hw, 0) / msgs.length;
    const allTokens = msgs.flatMap((m) => m.tokens);
    const ttr = allTokens.length ? new Set(allTokens).size / allTokens.length : 1;
    const uniqNorms = new Set(msgs.map((m) => m.norm)).size;
    const stRatio = 1 - uniqNorms / msgs.length;
    const susp = msgs.length >= 4 && stRatio > 0.7 && (ttr < 0.55 || avgHc < 3.0);
    const prof = {
      autor: handle,
      author_id: aid,
      total_msgs: msgs.length,
      entropia_char_media: round(avgHc, 3),
      entropia_palavra_media: round(avgHw, 3),
      ttr_global: round(ttr, 3),
      single_topic_ratio: round(stRatio, 3),
      suspeito: susp,
      cadastrado_dossie: Boolean(wl),
    };
    if (msgs.length >= 3) topSpammers.push(prof);
    if (susp) perfisSuspeitos.push(prof);
  }
  topSpammers.sort((a, b) => b.total_msgs - a.total_msgs);

  // DISARM + ACH
  const ttps: any[] = [];
  if (scriptsConfirmados.length >= 1) {
    ttps.push({
      ttp_id: 'T0015',
      nome: 'Astroturfing / Coordinated Messaging',
      evidencia: `${scriptsConfirmados.length} script(s) quase-idêntico(s) (J≥0.75) com múltiplos autores`,
      grau_certeza: '70%',
      classificacao: 'MODERADO',
    });
  }
  if (chatPicos.length >= 1) {
    ttps.push({
      ttp_id: 'T0016',
      nome: 'Flooding / Burst no Live Chat',
      evidencia: `${chatPicos.length} rajada(s) Z > 3,0 (pico Z=${chatPicos[0].z_score})`,
      grau_certeza: '75%',
      classificacao: 'MODERADO',
    });
  }
  if (perfisSuspeitos.length >= 2) {
    ttps.push({
      ttp_id: 'T0019',
      nome: 'Influence Bots / Controlled Accounts',
      evidencia: `${perfisSuspeitos.length} perfis monotópicos repetitivos`,
      grau_certeza: '80%',
      classificacao: 'ALTO',
    });
  }

  const evidencias: any[] = [];
  if (scriptsConfirmados.length >= 1) {
    const maxAut = Math.max(...scriptsConfirmados.map((s) => s.autores_distintos));
    evidencias.push({
      id: 'E1',
      descricao: `${scriptsConfirmados.length} frase(s) quase-idêntica(s) compartilhada(s) por até ${maxAut} autores`,
      H1: 'I', H2: maxAut >= 3 ? 'I' : 'C', H3: 'C',
    });
  }
  if (perfisSuspeitos.length >= 1) {
    evidencias.push({
      id: 'E3',
      descricao: `${perfisSuspeitos.length} perfil(is) com repetição/monotopia elevada`,
      H1: 'I', H2: 'C', H3: 'C',
    });
  }
  if (cadastradas.length >= 3) {
    evidencias.push({
      id: 'E4',
      descricao: `${cadastradas.length} contas da Watchlist ICD-203 ativas`,
      H1: 'I', H2: 'C', H3: 'C',
    });
  }
  if (n >= 30 && entGlobal.media_shannon_char >= 3.8 && scriptsConfirmados.length === 0 && perfisSuspeitos.length === 0) {
    evidencias.push({
      id: 'E5',
      descricao: `Alta entropia média (H_char=${entGlobal.media_shannon_char}) sem scripts coordenados`,
      H1: 'C', H2: 'C', H3: 'I',
    });
  }

  const incon = { H1: 0, H2: 0, H3: 0 };
  for (const e of evidencias) {
    if (e.H1 === 'I') incon.H1++;
    if (e.H2 === 'I') incon.H2++;
    if (e.H3 === 'I') incon.H3++;
  }
  let vencedora = 'INCONCLUSIVO — base sem evidência discriminante';
  let naoConc = true;
  let conf = 0;
  if (evidencias.length > 0) {
    const minI = Math.min(incon.H1, incon.H2, incon.H3);
    const winners = (['H1', 'H2', 'H3'] as const).filter((h) => incon[h] === minI);
    if (winners.length === 1) {
      naoConc = false;
      const w = winners[0];
      vencedora =
        w === 'H3'
          ? 'H3: Operação de Influência Coordenada (CIB / Astroturfing)'
          : w === 'H2'
            ? 'H2: Militância Emocional Sem Coordenação Central'
            : 'H1: Reação Popular Orgânica e Espontânea';
      conf = 72;
    } else if (!winners.includes('H3') && winners.includes('H1')) {
      naoConc = false;
      vencedora = 'H1: Reação Popular Orgânica e Espontânea';
      conf = 64;
    } else if (!winners.includes('H1') && winners.includes('H2')) {
      naoConc = false;
      vencedora = 'H2: Militância Emocional Sem Coordenação Central';
      conf = 66;
    }
  }

  const forenseObj = {
    total_messages: n,
    video_id: videoId,
    telemetria: {
      total_com_timestamp: n,
      total_sem_timestamp: 0,
      granularidade: {
        mensagens_com_timestamp: n,
        resolucao_mediana_seg: medRes,
        pct_alinhado_a_hora: 0,
        pct_alinhado_a_dia: bucketSeg >= 86400 ? 100 : 0,
        buckets_distintos: distMap.size,
        bucket_seg: bucketSeg,
        cadencia_valida: chatCount > 0 && counts.length >= 5,
        motivo: chatCount
          ? `burst detection via live chat replay (${chatCount} msgs)`
          : `resolução temporal de ${medRes}s → sem cadência por minuto`,
      },
      cadencia_valida: chatCount > 0 && counts.length >= 5,
      bucket_seg: chatCount > 0 ? 60 : bucketSeg,
      picos_anomalos: chatPicos,
      distribuicao_horaria: distArr,
      periodo: minTs
        ? { inicio: fmtDateFull(minTs), fim: fmtDateFull(maxTs!), duracao_minutos: Math.max(0, Math.round((maxTs! - minTs) / 60)) }
        : null,
      mensagens_fora_do_zscore: chatCount > 0 ? n : 0,
    },
    entropia: { global: entGlobal, clusters: {} },
    near_duplicates: {
      total_textos_analisados: n,
      textos_unicos: new Set(items.map((i) => i.norm).filter(Boolean)).size,
      pares_jaccard_confirmados: confirmedPairs,
      grupos_near_dup: scriptsConfirmados.length + scriptsSuspeitos.length + ruidoFiltrado.length,
      total_scripts_confirmados: scriptsConfirmados.length,
      total_scripts_suspeitos: scriptsSuspeitos.length,
      total_ruido_filtrado: ruidoFiltrado.length,
      total_exact_scripts: 0,
      scripts_coordenados_multi_autor: scriptsConfirmados.slice(0, 25),
      scripts_suspeitos: scriptsSuspeitos.slice(0, 25),
      ruido_filtrado: ruidoFiltrado.slice(0, 15),
      exact_scripts: [],
    },
    profiling_autores: {
      total_autores: byAuthor.size,
      autores_msg_unica: autoresMsgUnica,
      total_perfis_suspeitos: perfisSuspeitos.length,
      total_top_spammers: topSpammers.length,
      top_autores_volume: topSpammers.slice(0, 15),
      total_contas_cadastradas: cadastradas.length,
      top_spammers: topSpammers.slice(0, 25),
      perfis_suspeitos: perfisSuspeitos.slice(0, 25),
      contas_cadastradas_detectadas: cadastradas.slice(0, 40),
    },
    rede_coordenacao: {
      frases_coordenadas: scriptsConfirmados.length,
      autores_na_rede: 0,
      arestas_total: 0,
      atores_multi_frase: 0,
      top_atores_multi_frase: [],
      top_co_participantes: [],
    },
    clusters: { global: entGlobal, clusters: {} },
    disarm_ttps: { ttps, total_ttps_detectados: ttps.length },
    ach_heuer: {
      hipoteses: {
        H1: 'Reação Popular Orgânica e Espontânea',
        H2: 'Militância Emocional Sem Coordenação Central',
        H3: 'Operação de Influência Coordenada (CIB / Astroturfing)',
      },
      evidencias,
      inconsistencias: incon,
      hipotese_vencedora: vencedora,
      hipotese_nao_conclusiva: naoConc,
      confianca_pct: conf,
    },
  };

  // Auditoria Público §11
  const likesArr = comments.map((c) => Number(c.likes) || 0);
  const totalLikes = likesArr.reduce((a, b) => a + b, 0);
  const sortedDesc = [...likesArr].sort((a, b) => b - a);
  const roots = comments.filter((c) => !c.parent_id || c.parent_id === 'root');
  const replies = comments.filter((c) => c.parent_id && c.parent_id !== 'root');
  const repCount = new Map<string, number>();
  for (const rCmt of replies) repCount.set(rCmt.parent_id, (repCount.get(rCmt.parent_id) || 0) + 1);
  const cmtById = new Map(comments.map((c) => [c.id, c]));

  const sentDist = { neutro: 0, escarnio: 0, tecnico: 0, elogio: 0 };
  for (const c of comments) sentDist[classifySentiment(c.text)]++;

  const actorStats = GENERAL_ACTORS.map((a) => {
    let mencoes = 0;
    let likesAc = 0;
    for (const c of comments) {
      if (a.re.test(c.text || '')) {
        mencoes++;
        likesAc += Number(c.likes) || 0;
      }
    }
    return { ator: a.name, mencoes, likes_acumulados: likesAc };
  })
    .filter((x) => x.mencoes > 0)
    .sort((a, b) => b.mencoes - a.mencoes);

  const citacoes: any[] = [];
  let cmtWithTs = 0;
  for (const c of comments) {
    const found = parseTimestampCitations(c.text || '', null);
    if (found.length) {
      cmtWithTs++;
      for (const f of found) citacoes.push({ ...f, autor: c.author, likes: c.likes, texto: c.text.slice(0, 220) });
    }
  }
  const sortedByLikes = [...comments].sort((a, b) => (Number(b.likes) || 0) - (Number(a.likes) || 0));
  const slim = (c: any) => ({
    id: c.id,
    author: c.author,
    author_id: c.author_id,
    text: c.text,
    likes: Number(c.likes) || 0,
    timestamp: c.timestamp,
    parent_id: c.parent_id,
    tempo_relativo: c.tempo_relativo,
  });

  const audObj = {
    video_id: videoId,
    gerado_em: `${fmtDateFull(nowSec)} BRT`,
    total_comentarios: n,
    autores_unicos: byAuthor.size,
    duracao_video_seg: null,
    curtidas: {
      coletado: true,
      total_likes: totalLikes,
      media: n ? round(totalLikes / n, 2) : 0,
      mediana: median(likesArr),
      maximo: sortedDesc[0] || 0,
      gini: round(gini(likesArr), 3),
      pct_zero_likes: n ? round((likesArr.filter((x) => x === 0).length / n) * 100, 1) : 0,
      concentracao_top5_pct: totalLikes ? round((sortedDesc.slice(0, 5).reduce((a, b) => a + b, 0) / totalLikes) * 100, 1) : 0,
      concentracao_top10_pct: totalLikes ? round((sortedDesc.slice(0, 10).reduce((a, b) => a + b, 0) / totalLikes) * 100, 1) : 0,
    },
    threads: {
      comentarios_raiz: roots.length,
      respostas: replies.length,
      taxa_resposta_pct: n ? round((replies.length / n) * 100, 1) : 0,
      raizes_com_resposta: repCount.size,
      max_respostas_em_uma_raiz: repCount.size ? Math.max(...repCount.values()) : 0,
      top_raizes: Array.from(repCount.entries())
        .sort((a, b) => b[1] - a[1])
        .slice(0, 8)
        .map(([rid, cnt]) => ({
          raiz_id: rid,
          autor_raiz: cmtById.get(rid)?.author || '(raiz)',
          respostas: cnt,
          texto_raiz: (cmtById.get(rid)?.text || '').slice(0, 220),
        })),
    },
    sentimento: {
      distribuicao: sentDist,
      percentual: Object.fromEntries(Object.entries(sentDist).map(([k, v]) => [k, n ? round((v / n) * 100, 1) : 0])),
    },
    atores_citados: actorStats,
    timestamps: {
      total_citacoes: citacoes.length,
      comentarios_distintos: cmtWithTs,
      faixas_decimais: new Array(10).fill(0),
      citacoes: citacoes.slice(0, 30),
    },
    entropia: {
      h_char_media: entGlobal.media_shannon_char,
      h_char_mediana: round(median(items.map((i) => i.hc)), 2),
      abaixo_limiar_sintetico: sint,
      reacao_afetiva_sem_conteudo: afet,
    },
    brigading: chatCount
      ? { aplicavel: true, fonte: 'live_chat_replay', resolucao_mediana_seg: 1, picos_z_maior_3: chatPicos }
      : { aplicavel: false, resolucao_mediana_seg: medRes, picos_z_maior_3: [] },
    catalogo: {
      top_likes: sortedByLikes.slice(0, 25).map(slim),
      com_timestamp: comments.filter((c) => parseTimestampCitations(c.text, null).length > 0).slice(0, 15).map(slim),
      sem_likes: comments.filter((c) => Number(c.likes) === 0 && c.text.length >= 25).slice(0, 12).map(slim),
      faixa_media: sortedByLikes.slice(Math.floor(n * 0.4), Math.floor(n * 0.4) + 12).map(slim),
      criticos_ao_canal: [],
    },
  };

  // Persist files cleanly
  fs.mkdirSync(path.join(rootDir, 'dados', 'comments'), { recursive: true });
  fs.mkdirSync(path.join(rootDir, 'dados', 'forense'), { recursive: true });
  fs.mkdirSync(path.join(rootDir, 'dados', 'meta'), { recursive: true });

  fs.writeFileSync(path.join(rootDir, 'dados', 'comments', `comments_${videoId}.json`), JSON.stringify(comments, null, 2));
  fs.writeFileSync(path.join(rootDir, 'dados', 'forense', `forense_${videoId}.json`), JSON.stringify(forenseObj, null, 2));
  fs.writeFileSync(path.join(rootDir, 'dados', `auditoria_publico_${videoId}.json`), JSON.stringify(audObj, null, 2));

  const uploadDate = parseUploadDate(dateTxt);
  const views = viewTxt ? parsePtCount(viewTxt) : null;
  const likes = likeTxt ? parsePtCount(likeTxt) : null;
  const metaObj = {
    id: videoId,
    title: title || videoId,
    uploader: channel || 'Desconhecido',
    channel: channel || 'Desconhecido',
    channel_id: channelId,
    upload_date: uploadDate,
    date_text: dateTxt,
    duration: null,
    view_count: views,
    like_count: likes,
    comment_count: reportedComments ?? comments.length,
    comments_collected: comments.length,
    live_chat_collected: chatCount,
    live_chat_superchats: superchatsCount,
    description: desc,
    source_url: url,
    collected_at: new Date().toISOString(),
  };
  fs.writeFileSync(path.join(rootDir, 'dados', 'meta', `${videoId}.json`), JSON.stringify(metaObj, null, 2));

  // Update mapa_video_canal.json
  const mapaPath = path.join(rootDir, 'dados', 'mapa_video_canal.json');
  const mapa = fs.existsSync(mapaPath) ? JSON.parse(fs.readFileSync(mapaPath, 'utf8')) : {};
  mapa[videoId] = { canal: metaObj.channel, title: metaObj.title };
  fs.writeFileSync(mapaPath, JSON.stringify(mapa, null, 2) + '\n');

  return {
    id: videoId,
    title: metaObj.title,
    channel: metaObj.channel,
    views,
    likes,
    uploadDate,
    reportedComments,
    collectedComments: comments.length,
    liveChatCount: chatCount,
    superchatsCount,
    achLabel: vencedora,
    transcriptAvailable: Boolean(findTranscriptFile(rootDir, videoId)),
  };
}
