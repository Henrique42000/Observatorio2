import { useState } from 'react';
import {
  BarChart3,
  BookOpen,
  FileSearch,
  FlaskConical,
  Layers,
  Menu,
  Network,
  Scale,
  ShieldAlert,
  X,
} from 'lucide-react';
import type { SectionKey } from './types';
import { OverviewView } from './components/OverviewView';
import { DossiersView } from './components/DossiersView';
import { VideoDetailView } from './components/VideoDetailView';
import { WatchlistView } from './components/WatchlistView';
import { FatosView } from './components/FatosView';
import { ChannelsView } from './components/ChannelsView';
import { AnalyzerView } from './components/AnalyzerView';
import { DocsView } from './components/DocsView';
import { ClusterView } from './components/ClusterView';

const NAV_ITEMS: Array<{ key: SectionKey; label: string; icon: typeof BarChart3 }> = [
  { key: 'overview', label: 'Visão Geral', icon: BarChart3 },
  { key: 'cluster', label: 'Cluster & Coleta', icon: Layers },
  { key: 'dossiers', label: 'Dossiês & Forense', icon: FileSearch },
  { key: 'watchlist', label: 'Watchlist ICD-203', icon: ShieldAlert },
  { key: 'fatos', label: 'Fatos & Autos', icon: Scale },
  { key: 'channels', label: 'Canais & Rede', icon: Network },
  { key: 'analyzer', label: 'Analisador Forense', icon: FlaskConical },
  { key: 'docs', label: 'Acervo & Docs', icon: BookOpen },
];

const SECTION_TITLES: Record<SectionKey, string> = {
  overview: 'Visão Geral',
  cluster: 'Cluster & Coleta',
  dossiers: 'Dossiês & Forense',
  watchlist: 'Watchlist ICD-203',
  fatos: 'Fatos & Autos',
  channels: 'Canais & Rede',
  analyzer: 'Analisador Forense',
  docs: 'Acervo & Docs',
};

type VideoTab = 'forense' | 'publico' | 'comentarios' | 'transcricao' | 'custodia';
interface VideoLaunchOpts {
  tab?: VideoTab;
  highlightSec?: number;
}

