import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Layout from "./components/Layout";
import Dashboard from "./pages/Dashboard";
import Futuras from "./pages/Futuras";
import Historico from "./pages/Historico";
import Agendar from "./pages/Agendar";

export default function App() {
  return (
    <Router>
      <Layout>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/futuras" element={<Futuras />} />
          <Route path="/historico" element={<Historico />} />
          <Route path="/agendar" element={<Agendar />} />
        </Routes>
      </Layout>
    </Router>
  );
}
