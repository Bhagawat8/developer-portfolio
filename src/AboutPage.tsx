import { ExternalLink } from "./Shared";
import { useState } from "react";
import { Link } from "react-router-dom";
import {
  ArrowUpRight,
  Award,
  Braces,
  CalendarDays,
  Cloud,
  Database,
  GraduationCap,
  ScanText,
  Sparkle,
  Workflow,
} from "lucide-react";
import type { Profile } from "./api";
import { ResumeLink } from "./Shared";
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
        <p>{education.institution}</p>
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
          Certifications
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
                      {certificate.issuer} <span>·</span> {certificate.date}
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

const stories = [
  {
    company: "Baker Hughes",
    icon: ScanText,
    title: "Reading engineering reports",
    question: "Which number belongs to which label?",
    answer:
      "A value on a scanned certificate might sit beside its label, below it, or in a table. I combined OCR with the positions of text, tables and formulas to match each value to the right field and return structured JSON.",
    stack: "Document AI · OCR · JSON",
  },
  {
    company: "123 of AI",
    icon: Database,
    title: "Querying data in plain English",
    question: "How can someone explore a database without writing SQL?",
    answer:
      "I built Django and FastAPI endpoints that routed a question to a language model, generated SQL and returned results from PostgreSQL. For questions about documents, I used embedding search to find passages the model could draw on.",
    stack: "Django · FastAPI · PostgreSQL · AWS",
  },
  {
    company: "Prodigal AI",
    icon: Workflow,
    title: "Coordinating AI agents",
    question: "How do you keep a script faithful to its outline?",
    answer:
      "I split the workflow into outlining, scriptwriting and quality review. I used LangGraph to pass work between agents and refined prompts for OpenAI and Gemini so each stage had the context it needed.",
    stack: "LangGraph · Airflow · Kafka · Docker",
  },
];

function WorkStories({ experience }: Pick<Profile, "experience">) {
  const [selected, setSelected] = useState(stories[0]);
  const job = experience.find((item) => item.company === selected.company);
  return (
    <section className="work-stories">
      <div className="section-title">
        <h2>
          How I use <em>AI</em>
        </h2>
        <Link className="text-link" to="/experience">
          Full experience <ArrowUpRight aria-hidden size={18} />
        </Link>
      </div>
      <div className="stories-body">
        <div
          className="story-selector"
          role="group"
          aria-label="Choose an internship"
        >
          {stories.map((story) => (
            <button
              type="button"
              key={story.company}
              aria-pressed={selected === story}
              aria-controls="story"
              onClick={() => setSelected(story)}
            >
              <story.icon size={22} aria-hidden />
              <span>
                {story.title}
                <small>{story.company}</small>
              </span>
            </button>
          ))}
        </div>
        <article id="story" aria-live="polite" aria-atomic="true">
          {job && (
            <small>
              {job.role} · {job.period}
            </small>
          )}
          <h3>{selected.question}</h3>
          <p>{selected.answer}</p>
          <p className="story-stack">{selected.stack}</p>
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
        <p className="lede">
          While studying computer science at RGIPT, I went from building AI
          agents for scriptwriting to helping people query databases in plain
          English. At Baker Hughes, I worked with scanned engineering reports,
          where a number’s position on the page can matter as much as its value.
        </p>
        <div className="profiles">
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
      <WorkStories experience={profile.experience} />
    </div>
  );
}
