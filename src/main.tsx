import { ExternalLink } from "./Shared";
import { useEffect, useRef, useState, type FormEvent } from "react";
import { createRoot } from "react-dom/client";
import {
  BrowserRouter,
  Link,
  NavLink,
  Route,
  Routes,
  useLocation,
  useParams,
} from "react-router-dom";
import { useApi, type Profile, type CaseStudy } from "./api";
import Surface from "./Surface";
import { Skills } from "./Skills";
import {
  ArrowLeft,
  ArrowRight,
  ArrowUpRight,
  Braces,
  BrainCircuit,
  CodeXml,
  Moon,
  Play,
  Server,
  Sun,
  Terminal,
} from "lucide-react";
import "@fontsource-variable/dm-sans/wght.css";
import "@fontsource/instrument-serif/latin-400-italic.css";
import "./style.css";
import {
  Eyebrow,
  Failure,
  github,
  linkedin,
  Print,
  ResumeLink,
} from "./Shared";
import AboutPage from "./AboutPage";
import WorkPage, { CompanyIcon, ProjectCover } from "./WorkPage";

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
    title: "Backend development",
    icon: Server,
    tools: "Python · Django · SQL · Docker",
    description:
      "I design database schemas, write SQL queries and build backend services in Python. I use Redis to cache data and move slow tasks to background workers, then package services with Docker.",
  },
  {
    title: "Machine learning",
    icon: BrainCircuit,
    tools: "PyTorch · scikit-learn · LangChain",
    description:
      "I prepare data with pandas and NumPy, train models with scikit-learn and fine-tune neural networks in PyTorch. I use LangChain and LangGraph to build AI agents that retrieve information from documents.",
  },
  {
    title: "API development",
    icon: Braces,
    tools: "FastAPI · Django REST Framework · Postman",
    description:
      "I build REST APIs with FastAPI and Django REST Framework and integrate LLM APIs into applications. I use Postman to test authentication, access permissions and how endpoints handle invalid requests.",
  },
];

