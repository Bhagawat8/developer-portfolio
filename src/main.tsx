import { useEffect, useRef, useState } from "react";
import { createRoot } from "react-dom/client";
import {
  BrowserRouter,
  Link,
  NavLink,
  Navigate,
  Route,
  Routes,
  useLocation,
  useParams,
} from "react-router-dom";
import { useApi, type CaseStudy, type Profile, type Project } from "./api";
import { Skills } from "./Skills";
import {
  ArrowLeft,
  ArrowRight,
  ArrowUpRight,
  Braces,
  BrainCircuit,
  CodeXml,
  GitBranch,
  MapPin,
  Moon,
  Server,
  Sun,
} from "lucide-react";
import "@fontsource-variable/dm-sans/wght.css";
import "@fontsource/instrument-serif/latin-400-italic.css";
import "./style.css";
import {
  CopyEmailButton,
  EmailLink,
  ExternalLink,
  Eyebrow,
  Failure,
  github,
  linkedin,
  Print,
  ResumeLink,
} from "./Shared";
import AboutPage from "./AboutPage";
import WorkPage, { CompanyIcon, ProjectCard, ProjectCover } from "./WorkPage";

function ThemeButton() {
  const [dark, setDark] = useState(
    document.documentElement.dataset.theme === "dark",
  );
  function toggle() {
    const theme = dark ? "light" : "dark";
    document.documentElement.dataset.theme = theme;
    document
      .querySelector('meta[name="theme-color"]')
      ?.setAttribute("content", theme === "dark" ? "#100f23" : "#fffaf2");
    try {
      localStorage.setItem("bk-theme", theme);
    } catch {
      /* Storage is optional. */
    }
    setDark(!dark);
  }
  return (
    <button
      className="theme"
      onClick={toggle}
      aria-label={"Switch to " + (dark ? "light" : "dark") + " mode"}
      title={"Switch to " + (dark ? "light" : "dark") + " mode"}
    >
      {dark ? <Sun aria-hidden size={20} /> : <Moon aria-hidden size={20} />}
    </button>
  );
}

const specialties = [
  {
    title: "Machine learning & AI",
    icon: BrainCircuit,
    tools: "PyTorch · LangGraph · RAG · OCR",
    description:
      "I train and evaluate tabular and vision-language models in PyTorch and scikit-learn, and build LangGraph and RAG pipelines grounded in retrieved documents and deterministic rules.",
  },
  {
    title: "API development",
    icon: Braces,
    tools: "FastAPI · Django REST Framework · Postman",
    description:
      "I design REST endpoints with FastAPI and Django REST Framework, integrate self-hosted and cloud LLMs, and verify contracts, edge cases, and failure recovery with automated tests.",
  },
  {
    title: "Backend development",
    icon: Server,
    tools: "Java · Spring Boot · Python · Django · PostgreSQL · Redis · Docker",
    description:
      "I design schemas, optimize SQL queries, and build Java/Spring Boot, Python, and C#/.NET backend services. I use Redis and Airflow/Kafka queues to handle slow work asynchronously and package services with Docker.",
  },
];