export function App() {
  const [section, setSection] = useState<SectionKey>('overview');
  const [selectedVideoId, setSelectedVideoId] = useState<string | null>(null);
  const [videoLaunchOpts, setVideoLaunchOpts] = useState<VideoLaunchOpts>({});
  const [dossierFilter, setDossierFilter] = useState<{ ach?: string; ttp?: string }>({});
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const navigate = (next: SectionKey, filter?: { ach?: string; ttp?: string }) => {
    setSection(next);
    setSelectedVideoId(null);
    setVideoLaunchOpts({});
    setDossierFilter(filter || {});
    setMobileMenuOpen(false);
    window.scrollTo({ top: 0, behavior: 'auto' });
  };

  const openVideo = (id: string, opts?: VideoLaunchOpts) => {
    setSelectedVideoId(id);
    setVideoLaunchOpts(opts || {});
    setSection('dossiers');
    setMobileMenuOpen(false);
    window.scrollTo({ top: 0, behavior: 'auto' });
  };

  return (
    <div className="min-h-screen flex bg-[#F5F6F8] text-[#0F172A]">
      {/* Desktop Sidebar */}
      <aside className="hidden lg:flex lg:flex-col lg:w-64 lg:fixed lg:inset-y-0 bg-white border-r border-[#E2E6EC]">
        <div className="h-14 px-6 flex items-center border-b border-[#E2E6EC]">
          <button
            type="button"
            onClick={() => navigate('overview')}
            className="font-display text-lg font-bold tracking-tight text-[#0F172A] whitespace-nowrap shrink-0 cursor-pointer"
          >
            Observatório 2026
          </button>
        </div>

        <nav aria-label="Navegação principal" className="flex-1 px-3 py-4 space-y-1">
          {NAV_ITEMS.map((item) => {
            const Icon = item.icon;
            const active = section === item.key;
            return (
              <button
                key={item.key}
                type="button"
                onClick={() => navigate(item.key)}
                className={`w-full flex items-center gap-3 px-3 py-2.5 rounded-md text-sm font-medium transition-colors whitespace-nowrap cursor-pointer ${
                  active
                    ? 'bg-[#1D3557] text-white'
                    : 'text-[#334155] hover:bg-[#F1F5F9] hover:text-[#0F172A]'
                }`}
              >
                <Icon className="w-4 h-4 shrink-0" />
                <span className="truncate">{item.label}</span>
              </button>
            );
          })}
        </nav>

        <div className="px-6 py-4 border-t border-[#E2E6EC] text-xs text-[#64748B]">
          Henrique42000/Observatorio
        </div>
      </aside>

      {/* Mobile Drawer */}
      {mobileMenuOpen && (
        <div className="fixed inset-0 z-50 lg:hidden flex bg-slate-900/40" onClick={() => setMobileMenuOpen(false)}>
          <aside
            className="w-64 bg-white h-full border-r border-[#E2E6EC] flex flex-col"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="h-14 px-5 flex items-center justify-between border-b border-[#E2E6EC]">
              <span className="font-display text-base font-bold text-[#0F172A] whitespace-nowrap">
                Observatório 2026
              </span>
              <button
                type="button"
                onClick={() => setMobileMenuOpen(false)}
                aria-label="Fechar menu"
                className="p-1 text-[#475569] cursor-pointer"
              >
                <X className="w-5 h-5" />
              </button>
            </div>
            <nav className="flex-1 px-3 py-4 space-y-1">
              {NAV_ITEMS.map((item) => {
                const Icon = item.icon;
                const active = section === item.key;
                return (
                  <button
                    key={item.key}
                    type="button"
                    onClick={() => navigate(item.key)}
                    className={`w-full flex items-center gap-3 px-3 py-2.5 rounded-md text-sm font-medium cursor-pointer ${
                      active ? 'bg-[#1D3557] text-white' : 'text-[#334155] hover:bg-[#F1F5F9]'
                    }`}
                  >
                    <Icon className="w-4 h-4 shrink-0" />
                    <span>{item.label}</span>
                  </button>
                );
              })}
            </nav>
          </aside>
        </div>
      )}

      {/* Main Content Area */}
      <div className="flex-1 lg:pl-64 flex flex-col min-w-0">
        {/* Top bar (breadcrumb on left, 1 primary action on right) */}
        <header className="sticky top-0 z-30 h-14 bg-white/95 backdrop-blur-xs border-b border-[#E2E6EC] px-4 sm:px-6 lg:px-8 flex items-center justify-between gap-4">
          <div className="flex items-center gap-3 min-w-0">
            <button
              type="button"
              onClick={() => setMobileMenuOpen(true)}
              aria-label="Abrir navegação"
              className="lg:hidden p-1.5 text-[#334155] hover:text-[#0F172A] cursor-pointer"
            >
              <Menu className="w-5 h-5" />
            </button>
            <nav aria-label="Breadcrumb" className="flex items-center gap-2 text-sm text-[#64748B] truncate">
              <button
                type="button"
                onClick={() => navigate('overview')}
                className="hover:text-[#0F172A] whitespace-nowrap shrink-0 cursor-pointer"
              >
                Observatório
              </button>
              <span aria-hidden="true">/</span>
              <button
                type="button"
                onClick={() => navigate(section)}
                className={`whitespace-nowrap shrink-0 cursor-pointer ${
                  selectedVideoId ? 'hover:text-[#0F172A]' : 'text-[#0F172A] font-medium'
                }`}
              >
                {SECTION_TITLES[section]}
              </button>
              {selectedVideoId && (
                <>
                  <span aria-hidden="true">/</span>
                  <span className="font-mono text-xs text-[#0F172A] font-medium truncate">
                    {selectedVideoId}
                  </span>
                </>
              )}
            </nav>
          </div>

          <button
            type="button"
            onClick={() => navigate('analyzer')}
            className="px-3.5 py-1.5 text-xs font-medium text-white bg-[#1D3557] rounded-md hover:bg-[#162944] transition-colors whitespace-nowrap shrink-0 cursor-pointer"
          >
            Analisar texto
          </button>
        </header>

        <main className="flex-1 w-full max-w-[1360px] mx-auto px-4 sm:px-6 lg:px-8 py-6 sm:py-8">
          {selectedVideoId ? (
            <VideoDetailView
              videoId={selectedVideoId}
              initialTab={videoLaunchOpts.tab}
              highlightSec={videoLaunchOpts.highlightSec}
              onBack={() => {
                setSelectedVideoId(null);
                setVideoLaunchOpts({});
              }}
            />
          ) : section === 'overview' ? (
            <OverviewView onOpenVideo={openVideo} onNavigate={navigate} />
          ) : section === 'cluster' ? (
            <ClusterView onOpenVideo={openVideo} onOpenDoc={() => navigate('docs')} />
          ) : section === 'dossiers' ? (
            <DossiersView
              initialAch={dossierFilter.ach}
              initialTtp={dossierFilter.ttp}
              onOpenVideo={openVideo}
            />
          ) : section === 'watchlist' ? (
            <WatchlistView />
          ) : section === 'fatos' ? (
            <FatosView />
          ) : section === 'channels' ? (
            <ChannelsView />
          ) : section === 'analyzer' ? (
            <AnalyzerView />
          ) : (
            <DocsView onOpenVideo={openVideo} />
          )}
        </main>
      </div>
    </div>
  );
}

export default App;
