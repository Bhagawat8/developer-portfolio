import type { ComponentProps, ReactNode } from "react";
import { Download, Sparkle, Sun } from "lucide-react";

export const github = "https://github.com/Bhagawat8";

export function ExternalLink(props: ComponentProps<"a">) {
  return <a {...props} target="_blank" rel="noopener noreferrer" />;
}
export const linkedin =
  "https://www.linkedin.com/in/bhagawat-karhale-b86084270/";

export function ResumeLink({ primary = false }: { primary?: boolean }) {
  return (
    <a
      className={primary ? "btn primary" : "text-link"}
      href="/api/resume/"
      download="Bhagawat-Karhale-Resume.pdf"
    >
      <Download size={primary ? 20 : 17} aria-hidden />
      Download résumé
    </a>
  );
}

export function Eyebrow({ children }: { children: ReactNode }) {
  return (
    <p className="eyebrow">
      <Sun aria-hidden size={21} />
      {children}
    </p>
  );
}

export function Print({ children }: { children: ReactNode }) {
  return (
    <div className="studio-print">
      {children}
      <Sparkle className="glint big" aria-hidden />
      <Sparkle className="glint little" aria-hidden />
    </div>
  );
}

export function Failure({ retry }: { retry: () => void }) {
  return (
    <div role="alert" className="notice">
      The portfolio API could not be reached.{" "}
      <button onClick={retry}>Try again</button>
    </div>
  );
}
