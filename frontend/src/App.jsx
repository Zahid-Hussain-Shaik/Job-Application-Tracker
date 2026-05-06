import { BriefcaseBusiness, LogOut } from "lucide-react";
import { useEffect } from "react";
import { setAuthToken } from "./api/client.js";
import { AuthPage } from "./pages/AuthPage.jsx";
import { DashboardPage } from "./pages/DashboardPage.jsx";

export function App({ token, onLogin, onLogout }) {
  useEffect(() => {
    setAuthToken(token);
  }, [token]);

  if (!token) {
    return <AuthPage onLogin={onLogin} />;
  }

  return (
    <div className="min-h-screen bg-mist text-ink">
      <header className="sticky top-0 z-10 border-b border-slate-200 bg-white/90 backdrop-blur">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-3">
          <div className="flex items-center gap-3">
            <span className="grid h-10 w-10 place-items-center rounded-lg bg-brand text-white">
              <BriefcaseBusiness size={21} />
            </span>
            <div>
              <h1 className="text-lg font-semibold">Job Application Tracker</h1>
              <p className="text-sm text-slate-500">Dashboard, pipeline, and follow-ups</p>
            </div>
          </div>
          <button className="icon-button" onClick={onLogout} title="Log out">
            <LogOut size={18} />
            <span>Logout</span>
          </button>
        </div>
      </header>
      <DashboardPage />
    </div>
  );
}

