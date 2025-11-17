import { useState, useEffect } from "react";
import Sidebar from "./Sidebar";
import Header from "./Header";

export default function Layout({ children }) {
  const [isOpen, setIsOpen] = useState(true);
  const [theme, setTheme] = useState("light");

  // Alternância de tema
  useEffect(() => {
    if (theme === "dark") {
      document.documentElement.classList.add("dark");
    } else {
      document.documentElement.classList.remove("dark");
    }
  }, [theme]);

  return (
    <div className="flex h-screen bg-gray-100 dark:bg-gray-900 transition-colors">
      <Sidebar isOpen={isOpen} />

      <div className="flex flex-col w-full">
        <Header
          onToggleSidebar={() => setIsOpen(!isOpen)}
          theme={theme}
          onToggleTheme={() =>
            setTheme(theme === "light" ? "dark" : "light")
          }
        />

        <main className="p-6 text-gray-900 dark:text-gray-200">
          {children}
        </main>
      </div>
    </div>
  );
}
