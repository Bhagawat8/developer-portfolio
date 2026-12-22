import { useLayoutEffect, useRef } from "react";
import { Link, useLocation, useSearchParams } from "react-router-dom";
import {
  ArrowDown,
  ArrowRight,
  ArrowUpRight,
  BriefcaseBusiness,
  Database,
  Film,
  Plus,
  ScanText,
  Search,
  X,
} from "lucide-react";
import { useApi, type Profile, type Project } from "./api";
import {
  ExternalLink,
  Eyebrow,
  Failure,
  github,
  Print,
  ResumeLink,
} from "./Shared";
import "./work.css";
import { Skills } from "./Skills";

const internships: Record<string, { icon: typeof Film; summary: string }> = {
  "Baker Hughes": {
    icon: ScanText,
    summary:
      "Extracted 200+ fields from 10+ types of engineering and manufacturing documents.",
  },
  "123 of AI": {
    icon: Database,
    summary:
      "Built an analytics tool that turns plain English questions into PostgreSQL queries.",
  },
  "Prodigal AI": {
    icon: Film,
    summary:
      "Connected AI agents to outline, write and review podcast and film scripts.",
  },
};

export function CompanyIcon({ company }: { company: string }) {
  const Icon = internships[company]?.icon ?? BriefcaseBusiness;
  return (
    <span className="symbol">
      <Icon size={25} aria-hidden />
    </span>
  );
}

function History() {
  const { result, retry } = useApi<Profile>("/api/profile/");
  return (
    <section className="history" aria-labelledby="history-title">
      <div className="section-title">
        <h2 id="history-title">Experience</h2>
        <Link className="text-link" to="/experience">
          Full experience <ArrowUpRight aria-hidden size={18} />
        </Link>
      </div>
      {result.state === "ready" ? (
        <div className="trio">
          {result.data.experience.map((job) => (
            <details key={job.company} className="role-card">
              <summary>
                <span className="role-top">
                  <CompanyIcon company={job.company} />
                  <span>{job.period}</span>
                  <Plus aria-hidden className="expand" size={21} />
                </span>
                <strong>{job.company}</strong>
                <span className="job-role">{job.role}</span>
                <span className="takeaway">
                  {job.summary ??
                    internships[job.company]?.summary ??
                    job.highlights[0]}
                </span>
              </summary>
              <div className="role-details">
                <p>{job.location}</p>
                <Skills items={job.skills} />
                <ul className="contributions">
                  {job.highlights.map((point) => (
                    <li key={point}>{point}</li>
                  ))}
                </ul>
              </div>
            </details>
          ))}
        </div>
      ) : result.state === "error" ? (
        <Failure retry={retry} />
      ) : (
        <p role="status">Loading experience…</p>
      )}
    </section>
  );
}

const topics = [
  { id: "all", label: "All projects" },
  { id: "backend", label: "Backend & APIs" },
  { id: "ml", label: "AI & ML" },
  { id: "algorithms", label: "Algorithms" },
];

export function ProjectCover({
  slug,
  lazy = false,
}: {
  slug: string;
  lazy?: boolean;
}) {
  return (
    <img
      src={"/projects/" + slug + ".webp"}
      alt=""
      className="project-cover"
      loading={lazy ? "lazy" : "eager"}
    />
  );
}

export function ProjectCard({
  project,
  wide = false,
}: {
  project: Project;
  wide?: boolean;
}) {
  const { search } = useLocation();
  const {
    slug,
    title,
    category,
    summary,
    stack,
    repository,
    demo_url,
    outcome,
    period,
  } = project;
  const query = new URLSearchParams(search).get("q")?.trim().toLowerCase();
  const matchedSkills = query
    ? project.skills.filter((skill) => skill.toLowerCase().includes(query))
    : [];
  return (
    <article
      id={slug}
      className={wide ? "project flagship" : "project"}
      tabIndex={-1}
    >
      <ProjectCover slug={slug} lazy />
      <div className="card-text">
        <div className="card-meta">
          <span className="category">{category}</span>
          {period && <span className="period">{period}</span>}
        </div>
        <h3>{title}</h3>
        <p>{summary}</p>
        {outcome && <p className="outcome">{outcome}</p>}
        <ul className="chips" aria-label="Technologies">
          {[...new Set([...stack, ...matchedSkills])].map((technology) => (
            <li key={technology}>{technology}</li>
          ))}
        </ul>
        <div className="project-links">
          <Link
            className="text-link read"
            to={"/work/" + slug}
            state={{ search }}
            aria-label={"Read " + title + " case study"}
          >
            Read case study <ArrowRight size={17} aria-hidden />
          </Link>
          <div className="project-ext-links">
            {demo_url && (
              <ExternalLink
                className="text-link"
                href={demo_url}
                aria-label={title + " live demo"}
              >
                Live demo <ArrowUpRight size={16} aria-hidden />
              </ExternalLink>
            )}
            <ExternalLink
              className="text-link"
              href={repository}
              aria-label={title + " on GitHub"}
            >
              GitHub <ArrowUpRight size={16} aria-hidden />
            </ExternalLink>
          </div>
        </div>
      </div>
    </article>
  );
}

