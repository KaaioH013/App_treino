"use client";

import { FormEvent, useEffect, useState } from "react";
import { ExerciseViewer } from "@/components/exercise-viewer";
import { countPendingOperations, finishSession, getSessions, recordSet, startSession, TrainingSession } from "@/lib/training-store";

const EXERCISE_ID = "bench-press-barbell";
const navItems = ["Hoje", "Treinos", "Exercícios", "Progresso"] as const;
type NavItem = typeof navItems[number];

export default function Home() {
  const [activeNav, setActiveNav] = useState<NavItem>("Hoje");
  const [session, setSession] = useState<TrainingSession | null>(null);
  const [history, setHistory] = useState<TrainingSession[]>([]);
  const [pending, setPending] = useState(0);
  const [load, setLoad] = useState("20");
  const [reps, setReps] = useState("10");
  const [rir, setRir] = useState("2");
  const [notice, setNotice] = useState("");
  const [busy, setBusy] = useState(false);
  const [storageReady, setStorageReady] = useState(false);
  const [dateLabel, setDateLabel] = useState("");

  async function refresh() {
    const sessions = await getSessions();
    setHistory(sessions);
    setSession(sessions.find((item) => item.status === "active") ?? null);
    setPending(await countPendingOperations());
    setStorageReady(true);
  }
  useEffect(() => {
    let cancelled = false;
    async function loadLocalData() {
      try {
        const sessions = await getSessions();
        const queued = await countPendingOperations();
        if (cancelled) return;
        setHistory(sessions);
        setSession(sessions.find((item) => item.status === "active") ?? null);
        setPending(queued);
        setStorageReady(true);
        setDateLabel(new Intl.DateTimeFormat("pt-BR", { weekday: "long", day: "numeric", month: "long" }).format(new Date()));
      } catch {
        if (!cancelled) {
          setNotice("Este navegador não disponibilizou armazenamento local.");
          setDateLabel(new Intl.DateTimeFormat("pt-BR", { weekday: "long", day: "numeric", month: "long" }).format(new Date()));
        }
      }
    }
    void loadLocalData();
    return () => { cancelled = true; };
  }, []);

  const completedSets = session?.sets.length ?? 0;
  const completedSessions = history.filter((item) => item.status === "completed").length;
  const lastSet = history.flatMap((item) => item.sets).at(-1);

  async function handleStart() {
    setBusy(true); setNotice("");
    try {
      const active = history.find((item) => item.status === "active");
      if (active) setSession(active); else setSession(await startSession(EXERCISE_ID));
      setNotice("Treino iniciado e salvo neste aparelho.");
      await refresh();
    } catch { setNotice("Não consegui salvar o início do treino."); }
    finally { setBusy(false); }
  }
  async function handleSet(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); if (!session) return; setBusy(true); setNotice("");
    try {
      const updated = await recordSet(session.id, { loadKg: Number(load), reps: Number(reps), rir: rir === "" ? null : Number(rir) });
      setSession(updated); setNotice(`Série ${updated.sets.length} salva neste aparelho.`);
      setPending(await countPendingOperations()); setLoad(String(Number(load) + 2.5));
    } catch (error) { setNotice(error instanceof Error ? error.message : "Não foi possível salvar a série."); }
    finally { setBusy(false); }
  }
  async function handleFinish() {
    if (!session) return; setBusy(true);
    try { await finishSession(session.id); setNotice("Treino concluído. O histórico ficou salvo neste aparelho."); await refresh(); }
    catch { setNotice("Não foi possível concluir a sessão."); }
    finally { setBusy(false); }
  }
  const changeNav = (item: NavItem) => setActiveNav(item);

  return <div className="app-shell">
    <aside className="sidebar">
      <a className="brand" href="#hoje" aria-label="CSA Treino, início"><span className="brand-mark">C</span><span>CSA<span className="brand-light">TREINO</span></span></a>
      <div className="side-label">SEU ESPAÇO</div>
      <nav aria-label="Navegação principal">{navItems.map((item, index) => <button key={item} className={`nav-item ${activeNav === item ? "selected" : ""}`} onClick={() => changeNav(item)}><span className="nav-icon">{["⌂", "▤", "◉", "↗"][index]}</span>{item}</button>)}</nav>
      <div className="sidebar-bottom"><div className="sync-card"><span className="sync-dot"/><div><strong>Modo local ativo</strong><small>{pending} alteração(ões) na fila local</small></div></div><button className="profile-button"><span className="avatar">CS</span><span><strong>Caio</strong><small>Perfil pessoal</small></span><span className="more">···</span></button></div>
    </aside>

    <main className="main-content" id="hoje">
      <header className="topbar"><div className="mobile-brand"><span className="brand-mark">C</span> CSA TREINO</div><div className="breadcrumb">Meu espaço <span>/</span> {activeNav}</div><div className="top-actions"><span className="offline-pill"><i/> Offline pronto</span><button className="icon-button" aria-label="Notificações">♧</button></div></header>
      <section className="page-heading"><div><p className="eyebrow">{dateLabel}</p><h1>{activeNav === "Hoje" ? "Seu treino, no seu ritmo." : activeNav}</h1><p className="muted">Registre cada série. Seu histórico fica com você, mesmo sem internet.</p></div><button className="small-outline" onClick={() => changeNav("Exercícios")}>＋ Explorar exercícios</button></section>

      {activeNav === "Hoje" ? <div className="dashboard-grid">
        <section className="panel workout-panel">
          <div className="panel-top"><div><span className="section-kicker">SESSÃO PLANEJADA</span><h2>Treino A · Peito e tríceps</h2><p>Uma sessão salva neste aparelho</p></div><span className="status-tag">{session ? "Em andamento" : "Pronto"}</span></div>
          <div className="exercise-row"><div className="exercise-thumb"><span className="muscle-dot"/><span className="mini-bar">━━━━</span></div><div className="exercise-info"><strong>Supino reto com barra</strong><span>Peitoral · barra · 3 séries planejadas</span><small>Último registro: {lastSet ? `${lastSet.loadKg} kg · ${lastSet.reps} reps` : "ainda não há histórico"}</small></div><span className="exercise-count">{completedSets}/3</span></div>
          {!session ? <button className="primary-button" onClick={handleStart} disabled={busy || !storageReady}>{busy ? "Salvando…" : "Começar treino"}<span>→</span></button> : <div className="active-session-block"><div className="active-line"><span className="live-dot"/> Sessão ativa · {completedSets} série(s) registradas</div><form className="set-form" onSubmit={handleSet}><label>Carga (kg)<input type="number" min="0" step="0.5" inputMode="decimal" value={load} onChange={(e) => setLoad(e.target.value)} required/></label><label>Repetições<input type="number" min="1" max="100" inputMode="numeric" value={reps} onChange={(e) => setReps(e.target.value)} required/></label><label>RIR<input type="number" min="0" max="10" inputMode="numeric" value={rir} onChange={(e) => setRir(e.target.value)}/></label><button className="primary-button set-submit" type="submit" disabled={busy}>Salvar série <span>＋</span></button></form><div className="session-actions"><button className="rest-button" onClick={() => setNotice("Descanso de 90 segundos iniciado.")}>⏱ Iniciar descanso · 90 s</button><button className="finish-button" onClick={handleFinish} disabled={busy}>Concluir sessão</button></div></div>}
          {notice && <p className="notice" role="status">{notice}</p>}
        </section>

        <section className="panel viewer-panel"><div className="viewer-title"><div><span className="section-kicker">BIBLIOTECA VISUAL</span><h2>Execução do exercício</h2></div><span className="beta-tag">3D · EM REVISÃO</span></div><ExerciseViewer/><button className="text-link" onClick={() => changeNav("Exercícios")}>Ver detalhes do exercício <span>→</span></button></section>

        <section className="panel progress-panel"><div className="panel-top"><div><span className="section-kicker">SEU HISTÓRICO</span><h2>Consistência começa no registro</h2></div><span className="progress-icon">↗</span></div><div className="stat-row"><div><strong>{completedSessions}</strong><span>sessões concluídas</span></div><div><strong>{history.reduce((sum, item) => sum + item.sets.length, 0)}</strong><span>séries registradas</span></div><div><strong>{pending}</strong><span>pendentes de sync</span></div></div><div className="progress-footer"><span className="storage-icon">▣</span><span>Dados gravados localmente<br/><small>Sincronização com conta será ativada na próxima etapa.</small></span><span className="secure-label">Neste aparelho</span></div></section>

        <section className="panel next-panel"><div className="panel-top"><div><span className="section-kicker">CONTINUIDADE</span><h2>Seu treino permanece disponível</h2><p>As séries são gravadas localmente; a fila aguarda o backend de sincronização.</p></div></div><div className="offline-illustration"><span>↯</span><div><strong>Offline-first</strong><small>IndexedDB · outbox local · sem perda ao recarregar</small></div><span className="checkmark">✓</span></div></section>
      </div> : <section className="panel placeholder-panel"><span className="section-kicker">MÓDULO EM CONSTRUÇÃO</span><h2>{activeNav === "Treinos" ? "Planejamento completo de treinos" : activeNav === "Exercícios" ? "Biblioteca de exercícios" : "Histórico e progressão"}</h2><p>Essa área está prevista no design integral do produto. O fluxo de registro offline está sendo construído primeiro; os módulos restantes continuam no escopo.</p><button className="primary-button" onClick={() => changeNav("Hoje")}>Voltar para hoje <span>→</span></button></section>}
      <footer className="footer-note"><span>CSA Treino · desenvolvimento em andamento</span><span>Movimento 3D ilustrativo; revisão profissional pendente</span></footer>
    </main>
    <nav className="mobile-nav" aria-label="Navegação inferior">{navItems.map((item, index) => <button key={item} className={activeNav === item ? "active" : ""} onClick={() => changeNav(item)}><span>{["⌂", "▤", "◉", "↗"][index]}</span>{item}</button>)}</nav>
  </div>;
}
