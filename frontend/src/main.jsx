import React, { useState } from "react";
import ReactDOM from "react-dom/client";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { App } from "./App.jsx";
import "./styles/index.css";

const queryClient = new QueryClient();

function Root() {
  const [token, setToken] = useState(localStorage.getItem("token"));

  const saveToken = (nextToken) => {
    localStorage.setItem("token", nextToken);
    setToken(nextToken);
  };

  const logout = () => {
    localStorage.removeItem("token");
    setToken(null);
  };

  return (
    <QueryClientProvider client={queryClient}>
      <App token={token} onLogin={saveToken} onLogout={logout} />
    </QueryClientProvider>
  );
}

ReactDOM.createRoot(document.getElementById("root")).render(<Root />);

