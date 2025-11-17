import { useState } from "react";

export default function Agendar() {
  const [form, setForm] = useState({
    tema: "",
    responsavel: "",
    data_inicio: "",
    data_fim: "",
  });

  const [mensagem, setMensagem] = useState(null);
  const [erro, setErro] = useState(null);
  const [loading, setLoading] = useState(false);

  function atualizarForm(campo, valor) {
    setForm((prev) => ({ ...prev, [campo]: valor }));
  }

  async function enviarFormulario(e) {
    e.preventDefault();
    setLoading(true);
    setErro(null);
    setMensagem(null);

    try {
      const resposta = await fetch("/api/reunioes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(form),
      });

      const dados = await resposta.json();

      if (!resposta.ok) {
        setErro(dados.erro || "Erro ao agendar.");
        return;
      }

      setMensagem("Reunião agendada com sucesso!");
      setForm({
        tema: "",
        responsavel: "",
        data_inicio: "",
        data_fim: "",
      });
    } catch (e) {
      setErro("Erro ao conectar com o servidor.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="max-w-xl mx-auto bg-white dark:bg-gray-800 p-6 rounded-xl shadow-lg">

      <h2 className="text-2xl font-bold mb-4 text-gray-900 dark:text-gray-100">
        Agendar Reunião
      </h2>

      {/* MENSAGENS */}
      {erro && (
        <div className="mb-3 p-3 bg-red-600 text-white rounded">{erro}</div>
      )}
      {mensagem && (
        <div className="mb-3 p-3 bg-green-600 text-white rounded">{mensagem}</div>
      )}

      <form onSubmit={enviarFormulario} className="flex flex-col gap-4">

        {/* TEMA */}
        <div>
          <label className="block text-gray-700 dark:text-gray-300">Tema</label>
          <input
            type="text"
            className="w-full p-2 rounded bg-gray-200 dark:bg-gray-700 text-gray-900 dark:text-gray-100"
            value={form.tema}
            onChange={(e) => atualizarForm("tema", e.target.value)}
            required
          />
        </div>

        {/* RESPONSÁVEL */}
        <div>
          <label className="block text-gray-700 dark:text-gray-300">Responsável</label>
          <input
            type="text"
            className="w-full p-2 rounded bg-gray-200 dark:bg-gray-700 text-gray-900 dark:text-gray-100"
            value={form.responsavel}
            onChange={(e) => atualizarForm("responsavel", e.target.value)}
            required
          />
        </div>

        {/* DATA INÍCIO */}
        <div>
          <label className="block text-gray-700 dark:text-gray-300">
            Data e Hora de Início
          </label>
          <input
            type="datetime-local"
            className="w-full p-2 rounded bg-gray-200 dark:bg-gray-700 text-gray-900 dark:text-gray-100"
            value={form.data_inicio}
            onChange={(e) => atualizarForm("data_inicio", e.target.value)}
            required
          />
        </div>

        {/* DATA FIM */}
        <div>
          <label className="block text-gray-700 dark:text-gray-300">
            Data e Hora de Fim
          </label>
          <input
            type="datetime-local"
            className="w-full p-2 rounded bg-gray-200 dark:bg-gray-700 text-gray-900 dark:text-gray-100"
            value={form.data_fim}
            onChange={(e) => atualizarForm("data_fim", e.target.value)}
            required
          />
        </div>

        {/* BOTÃO */}
        <button
          disabled={loading}
          className="bg-blue-600 hover:bg-blue-700 transition text-white p-3 rounded font-semibold"
        >
          {loading ? "Agendando..." : "Agendar Reunião"}
        </button>
      </form>
    </div>
  );
}
