import { Home, Calendar, History, PlusCircle } from "lucide-react";
import { Link } from "react-router-dom";

export default function Sidebar({ isOpen }) {
  return (
    <aside
      className={`bg-white dark:bg-gray-800 border-r border-gray-300 dark:border-gray-700 h-full p-4 transition-all duration-300 ${
        isOpen ? "w-64" : "w-16"
      }`}
    >
      <div className="flex flex-col gap-6">
        <div className="text-xl font-bold text-gray-800 dark:text-gray-200">
          {isOpen ? "Cooperativa" : "C"}
        </div>

        <nav className="flex flex-col gap-4 text-gray-700 dark:text-gray-300">
          <Link
            to="/"
            className="flex items-center gap-3 hover:text-blue-600 dark:hover:text-blue-400"
          >
            <Home size={20} />
            {isOpen && "Dashboard"}
          </Link>

          <Link
            to="/agendar"
            className="flex items-center gap-3 hover:text-blue-600 dark:hover:text-blue-400"
          >
            <PlusCircle size={20} />
            {isOpen && "Agendar"}
          </Link>

          <Link
            to="/futuras"
            className="flex items-center gap-3 hover:text-blue-600 dark:hover:text-blue-400"
          >
            <Calendar size={20} />
            {isOpen && "Futuras"}
          </Link>

          <Link
            to="/historico"
            className="flex items-center gap-3 hover:text-blue-600 dark:hover:text-blue-400"
          >
            <History size={20} />
            {isOpen && "Histórico"}
          </Link>
        </nav>
      </div>
    </aside>
  );
}
