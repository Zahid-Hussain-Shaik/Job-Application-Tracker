import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { CalendarClock, Plus, Search, Trash2 } from "lucide-react";
import { useMemo, useState } from "react";
import {
  createApplication,
  deleteApplication,
  getAnalytics,
  listApplications,
  updateApplication,
} from "../api/client.js";
import { AnalyticsChart } from "../components/AnalyticsChart.jsx";
import { StatCard } from "../components/StatCard.jsx";

const emptyForm = {
  company_name: "",
  role: "",
  job_link: "",
  location: "",
  salary: "",
  status: "applied",
  notes: "",
  applied_date: new Date().toISOString().slice(0, 10),
  follow_up_date: "",
};

export function DashboardPage() {
  const queryClient = useQueryClient();
  const [filters, setFilters] = useState({
    search: "",
    status: "",
    sort_by: "applied_date",
    sort_order: "desc",
    page: 1,
    size: 8,
  });
  const [form, setForm] = useState(emptyForm);
  const [editingId, setEditingId] = useState(null);

  const params = useMemo(
    () => ({ ...filters, status: filters.status || undefined }),
    [filters],
  );
  const applications = useQuery({
    queryKey: ["applications", params],
    queryFn: () => listApplications(params),
  });
  const analytics = useQuery({ queryKey: ["analytics"], queryFn: getAnalytics });

  const saveMutation = useMutation({
    mutationFn: () => {
      const payload = {
        ...form,
        job_link: form.job_link || null,
        salary: form.salary || null,
        follow_up_date: form.follow_up_date || null,
      };
      return editingId ? updateApplication(editingId, payload) : createApplication(payload);
    },
    onSuccess: () => {
      setForm(emptyForm);
      setEditingId(null);
      queryClient.invalidateQueries({ queryKey: ["applications"] });
      queryClient.invalidateQueries({ queryKey: ["analytics"] });
    },
  });

  const deleteMutation = useMutation({
    mutationFn: deleteApplication,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["applications"] });
      queryClient.invalidateQueries({ queryKey: ["analytics"] });
    },
  });

  const rows = applications.data?.items || [];
  const summary = analytics.data;

  const edit = (item) => {
    setEditingId(item.id);
    setForm({
      ...item,
      salary: item.salary || "",
      follow_up_date: item.follow_up_date || "",
      job_link: item.job_link || "",
      notes: item.notes || "",
      location: item.location || "",
    });
  };

  return (
    <main className="mx-auto grid max-w-7xl gap-6 px-4 py-6 lg:grid-cols-[360px_1fr]">
      <section className="space-y-6">
        <div className="grid grid-cols-2 gap-3">
          <StatCard label="Total" value={summary?.total_applications ?? "-"} tone="brand" />
          <StatCard label="Interviews" value={summary?.interview_count ?? "-"} tone="leaf" />
          <StatCard label="Rejected" value={summary?.rejected_count ?? "-"} tone="coral" />
          <StatCard label="Offers" value={summary?.offers_count ?? "-"} tone="gold" />
        </div>

        <form
          className="rounded-lg bg-white p-5 shadow-soft"
          onSubmit={(event) => {
            event.preventDefault();
            saveMutation.mutate();
          }}
        >
          <div className="mb-4 flex items-center justify-between">
            <h2 className="text-lg font-semibold">{editingId ? "Edit application" : "Add application"}</h2>
            <CalendarClock size={20} className="text-brand" />
          </div>
          <div className="grid gap-3">
            <input className="input" placeholder="Company name" value={form.company_name} onChange={(e) => setForm({ ...form, company_name: e.target.value })} required />
            <input className="input" placeholder="Role" value={form.role} onChange={(e) => setForm({ ...form, role: e.target.value })} required />
            <input className="input" placeholder="Job link" value={form.job_link} onChange={(e) => setForm({ ...form, job_link: e.target.value })} />
            <input className="input" placeholder="Location" value={form.location} onChange={(e) => setForm({ ...form, location: e.target.value })} />
            <input className="input" placeholder="Salary" value={form.salary} onChange={(e) => setForm({ ...form, salary: e.target.value })} />
            <select className="input" value={form.status} onChange={(e) => setForm({ ...form, status: e.target.value })}>
              {["applied", "interview", "rejected", "offer", "accepted", "withdrawn"].map((status) => (
                <option key={status} value={status}>{status}</option>
              ))}
            </select>
            <div className="grid grid-cols-2 gap-3">
              <input className="input" type="date" value={form.applied_date} onChange={(e) => setForm({ ...form, applied_date: e.target.value })} required />
              <input className="input" type="date" value={form.follow_up_date} onChange={(e) => setForm({ ...form, follow_up_date: e.target.value })} />
            </div>
            <textarea className="input min-h-24" placeholder="Notes" value={form.notes} onChange={(e) => setForm({ ...form, notes: e.target.value })} />
          </div>
          <button className="primary-button mt-4 w-full" disabled={saveMutation.isPending}>
            <Plus size={18} />
            {saveMutation.isPending ? "Saving..." : editingId ? "Update application" : "Add application"}
          </button>
        </form>
      </section>

      <section className="space-y-6">
        <AnalyticsChart data={summary?.monthly_statistics || []} />

        <div className="rounded-lg bg-white p-5 shadow-soft">
          <div className="mb-4 grid gap-3 md:grid-cols-[1fr_160px_160px]">
            <label className="relative">
              <Search className="absolute left-3 top-2.5 text-slate-400" size={18} />
              <input
                className="input pl-10"
                placeholder="Search company, role, location"
                value={filters.search}
                onChange={(e) => setFilters({ ...filters, search: e.target.value, page: 1 })}
              />
            </label>
            <select className="input" value={filters.status} onChange={(e) => setFilters({ ...filters, status: e.target.value, page: 1 })}>
              <option value="">All statuses</option>
              {["applied", "interview", "rejected", "offer", "accepted", "withdrawn"].map((status) => (
                <option key={status} value={status}>{status}</option>
              ))}
            </select>
            <select className="input" value={filters.sort_by} onChange={(e) => setFilters({ ...filters, sort_by: e.target.value })}>
              <option value="applied_date">Applied date</option>
              <option value="company_name">Company</option>
              <option value="role">Role</option>
              <option value="status">Status</option>
            </select>
          </div>

          <div className="overflow-x-auto">
            <table className="min-w-full text-left text-sm">
              <thead className="bg-slate-50 text-slate-600">
                <tr>
                  <th className="px-3 py-3">Company</th>
                  <th className="px-3 py-3">Role</th>
                  <th className="px-3 py-3">Status</th>
                  <th className="px-3 py-3">Applied</th>
                  <th className="px-3 py-3">Follow-up</th>
                  <th className="px-3 py-3"></th>
                </tr>
              </thead>
              <tbody>
                {applications.isLoading && (
                  <tr><td className="px-3 py-6 text-slate-500" colSpan="6">Loading applications...</td></tr>
                )}
                {rows.map((item) => (
                  <tr key={item.id} className="border-t border-slate-100 hover:bg-slate-50">
                    <td className="px-3 py-3 font-semibold">{item.company_name}</td>
                    <td className="px-3 py-3">{item.role}</td>
                    <td className="px-3 py-3"><span className="status-pill">{item.status}</span></td>
                    <td className="px-3 py-3">{item.applied_date}</td>
                    <td className="px-3 py-3">{item.follow_up_date || "-"}</td>
                    <td className="px-3 py-3">
                      <div className="flex justify-end gap-2">
                        <button className="small-button" onClick={() => edit(item)}>Edit</button>
                        <button className="danger-button" title="Delete" onClick={() => deleteMutation.mutate(item.id)}>
                          <Trash2 size={16} />
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </section>
    </main>
  );
}

