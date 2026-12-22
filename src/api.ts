import { useEffect, useState } from "react";

export type SkillGroup = {
  label: string;
  items: string[];
};

export type Profile = {
  name: string;
  role: string;
  availability: string;
  location: string;
  email: string;
  skills: string[];
  skillGroups: SkillGroup[];
  additionalSkills: string[];
  technicalSkills: string[];
  github: string;
  linkedin: string;
  leetcode: string;
  education: {
    degree: string;
    institution: string;
    note?: string;
    url?: string;
    period: string;
  };
  certifications: {
    title: string;
    kind?: string;
    issuer: string;
    date: string;
    url: string;
  }[];
  experience: {
    company: string;
    skills: string[];
    role: string;
    period: string;
    location: string;
    summary?: string;
    highlights: string[];
  }[];
};

export type Project = {
  slug: string;
  title: string;
  category: string;
  summary: string;
  stack: string[];
  skills: string[];
  topics: string[];
  outcome: string;
  period: string;
  featured: boolean;
  repository: string;
  demo_url: string;
};

export type CaseStudy = Project & {
  problem: string;
  approach: string;
  limitation: string;
  highlights: string[];
  pipeline: string[];
  contribution_details?: {
    contribution: string;
    verification_label: string;
    verification: string;
  } | null;
};

type Resource<T> =
  | { state: "loading" }
  | { state: "error"; missing: boolean }
  | { state: "ready"; data: T };

export function useApi<T>(url: string) {
  const [attempt, retry] = useState(0);
  const [response, setResponse] = useState<{
    url: string;
    result: Resource<T>;
  }>({
    url,
    result: { state: "loading" },
  });
  useEffect(() => {
    const controller = new AbortController();
    const update = (result: Resource<T>) => {
      if (!controller.signal.aborted) setResponse({ url, result });
    };
    update({ state: "loading" });
    (async () => {
      try {
        const res = await fetch(url, { signal: controller.signal });
        if (!res.ok)
          return update({ state: "error", missing: res.status === 404 });
        update({ state: "ready", data: await res.json() });
      } catch {
        update({ state: "error", missing: false });
      }
    })();
    return () => controller.abort();
  }, [url, attempt]);
  const result: Resource<T> =
    response.url === url ? response.result : { state: "loading" };
  return { result, retry: () => retry((n) => n + 1) };
}
