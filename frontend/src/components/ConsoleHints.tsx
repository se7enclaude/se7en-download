import { useT } from "../i18n";

/** Bottom strip of the console: which keys (keyboard or gamepad) do what. */
export function ConsoleHints({ pad, onHelp }: { pad: boolean; onHelp: () => void }) {
  const t = useT();
  return (
    <footer className="console-hints" aria-label={t("shortcuts.title")}>
      <span className="h">
        <span className="key">LB</span>
        <span className="key">RB</span>
        {t("hints.tabs")}
      </span>
      <span className="h opt">
        <span className="key">←</span>
        <span className="key">→</span>
        {t("hints.move")}
      </span>
      <span className="h">
        <span className="key round acc">A</span>
        {t("hints.ok")}
      </span>
      <span className="h">
        <span className="key round">B</span>
        {t("hints.back")}
      </span>
      <span className="grow" />
      {pad && (
        <span className="pad">
          <i />
          {t("hints.pad")}
        </span>
      )}
      <button className="h btn-link-plain" onClick={onHelp} style={{ background: "none", border: 0, padding: 0, color: "inherit", font: "inherit" }}>
        <span className="key">?</span>
        {t("hints.help")}
      </button>
    </footer>
  );
}
