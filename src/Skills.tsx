export function Skills({ items }: { items: string[] }) {
  return (
    <ul className="chips" aria-label="Skills">
      {items.map((name) => (
        <li key={name}>{name}</li>
      ))}
    </ul>
  );
}