function ProjectGallery() {
  const [params, setParams] = useSearchParams();
  const query = params.get("q") || "";
  const topic =
    topics.find((item) => item.id === params.get("topic")) ?? topics[0];
  const { result, retry } = useApi<Project[]>(
    "/api/projects/" +
      (query.trim() ? "?q=" + encodeURIComponent(query.trim()) : ""),
  );
  const matches =
    result.state === "ready"
      ? result.data.filter(
          (project) =>
            topic.id === "all" || project.topics.includes(topic.id),
        )
      : [];
  const showTiered = topic.id === "all" && !query.trim();
  const featured = showTiered ? matches.filter((p) => p.featured) : [];
  const additional = showTiered ? matches.filter((p) => !p.featured) : matches;

  const { hash } = useLocation();
  const searchInput = useRef<HTMLInputElement>(null);

  // A return link from a case study has to wait for the catalogue to render.
  useLayoutEffect(() => {
    if (!hash || result.state !== "ready") return;
    const target = document.getElementById(hash.slice(1));
    if (target) {
      target.scrollIntoView({ block: "start" });
      target.focus({ preventScroll: true });
    }
  }, [hash, result.state]);

  function filter(text: string, area: string) {
    const next = new URLSearchParams();
    if (text) next.set("q", text);
    if (area !== "all") next.set("topic", area);
    setParams(next, { replace: true });
  }
  return (
    <section
      id="projects"
      className="gallery"
      tabIndex={-1}
      aria-labelledby="projects-title"
    >
      <div className="section-title">
        <h2 id="projects-title">
          GitHub <em>projects</em>
        </h2>
        <ExternalLink className="text-link" href={github}>
          @Bhagawat8 <ArrowUpRight size={18} aria-hidden />
        </ExternalLink>
      </div>
      <div className="filters">
        <div
          role="group"
          aria-label="Filter projects by topic"
          className="topics"
        >
          {topics.map(({ id, label }) => (
            <button
              type="button"
              key={id}
              aria-pressed={topic.id === id}
              onClick={() => filter(query, id)}
            >
              {label}
            </button>
          ))}
        </div>
        <div className="search">
          <Search size={19} aria-hidden />
          <input
            id="search"
            type="search"
            aria-label="Find a project"
            ref={searchInput}
            placeholder="Search projects or tools"
            value={query}
            onChange={(e) => filter(e.target.value, topic.id)}
          />
          {query && (
            <button
              className="clear"
              aria-label="Clear search"
              onClick={() => {
                filter("", topic.id);
                searchInput.current?.focus();
              }}
            >
              <X aria-hidden size={19} />
            </button>
          )}
        </div>
      </div>
      <div className="results">
        <p className="sr-only" role="status">
          {result.state === "ready"
            ? matches.length + (matches.length === 1 ? " result" : " results")
            : ""}
        </p>
        {result.state === "loading" ? (
          <p role="status" className="loading">
            Searching…
          </p>
        ) : result.state === "error" ? (
          <Failure retry={retry} />
        ) : matches.length ? (
          showTiered ? (
            <div className="tiered-projects">
              <div className="tier-group">
                <h3 className="tier-heading">Featured case studies</h3>
                <div className="cards">
                  {featured.map((project) => (
                    <ProjectCard
                      key={project.slug}
                      project={project}
                      wide={featured.length % 2 === 1 && project.slug === "seatrush"}
                    />
                  ))}
                </div>
              </div>
              <div className="tier-group">
                <h3 className="tier-heading">More projects</h3>
                <div className="cards">
                  {additional.map((project) => (
                    <ProjectCard key={project.slug} project={project} />
                  ))}
                </div>
              </div>
            </div>
          ) : (
            <div className="cards">
              {matches.map((project) => (
                <ProjectCard key={project.slug} project={project} />
              ))}
            </div>
          )
        ) : (
          <div className="notice">
            No projects match {query ? "“" + query + "”" : "these filters"}
            {topic.id !== "all" ? " in " + topic.label : ""}.{" "}
            <button
              onClick={() => {
                filter("", "all");
                searchInput.current?.focus();
              }}
            >
              Reset filters
            </button>
          </div>
        )}
      </div>
    </section>
  );
}

export default function WorkPage() {
  return (
    <div className="page work-page">
      <section className="intro-grid">
        <div className="bio">
          <Eyebrow>Experience &amp; projects</Eyebrow>
          <h1>
            Selected <em>work.</em>
          </h1>
          <p>
            Explore what I built across <strong>three internships</strong> and{" "}
            <strong>eleven of my top GitHub projects</strong>, including a
            full-stack event ticketing platform, multi-agent support systems,
            document AI pipelines, and Django REST APIs.
          </p>
          <div className="actions">
            <a className="btn primary" href="#projects">
              Browse projects <ArrowDown aria-hidden size={18} />
            </a>
            <ResumeLink />
          </div>
        </div>
        <Print>
          <div
            className="work-art"
            role="img"
            aria-label="A golden paper crane flying from an open folder of projects above the city."
          />
        </Print>
      </section>
      <History />
      <ProjectGallery />
      <div className="next">
        <Link to="/about" className="text-link">
          More about me <ArrowRight aria-hidden size={18} />
        </Link>
        <a className="text-link" href="#content">
          Back to top ↑
        </a>
      </div>
    </div>
  );
}
