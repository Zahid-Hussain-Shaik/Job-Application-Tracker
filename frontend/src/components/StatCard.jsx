const tones = {
  brand: "border-brand text-brand",
  leaf: "border-leaf text-leaf",
  coral: "border-coral text-coral",
  gold: "border-amber-500 text-amber-600",
};

export function StatCard({ label, value, tone }) {
  return (
    <article className={`rounded-lg border-l-4 bg-white p-4 shadow-soft ${tones[tone]}`}>
      <p className="text-sm font-medium text-slate-500">{label}</p>
      <p className="mt-2 text-3xl font-bold">{value}</p>
    </article>
  );
}

