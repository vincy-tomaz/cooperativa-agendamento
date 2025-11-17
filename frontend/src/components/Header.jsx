import { Menu, Sun, Moon } from "lucide-react";

export default function Header({ onToggleSidebar, theme, onToggleTheme }) {
  return (
    <header className="w-full h-16 px-6 flex items-center justify-between bg-white dark:bg-gray-800 shadow-md transition-colors">
      <button onClick={onToggleSidebar}>
        <Menu size={26} className="text-gray-700 dark:text-gray-300" />
      </button>

      <h1 className="text-lg font-semibold text-gray-800 dark:text-gray-200">
        Sistema de Agendamentos
      </h1>

      <button onClick={onToggleTheme}>
        {theme === "light" ? (
          <Moon size={22} className="text-gray-700 dark:text-gray-300" />
        ) : (
          <Sun size={22} className="text-yellow-400" />
        )}
      </button>
    </header>
  );
}