function Home() {
  const profileReq = useApi<Profile>("/api/profile/");
  const projectsReq = useApi<Project[]>("/api/projects/");
  if (profileReq.result.state === "error")
    return <Failure retry={profileReq.retry} />;
  if (profileReq.result.state === "loading")
    return <p role="status">Loading profile…</p>;
  const profile = profileReq.result.data;
  const [first, ...last] = profile.name.split(" ");
  const featured =
    projectsReq.result.state === "ready"
      ? projectsReq.result.data.filter((project) => project.featured)
      : [];

  return (
    <div className="page home-page">
      <section className="intro-grid">
        <div className="bio">
          <Eyebrow>{profile.role}</Eyebrow>
          <h1>
            {first} <em>{last.join(" ")}.</em>
          </h1>
          <p>
            I build <strong>AI services, REST APIs, and backend systems</strong>{" "}
            that turn models into reliable software.
          </p>
          <p className="availability-line">
            <MapPin size={16} aria-hidden />
            <span>{profile.availability}</span>
          </p>
          <div className="actions">
            <Link className="btn primary" to="/work">
              Explore my work <ArrowRight size={18} aria-hidden />
            </Link>
            <ResumeLink />
            <EmailLink email={profile.email} label="Email" />
            <CopyEmailButton email={profile.email} />
            <ExternalLink href={profile.github}>
              GitHub <ArrowUpRight size={17} aria-hidden />
            </ExternalLink>
          </div>
        </div>
        <Print>
          <div
            className="home-art"
            role="img"
            aria-label="A smiling laptop and golden paper crane on a desk overlooking the city."
          />
        </Print>
      </section>

      <section className="home-section">
        <div className="section-title">
          <h2>
            Work <em>experience</em>
          </h2>
          <Link className="text-link" to="/experience">
            Full experience <ArrowRight size={18} aria-hidden />
          </Link>
        </div>
        <div className="experience-stack">
          {profile.experience.map((job) => (
            <Link
              key={job.company}
              to={"/experience#" + job.company.replaceAll(" ", "-")}
              className="role-preview"
            >
              <span className="role-top">
                <CompanyIcon company={job.company} />
                <span>{job.period}</span>
              </span>
              <h3>{job.company}</h3>
              <span className="job-role">
                {job.role} · {job.location}
              </span>
              <p className="takeaway">{job.summary ?? job.highlights[0]}</p>
              <Skills items={job.skills} />
            </Link>
          ))}
        </div>
      </section>

      {featured.length > 0 && (
        <section className="home-section">
          <div className="section-title">
            <h2>
              Featured <em>projects</em>
            </h2>
            <Link className="text-link" to="/work#projects">
              Browse selected projects{" "}
              <ArrowRight size={18} aria-hidden />
            </Link>
          </div>
          <div className="cards">
            {featured.map((project) => (
              <ProjectCard
                key={project.slug}
                project={project}
                wide={featured.length % 2 === 1 && project.slug === "seatrush"}
              />
            ))}
          </div>
        </section>
      )}

      <section className="home-section">
        <div className="section-title">
          <h2>
            Technical <em>skills</em>
          </h2>
          <ResumeLink />
        </div>
        <div className="trio">
          {specialties.map((skill) => (
            <article className="skill" key={skill.title}>
              <span className="symbol">
                <skill.icon aria-hidden size={25} />
              </span>
              <h3>{skill.title}</h3>
              <p className="tools">{skill.tools}</p>
              <p>{skill.description}</p>
            </article>
          ))}
        </div>
        <div className="skill-groups">
          {profile.skillGroups.map((group) => (
            <div className="skill-group" key={group.label}>
              <h3>{group.label}</h3>
              <Skills items={group.items} />
            </div>
          ))}
          <div className="skill-group additional">
            <h3>Additional coursework &amp; tooling</h3>
            <Skills items={profile.additionalSkills} />
          </div>
        </div>
      </section>
    </div>
  );
}

function Missing() {
  return (
    <section className="page">
      <p className="eyebrow">404</p>
      <h1>
        Page not found<em>.</em>
      </h1>
      <Link className="btn primary" to="/work">
        Browse projects
      </Link>
    </section>
  );
}

