defmodule CoopNetworkWeb.EconomicController do
  alias Coop.EconomicEngine

  def init(opts), do: opts

  def call(conn, :index), do: index(conn, %{})
  def call(conn, _), do: Plug.Conn.resp(conn, 404, "Not found")

  def index(conn, _params) do
    state = EconomicEngine.new()

    stepped =
      Enum.reduce(1..5, state, fn _year, current ->
        EconomicEngine.step_year(current)
      end)

    gross_revenue = EconomicEngine.calculate_gross_revenue(state)

    allocations = EconomicEngine.calculate_allocations(gross_revenue, state.allocation_vector)

    allocation_rows =
      for {key, amount} <- allocations do
        """
        <tr><td>#{key}</td><td>#{percentage_label(key)}</td><td>$#{format_money(amount)}</td></tr>
        """
      end
      |> Enum.join("\n")

    physician =
      stepped.physicians
      |> Map.values()
      |> List.first()

    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="utf-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      <title>Economic Engine - Coop Network</title>
      <link rel="stylesheet" href="https://cdn.simplecss.org/simple.min.css" />
    </head>
    <body>
      <header>
        <h1><a href="/">Coop Network</a></h1>
        <nav>
          <a href="/">Home</a>
          <a href="/members">Members</a>
          <a href="/rounds">Rounds</a>
          <a href="/nodes">Nodes</a>
          <a href="/economics">Economics</a>
        </nav>
      </header>
      <main>
        <section>
          <h2>Economic Engine</h2>
          <p>Baseline: #{state.member_families} families at $#{format_money(state.monthly_dues)} per month.</p>
          <p><strong>Annual gross revenue:</strong> $#{format_money(gross_revenue)}</p>
          <table>
            <thead><tr><th>Allocation</th><th>Share</th><th>Annual Amount</th></tr></thead>
            <tbody>#{allocation_rows}</tbody>
          </table>
          <h3>Five-Year Physician Projection</h3>
          <p>Escrow: $#{format_money(physician.escrow_balance)}</p>
          <p>Retirement equity: $#{format_money(physician.retirement_equity)}</p>
          <p>Treasury: $#{format_money(stepped.treasury_balance)}</p>
          <p>Patient rebates: $#{format_money(stepped.cumulative_patient_rebates)}</p>
          <p>Practitioner dividends: $#{format_money(stepped.cumulative_practitioner_dividends)}</p>
        </section>
      </main>
    </body>
    </html>
    """

    Plug.Conn.resp(conn, 200, html)
  end

  defp percentage_label(:clinical_ops), do: "62%"
  defp percentage_label(:treasury_reserve), do: "14%"
  defp percentage_label(:health_corps), do: "12%"
  defp percentage_label(:indemnity_escrow), do: "8%"
  defp percentage_label(:excess_insurance), do: "4%"

  defp format_money(cents) when cents < 0, do: "-" <> format_money(-cents)

  defp format_money(cents) do
    cents
    |> EconomicEngine.dollars()
    |> round()
    |> Integer.to_string()
    |> String.graphemes()
    |> Enum.reverse()
    |> Enum.chunk_every(3)
    |> Enum.join(",")
    |> String.reverse()
  end
end
