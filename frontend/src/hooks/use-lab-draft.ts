import { useCallback, useEffect, useRef, useState } from "react";
import { ensureSession, fetchDraft, getSessionScope, saveDraft, type Draft, type Exercise } from "@/services/apiService";

const sameContent = (a: Draft, b: Draft) => a.code === b.code && a.filename === b.filename && a.stdin_input === b.stdin_input;
const blank = (): Draft => ({ code: "", filename: "main.py", stdin_input: "", revision: 0 });
export function useLabDraft(exercise: Exercise | null) {
  const [draft, setDraft] = useState<Draft>(blank);
  const [ready, setReady] = useState(false);
  const [status, setStatus] = useState("Đang tải bản nháp…");
  const [error, setError] = useState("");
  const latest = useRef(draft);
  const baseline = useRef<Draft>(blank());
  const activeId = useRef("");
  const cacheKey = useRef("");
  const saving = useRef<Promise<void> | null>(null);
  const mounted = useRef(true);
  latest.current = draft;

  useEffect(() => { mounted.current = true; return () => { mounted.current = false; }; }, []);
  useEffect(() => {
    let cancelled = false;
    setReady(false); setError(""); setStatus("Đang tải bản nháp…");
    if (!exercise) return;
    activeId.current = exercise.id;
    (async () => {
      try {
        await ensureSession();
        const key = `vivacode:draft:${getSessionScope()}:${exercise.id}:${exercise.version || 1}`;
        cacheKey.current = key;
        const remote = await fetchDraft(exercise.id);
        const original = { ...blank(), ...remote, code: remote.code ?? exercise.starter_code ?? "" };
        let restored = original;
        try {
          const cached = JSON.parse(localStorage.getItem(key) || "null");
          if (cached?.dirty && typeof cached.code === "string") restored = { ...original, code: cached.code, filename: cached.filename || "main.py", stdin_input: cached.stdin_input || "", revision: cached.revision ?? original.revision };
        } catch { /* An unavailable/corrupt local cache does not block a server draft. */ }
        if (cancelled) return;
        baseline.current = original;
        latest.current = restored;
        setDraft(restored); setReady(true); setStatus(sameContent(restored, original) ? "Đã lưu" : "Đã khôi phục bản nháp trên máy");
      } catch (e) {
        if (!cancelled) { setError(e instanceof Error ? e.message : "Không tải được bản nháp."); setStatus("Chưa tải được bản nháp"); }
      }
    })();
    return () => { cancelled = true; };
  }, [exercise?.id, exercise?.version]);

  const saveNow = useCallback(async () => {
    if (!ready || !activeId.current) return;
    if (saving.current) { await saving.current; }
    const current = { ...latest.current };
    if (sameContent(current, baseline.current)) { setStatus("Đã lưu"); return; }
    const id = activeId.current;
    const key = cacheKey.current;
    const operation = (async () => {
      setStatus("Đang lưu…");
      try {
        const saved = { ...current, ...(await saveDraft(id, current)) };
        if (!mounted.current || activeId.current !== id) return;
        baseline.current = saved;
        setDraft((value) => ({ ...value, revision: saved.revision }));
        try { localStorage.setItem(key, JSON.stringify({ ...latest.current, revision: saved.revision, dirty: !sameContent(latest.current, current) })); } catch { /* Server save remains valid if storage is full. */ }
        setError(""); setStatus(sameContent(latest.current, current) ? "Đã lưu" : "Chờ lưu thay đổi mới");
      } catch (e) {
        if (mounted.current && activeId.current === id) {
          setStatus("Đã lưu trên máy · Chờ đồng bộ");
          setError(e instanceof Error ? e.message : "Chưa đồng bộ được bản nháp.");
        }
      }
    })();
    saving.current = operation;
    try { await operation; } finally { if (saving.current === operation) saving.current = null; }
  }, [ready]);

  useEffect(() => {
    if (!ready) return;
    const dirty = !sameContent(draft, baseline.current);
    try { localStorage.setItem(cacheKey.current, JSON.stringify({ ...draft, dirty })); }
    catch { setError("Bộ nhớ trình duyệt đã đầy. Nhấn Lưu để lưu trên máy chủ."); }
    if (!dirty) return;
    setStatus("Đã lưu trên máy · Chờ đồng bộ");
    const timer = window.setTimeout(() => { void saveNow(); }, 1000);
    return () => window.clearTimeout(timer);
  }, [draft.code, draft.filename, draft.stdin_input, ready, saveNow]);

  useEffect(() => {
    const onOnline = () => { void saveNow(); };
    window.addEventListener("online", onOnline);
    return () => window.removeEventListener("online", onOnline);
  }, [saveNow]);
  const update = useCallback((patch: Partial<Draft>) => setDraft((value) => ({ ...value, ...patch })), []);
  const snapshot = () => { try { localStorage.setItem(`${cacheKey.current}:previous`, JSON.stringify(latest.current)); } catch { /* Optional recovery snapshot. */ } };
  const restore = () => {
    try {
      const previous = JSON.parse(localStorage.getItem(`${cacheKey.current}:previous`) || "null");
      if (typeof previous?.code === "string") update({ code: previous.code, filename: previous.filename || "main.py", stdin_input: previous.stdin_input || "" });
    } catch { setError("Không có bản nháp trước để khôi phục."); }
  };
  return { draft, update, ready, status, error, saveNow, snapshot, restore };
}
