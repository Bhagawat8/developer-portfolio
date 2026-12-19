import { useEffect, useState } from "react";

export type Profile = {
  name: string;
  role: string;
  skills: string[];
  additionalSkills: string[];
  technicalSkills: string[];
  github: string;
  linkedin: string;
  leetcode: string;
  education: {
    degree: string;
    institution: string;
    period: string;
  };
  certifications: {
    title: string;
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
  repository: string;
};
export type CaseStudy = Project & {
  problem: string;
  approach: string;
  limitation: string;
  highlights: string[];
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
