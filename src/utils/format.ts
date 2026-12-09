export function fmtInt(n: number | null | undefined): string {
  if (n === null || n === undefined || Number.isNaN(n)) return '—';
  return new Intl.NumberFormat('pt-BR').format(Math.round(n));
}

export function fmtDec(n: number | null | undefined, digits = 3): string {
  if (n === null || n === undefined || Number.isNaN(n)) return '—';
  return new Intl.NumberFormat('pt-BR', {
    minimumFractionDigits: digits,
    maximumFractionDigits: digits,
  }).format(n);
}

export function fmtPct(n: number | null | undefined, digits = 1): string {
  if (n === null || n === undefined || Number.isNaN(n)) return '—';
  return `${fmtDec(n, digits)}%`;
}

export function fmtBytes(bytes: number): string {
  if (!bytes) return '0 B';
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
}

export function fmtDuration(sec: number | null | undefined): string {
  if (!sec || sec <= 0) return '—';
  const h = Math.floor(sec / 3600);
  const m = Math.floor((sec % 3600) / 60);
  const s = Math.floor(sec % 60);
  if (h > 0) return `${h}h ${String(m).padStart(2, '0')}m`;
  return `${m}m ${String(s).padStart(2, '0')}s`;
}

export function fmtUploadDate(raw: string | null | undefined): string {
  if (!raw || raw.length !== 8) return raw || '—';
  return `${raw.slice(6, 8)}/${raw.slice(4, 6)}/${raw.slice(0, 4)}`;
}

export function stripLeadingEmoji(text: string): string {
  return text.replace(/^[\p{Emoji_Presentation}\p{Extended_Pictographic}\uFE0F\s]+/gu, '').trim();
}

export function achShortLabel(code: string | null | undefined): string {
  switch (code) {
    case 'H3':
      return 'H3 · Coordenada (CIB)';
    case 'H2':
      return 'H2 · Militância';
    case 'H1':
      return 'H1 · Orgânica';
    case 'INCONCLUSIVO':
      return 'Inconclusivo';
    default:
      return 'Sem forense V2';
  }
}

export function achTextColor(code: string | null | undefined): string {
  switch (code) {
    case 'H3':
      return 'text-[#B91C1C]';
    case 'H2':
      return 'text-[#B45309]';
    case 'H1':
      return 'text-[#15803D]';
    case 'INCONCLUSIVO':
      return 'text-[#475569]';
    default:
      return 'text-[#94A3B8]';
  }
}

export function certaintyTextColor(label: string): string {
  const up = label.toUpperCase();
  if (up.includes('INORGÂNICO') || up.includes('CYBORG')) return 'text-[#B91C1C]';
  if (up.includes('ALTA CERTEZA')) return 'text-[#B91C1C]';
  if (up.includes('MÉDIA CERTEZA')) return 'text-[#B45309]';
  if (up.includes('DESCARTADO')) return 'text-[#64748B]';
  return 'text-[#15803D]';
}

export function verdictTextColor(verdict: string): string {
  const up = verdict.toUpperCase();
  if (up.includes('MENTIRA') || up.includes('FALSA')) return 'text-[#B91C1C]';
  if (up.includes('DISTORÇÃO')) return 'text-[#B45309]';
  if (up.includes('FATO PROVADO')) return 'text-[#15803D]';
  return 'text-[#334155]';
}

export const TTP_NAMES: Record<string, string> = {
  T0015: 'Astroturfing',
  T0016: 'Flooding / Drowning',
  T0019: 'Contas de Influência',
  T0020: 'Gaslighting',
  T0038: 'Segunda Tela',
  T0042: 'Brigading / Moderação',
};
