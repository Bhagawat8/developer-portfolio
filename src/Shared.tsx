import { useEffect, useState, type ComponentProps, type ReactNode } from "react";
import { Check, Copy, Download, Mail, Sparkle, Sun } from "lucide-react";

export const github = "https://github.com/Bhagawat8";
export const linkedin =
  "https://www.linkedin.com/in/bhagawat-karhale-b86084270/";
export const defaultEmail = "bhagawatkarhale14@gmail.com";

export function ExternalLink(props: ComponentProps<"a">) {
  return <a {...props} target="_blank" rel="noopener noreferrer" />;
}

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

export function EmailLink({
  email = defaultEmail,
  label,
}: {
  email?: string;
  label?: string;
}) {
  return (
    <a className="text-link" href={"mailto:" + email}>
      <Mail size={17} aria-hidden />
      {label ?? email}
    </a>
  );
}

export function CopyEmailButton({ email = defaultEmail }: { email?: string }) {
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    if (!copied) return;
    const timer = window.setTimeout(() => setCopied(false), 2000);
    return () => window.clearTimeout(timer);
  }, [copied]);

  async function copy() {
    try {
      await navigator.clipboard.writeText(email);
      setCopied(true);
    } catch {
      window.location.href = "mailto:" + email;
    }
  }

  return (
    <button
      type="button"
      className="btn ghost copy-email"
      onClick={copy}
      aria-label={"Copy email address " + email}
    >
      {copied ? (
        <>
          <Check size={16} aria-hidden /> Copied email
        </>
      ) : (
        <>
          <Copy size={16} aria-hidden /> Copy email
        </>
      )}
    </button>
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