function Study() {
  const { slug } = useParams();
  const { state } = useLocation();
  const { result, retry } = useApi<CaseStudy>(
    "/api/projects/" + encodeURIComponent(slug || "") + "/",
  );
  const catalogReq = useApi<Project[]>("/api/projects/");

  if (result.state === "loading")
    return <p role="status">Loading case study…</p>;
  if (result.state === "error")
    return result.missing ? <Missing /> : <Failure retry={retry} />;
  const p = result.data;

  const catalog = catalogReq.result.state === "ready" ? catalogReq.result.data : [];
  const index = catalog.findIndex((item) => item.slug === p.slug);
  const prevProject = index > 0 ? catalog[index - 1] : null;
  const nextProject =
    index >= 0 && index < catalog.length - 1 ? catalog[index + 1] : null;

  return (
    <article className="page study">
      <Link
        className="text-link back"
        to={{
          pathname: "/work",
          search: state?.search ?? "",
          hash: "#" + p.slug,
        }}
      >
        <ArrowLeft size={18} aria-hidden /> Back to projects
      </Link>
      <div className="intro-grid">
        <div className="bio">
          <Eyebrow>
            {p.category}
            {p.period ? ` · ${p.period}` : ""}
          </Eyebrow>
          <h1>
            {p.title}
            <em>.</em>
          </h1>
          <p>{p.summary}</p>
          {p.outcome && <p className="outcome study-outcome">{p.outcome}</p>}
          <div className="actions">
            <ExternalLink className="btn primary" href={p.repository}>
              View source on GitHub <ArrowUpRight size={18} aria-hidden />
            </ExternalLink>
            {p.demo_url && (
              <ExternalLink className="btn ghost" href={p.demo_url}>
                Live demo <ArrowUpRight size={17} aria-hidden />
              </ExternalLink>
            )}
          </div>
        </div>
        <Print>
          <ProjectCover slug={p.slug} />
        </Print>
      </div>
      <div className="study-body">
        <aside>
          <h2>
            <CodeXml aria-hidden /> Built with
          </h2>
          <Skills items={[...new Set([...p.stack, ...p.skills])]} />
        </aside>
        <div>
          {p.contribution_details && (
            <>
              <section className="prose">
                <h2>My contribution</h2>
                <p>{p.contribution_details.contribution}</p>
              </section>
              <section className="prose">
                <h2>{p.contribution_details.verification_label}</h2>
                <p>{p.contribution_details.verification}</p>
              </section>
            </>
          )}
          {p.pipeline.length > 0 && (
            <section className="prose pipeline-section">
              <h2>
                <GitBranch aria-hidden size={22} /> System architecture flow
              </h2>
              <ol className="pipeline" aria-label="System pipeline stages">
                {p.pipeline.map((step) => (
                  <li key={step}>{step}</li>
                ))}
              </ol>
            </section>
          )}
          {p.highlights.length > 0 && (
            <section className="prose">
              <h2>Project highlights</h2>
              <ul className="contributions">
                {p.highlights.map((point) => (
                  <li key={point}>{point}</li>
                ))}
              </ul>
            </section>
          )}
          <div className="design-sections">
            {[
              ["The problem", p.problem],
              ["How it works", p.approach],
              ["Limitations & trade-offs", p.limitation],
            ].map(([heading, copy]) => (
              <section className="prose" key={heading}>
                <h2>{heading}</h2>
                <p>{copy}</p>
              </section>
            ))}
          </div>
        </div>
      </div>
      {(prevProject || nextProject) && (
        <nav className="study-pager" aria-label="Case study navigation">
          {prevProject ? (
            <Link className="text-link" to={"/work/" + prevProject.slug}>
              <ArrowLeft size={17} aria-hidden /> {prevProject.title}
            </Link>
          ) : (
            <span />
          )}
          {nextProject && (
            <Link className="text-link" to={"/work/" + nextProject.slug}>
              {nextProject.title} <ArrowRight size={17} aria-hidden />
            </Link>
          )}
        </nav>
      )}
    </article>
  );
}