function Home() {
  const { result, retry } = useApi<Profile>("/api/profile/");
  if (result.state === "error") return <Failure retry={retry} />;
  if (result.state === "loading") return <p role="status">Loading profile…</p>;
  const [first, ...last] = result.data.name.split(" ");
  return (
    <div className="page home-page">
      <section className="intro-grid">
        <div className="bio">
          <Eyebrow>{result.data.role}</Eyebrow>
          <h1>
            {first} <em>{last.join(" ")}.</em>
          </h1>
          <p>
            I build <strong>backend services and REST APIs</strong> that turn
            machine learning models into tools people can use.
          </p>
          <div className="actions">
            <Link className="btn primary" to="/work">
              Explore my work <ArrowRight size={18} aria-hidden />
            </Link>
            <ExternalLink href={result.data.github}>
              GitHub <ArrowUpRight size={17} aria-hidden />
            </ExternalLink>
            <Link to="/about">
              About me <ArrowRight size={17} aria-hidden />
            </Link>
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
      <section>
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
        <Skills items={result.data.technicalSkills} />
      </section>
      <section className="playground">
        <div>
          <h2>
            Under the <em>hood</em>
          </h2>
          <p className="lede">
            I drew this knot in the browser with TypeScript and Canvas. Move the
            slider to see how its curves fit together in 3D.
          </p>
          <p className="lede">
            I’ve used OpenAI Codex, Claude Code and Google Antigravity for
            software development. Here, I used Codex to connect React to Django
            REST Framework and test the search API.
          </p>
          <Link className="text-link" to="/lab">
            Try the API Lab <ArrowRight size={18} aria-hidden />
          </Link>
        </div>
        <Surface />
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
      <Link className="btn" to="/work">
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
  if (result.state === "loading")
    return <p role="status">Loading case study…</p>;
  if (result.state === "error")
    return result.missing ? <Missing /> : <Failure retry={retry} />;
  const p = result.data;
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
          <Eyebrow>{p.category}</Eyebrow>
          <h1>
            {p.title}
            <em>.</em>
          </h1>
          <p>{p.summary}</p>
          <div className="actions">
            <ExternalLink className="btn primary" href={p.repository}>
              View source on GitHub <ArrowUpRight size={18} aria-hidden />
            </ExternalLink>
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
          <details className="design-notes">
            <summary>Design decisions and limitations</summary>
            {[
              ["The problem", p.problem],
              ["How it works", p.approach],
              ["Limitations", p.limitation],
            ].map(([heading, copy]) => (
              <section className="prose" key={heading}>
                <h2>{heading}</h2>
                <p>{copy}</p>
              </section>
            ))}
          </details>
        </div>
      </div>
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
  return (
    <section className="page">
      <Link className="text-link back" to="/work">
        <ArrowLeft size={18} aria-hidden /> Back to work
      </Link>
      <div className="section-title">
        <h1>
          My <em>experience.</em>
        </h1>
        <ResumeLink />
      </div>
      <p className="lede">
        Three internships working on engineering documents, natural-language
        analytics and AI-assisted media production.
      </p>
      {result.data.experience.map((job) => (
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

function Lab() {
  const [resource, setResource] = useState("projects"),
    [query, setQuery] = useState(""),
    [busy, setBusy] = useState(false);
  const [response, setResponse] = useState<{
    body: string;
    meta: string;
    path: string;
  } | null>(null);
  const active = useRef<AbortController | null>(null);
  useEffect(() => () => active.current?.abort(), []);
  const path =
    resource === "profile"
      ? "/api/profile/"
      : "/api/projects/" +
        (query.trim() ? "?q=" + encodeURIComponent(query.trim()) : "");
  async function run(e: FormEvent) {
    e.preventDefault();
    const controller = new AbortController();
    active.current?.abort();
    active.current = controller;
    setBusy(true);
    const start = performance.now();
    try {
      const res = await fetch(path, {
        signal: controller.signal,
        cache: "no-store",
      });
      const data = await res.json();
      if (!controller.signal.aborted)
        setResponse({
          path,
          body: JSON.stringify(data, null, 2),
          meta:
            res.status +
            " " +
            res.statusText +
            " · " +
            Math.round(performance.now() - start) +
            " ms",
        });
    } catch {
      if (!controller.signal.aborted)
        setResponse({
          path,
          meta: "Request failed",
          body: "The API did not return JSON. Check the connection and run the request again.",
        });
    } finally {
      if (!controller.signal.aborted) setBusy(false);
    }
  }
  return (
    <section className="page">
      <Eyebrow>Django REST Framework</Eyebrow>
      <h1>
        API <em>Lab.</em>
      </h1>
      <p className="lede">
        Send a request to the backend that powers this portfolio. Try searching
        for “Chroma” to find the project that uses it.
      </p>
      <div className="lab">
        <form onSubmit={run}>
          <h2>
            <Braces aria-hidden />
            Request
          </h2>
          <label className="field" htmlFor="resource">
            Resource
          </label>
          <select
            id="resource"
            value={resource}
            onChange={(e) => setResource(e.target.value)}
          >
            <option value="projects">Projects</option>
            <option value="profile">Profile</option>
          </select>
          {resource === "projects" && (
            <>
              <label className="field" htmlFor="query">
                Search term (optional)
              </label>
              <input
                id="query"
                value={query}
                placeholder="e.g. Chroma"
                onChange={(e) => setQuery(e.target.value)}
              />
            </>
          )}
          <code className="request-path">GET {path}</code>
          <button className="btn primary" disabled={busy}>
            <Play size={16} fill="currentColor" aria-hidden />{" "}
            {busy ? "Sending…" : "Run request"}
          </button>
        </form>
        <div className="console">
          <div className="console-top">
            <h2>
              <Terminal aria-hidden />
              Response
            </h2>
            <span role="status">
              {busy ? "Pending" : response?.meta || "Ready"}
            </span>
          </div>
          {response && (
            <code className="response-path">GET {response.path}</code>
          )}
          <pre tabIndex={0} aria-label="JSON response">
            {response?.body || "Run a request to see the JSON response."}
          </pre>
        </div>
      </div>
    </section>
  );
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
              : pathname === "/lab"
                ? "API Lab"
                : "Software developer";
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
              className={pathname === "/experience" ? "active" : undefined}
              to="/work"
            >
              Work
            </NavLink>
            <NavLink to="/about">About</NavLink>
            <NavLink to="/lab">API Lab</NavLink>
            <ThemeButton />
          </nav>
        </div>
      </header>
      <main ref={main} tabIndex={-1} id="content" className="shell">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/work" element={<WorkPage />} />
          <Route path="/work/:slug" element={<Study />} />
          <Route path="/about" element={<About />} />
          <Route path="/experience" element={<Experience />} />
          <Route path="/lab" element={<Lab />} />
          <Route path="*" element={<Missing />} />
        </Routes>
      </main>
      <footer>
        <div className="shell foot">
          <span>Bhagawat Karhale</span>
          <div>
            <ResumeLink />
            <ExternalLink href={github}>
              GitHub <ArrowUpRight size={16} aria-hidden />
            </ExternalLink>
            <ExternalLink href={linkedin}>
              LinkedIn <ArrowUpRight size={16} aria-hidden />
            </ExternalLink>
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
