import { useState } from "react";
import { Link } from "react-router-dom";
import {
  ArrowUpRight,
  Award,
  Bot,
  Braces,
  CalendarDays,
  Cloud,
  CodeXml,
  GraduationCap,
  MapPin,
  Sparkle,
  Terminal,
} from "lucide-react";
import type { Profile } from "./api";
import {
  CopyEmailButton,
  EmailLink,
  ExternalLink,
  ResumeLink,
} from "./Shared";
import "./about.css";

const courseIcons = {
  "Amazon Web Services": Cloud,
  "Hugging Face": Sparkle,
  CampusX: Braces,
};

function Credentials({ profile }: { profile: Profile }) {
  const { education, certifications } = profile;
  return (
    <div className="credentials">
      <section className="degree">
        <h2>
          <GraduationCap aria-hidden />
          Education
        </h2>
        <h3>{education.degree}</h3>
        <p className="degree-institution">
          {education.url ? (
            <ExternalLink href={education.url}>
              {education.institution} <ArrowUpRight aria-hidden size={16} />
            </ExternalLink>
          ) : (
            education.institution
          )}
        </p>
        {education.note && <p className="degree-note">{education.note}</p>}
        <p className="degree-dates">
          <CalendarDays aria-hidden size={16} />
          {education.period}
        </p>
        <img
          src="/books.webp"
          alt=""
          width="2172"
          height="724"
          loading="lazy"
        />
      </section>
      <section className="certifications">
        <h2>
          <Award aria-hidden />
          Certifications &amp; Training
        </h2>
        <ul>
          {certifications.map((certificate) => {
            const Icon =
              courseIcons[certificate.issuer as keyof typeof courseIcons] ??
              Award;
            return (
              <li key={certificate.url}>
                <ExternalLink href={certificate.url}>
                  <span className="course-symbol">
                    <Icon aria-hidden size={23} />
                  </span>
                  <span>
                    <strong>{certificate.title}</strong>
                    <small>
                      {certificate.issuer}
                      {certificate.kind ? ` · ${certificate.kind}` : ""}
                      {" · "}
                      {certificate.date}
                    </small>
                  </span>
                  <ArrowUpRight aria-hidden size={20} />
                </ExternalLink>
              </li>
            );
          })}
        </ul>
      </section>
    </div>
  );
}

const aiTools = [
  {
    name: "OpenAI Codex",
    icon: Terminal,
    category: "Terminal & coding agent",
    summary: "Feature scaffolding & refactors",
    details:
      "I’ve used OpenAI Codex for end-to-end feature scaffolding, targeted multi-file refactors, and tracing changes across frontend and backend layers while reviewing the diffs myself.",
    focus: "Scaffolding · Refactoring · Code review",
  },
  {
    name: "Google Antigravity",
    icon: Sparkle,
    category: "Agentic IDE",
    summary: "Debugging & workspace iteration",
    details:
      "I’ve used Google Antigravity for multi-step repository exploration, diagnosing server and environment issues, and iterating on UI and backend updates inside one workspace.",
    focus: "Debugging · Multi-file edits · Verification",
  },
  {
    name: "GitHub Copilot",
    icon: Bot,
    category: "In-editor assistant",
    summary: "Inline completion & quick tests",
    details:
      "I’ve used GitHub Copilot for fast inline completions, cutting repetitive boilerplate, and drafting unit test ideas directly inside the editor during day-to-day coding.",
    focus: "Autocomplete · Boilerplate · Unit tests",
  },
  {
    name: "Claude Code",
    icon: CodeXml,
    category: "CLI coding assistant",
    summary: "Exploration & architectural planning",
    details:
      "I’ve tried Claude Code for navigating unfamiliar codebases from the terminal, planning changes before editing, and tightening logic across existing modules.",
    focus: "Codebase exploration · Planning · Terminal",
  },
];

function AiTools() {
  const [selected, setSelected] = useState(aiTools[0]);
  return (
    <section className="work-stories">
      <div className="section-title">
        <h2>
          AI tools I <em>use</em>
        </h2>
        <Link className="text-link" to="/work">
          See my work <ArrowUpRight aria-hidden size={18} />
        </Link>
      </div>
      <p className="tools-note">
        I’ve spent hands-on time with several AI coding tools—comparing how
        in-editor assistants and agentic workflows fit into real debugging,
        refactoring, and review.
      </p>
      <div className="stories-body">
        <div
          className="story-selector"
          role="group"
          aria-label="Choose an AI tool"
        >
          {aiTools.map((tool) => (
            <button
              type="button"
              key={tool.name}
              aria-pressed={selected === tool}
              aria-controls="ai-tool-detail"
              onClick={() => setSelected(tool)}
            >
              <tool.icon size={22} aria-hidden />
              <span>
                {tool.name}
                <small>{tool.category}</small>
              </span>
            </button>
          ))}
        </div>
        <article id="ai-tool-detail" aria-live="polite" aria-atomic="true">
          <small>{selected.category}</small>
          <h3>{selected.summary}</h3>
          <p>{selected.details}</p>
          <p className="story-stack">{selected.focus}</p>
        </article>
      </div>
    </section>
  );
}

export default function AboutPage({ profile }: { profile: Profile }) {
  return (
    <div className="page about-page">
      <section className="background">
        <div className="section-title">
          <h1>
            My <em>background.</em>
          </h1>
          <ResumeLink primary />
        </div>
        <p className="availability-line">
          <MapPin size={16} aria-hidden />
          <span>{profile.availability}</span>
          <span aria-hidden>·</span>
          <span>{profile.location}</span>
        </p>
        <p className="lede">
          While studying computer science at RGIPT, I went from building AI
          agents for scriptwriting to helping people query databases in plain
          English. At Baker Hughes, I worked with scanned engineering reports,
          where a number’s position on the page can matter as much as its value.
        </p>
        <div className="profiles">
          <EmailLink email={profile.email} />
          <CopyEmailButton email={profile.email} />
          <ExternalLink className="text-link" href={profile.linkedin}>
            LinkedIn <ArrowUpRight size={17} aria-hidden />
          </ExternalLink>
          <ExternalLink className="text-link" href={profile.github}>
            GitHub <ArrowUpRight size={17} aria-hidden />
          </ExternalLink>
          <ExternalLink className="text-link" href={profile.leetcode}>
            LeetCode <ArrowUpRight size={17} aria-hidden />
          </ExternalLink>
        </div>
      </section>
      <Credentials profile={profile} />
      <AiTools />
    </div>
  );
}