function Experience() {
  const { result, retry } = useApi<Profile>("/api/profile/");
  const { hash } = useLocation();
  useEffect(() => {
    if (hash && result.state === "ready")
      document.getElementById(hash.slice(1))?.scrollIntoView();
  }, [hash, result.state]);
  if (result.state === "error") return <Failure retry={retry} />;
  if (result.state === "loading")
    return <p role="status">Loading experience…</p>;
  const profile = result.data;
  return (
    <section className="page">
      <Link className="text-link back" to="/work">
        <ArrowLeft size={18} aria-hidden /> Back to work
      </Link>
      <div className="section-title">
        <h1>
          My <em>experience.</em>
        </h1>
        <div className="actions inline-actions">
          <EmailLink email={profile.email} label="Email" />
          <ResumeLink />
        </div>
      </div>
      <p className="lede">
        Three internships working on engineering document extraction,
        natural-language SQL analytics, and AI-assisted media workflows.
      </p>
      {profile.experience.map((job) => (
        <article
          className="job"
          key={job.company}
          id={job.company.replaceAll(" ", "-")}
        >
          <div className="job-meta">
            <CompanyIcon company={job.company} />
            <p>{job.period}</p>
            <span>{job.location}</span>
          </div>
          <div>
            <h2>{job.company}</h2>
            <p className="job-role">{job.role}</p>
            <Skills items={job.skills} />
            <ul className="contributions">
              {job.highlights.map((point) => (
                <li key={point}>{point}</li>
              ))}
            </ul>
          </div>
        </article>
      ))}
    </section>
  );
}

function About() {
  const { result, retry } = useApi<Profile>("/api/profile/");
  if (result.state === "error") return <Failure retry={retry} />;
  if (result.state === "loading") return <p role="status">Loading profile…</p>;
  return <AboutPage profile={result.data} />;
}

function App() {
  const { pathname } = useLocation();
  const main = useRef<HTMLElement>(null);
  const previous = useRef(pathname);
  useEffect(() => {
    const title =
      pathname === "/work"
        ? "Work"
        : pathname.startsWith("/work/")
          ? "Case study"
          : pathname === "/about"
            ? "About"
            : pathname === "/experience"
              ? "Experience"
              : "AI Engineer and Backend";
    document.title = "Bhagawat Karhale · " + title;
    if (previous.current !== pathname) {
      window.scrollTo(0, 0);
      main.current?.focus({ preventScroll: true });
      previous.current = pathname;
    }
  }, [pathname]);
  return (
    <>
      <a className="skip" href="#content">
        Skip to content
      </a>
      <header>
        <div className="shell nav">
          <Link to="/" className="brand" aria-label="Bhagawat Karhale home">
            <img src="/mark.svg" width="32" height="32" alt="" />
            <span>Bhagawat Karhale</span>
          </Link>
          <nav aria-label="Main navigation">
            <NavLink to="/">Home</NavLink>
            <NavLink
              className={pathname.startsWith("/work") ? "active" : undefined}
              to="/work"
            >
              Work
            </NavLink>
            <NavLink to="/experience">Experience</NavLink>
            <NavLink to="/about">About</NavLink>
            <ThemeButton />
          </nav>
        </div>
      </header>
      <main ref={main} tabIndex={-1} id="content" className="shell">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/work" element={<WorkPage />} />
          <Route path="/work/:slug" element={<Study />} />
          <Route path="/experience" element={<Experience />} />
          <Route path="/about" element={<About />} />
          <Route path="/lab" element={<Navigate to="/work" replace />} />
          <Route path="*" element={<Missing />} />
        </Routes>
      </main>
      <footer>
        <div className="shell foot">
          <span>Bhagawat Karhale</span>
          <div>
            <EmailLink />
            <ResumeLink />
            <ExternalLink href={github}>
              GitHub <ArrowUpRight size={16} aria-hidden />
            </ExternalLink>
            <ExternalLink href={linkedin}>
              LinkedIn <ArrowUpRight size={16} aria-hidden />
            </ExternalLink>
            <a href="/api/profile/" target="_blank" rel="noopener noreferrer">
              API JSON <ArrowUpRight size={16} aria-hidden />
            </a>
          </div>
        </div>
      </footer>
    </>
  );
}

createRoot(document.getElementById("root")!).render(
  <BrowserRouter>
    <App />
  </BrowserRouter>,
);
