defmodule CoopNetworkWeb.RoundController do
  alias Coop.Persistence

  def init(opts), do: opts

  def call(conn, :index), do: index(conn, %{})
  def call(conn, :show), do: show(conn, conn.path_params)
  def call(conn, _), do: Plug.Conn.resp(conn, 404, "Not found")

  def index(conn, _params) do
    rounds =
      :ets.tab2list(:escrow_rounds)
      |> Enum.map(fn {_id, round} -> round end)
      |> Enum.sort_by(& &1.id)

    rows =
      for round <- rounds do
        """
        <tr>
          <td>#{round.id}</td>
          <td>#{round.node_id}</td>
          <td>#{round.target_cents}</td>
          <td>#{round.pledged_cents}</td>
          <td>#{round.current_state}</td>
          <td>#{round.deadline}</td>
        </tr>
        """
      end
      |> Enum.join("\n")

    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="utf-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      <title>Rounds - Coop Network</title>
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
        </nav>
      </header>
      <main>
        <section>
          <h2>Escrow Rounds</h2>
          <table>
            <thead>
              <tr>
                <th>ID</th><th>Node ID</th><th>Target (cents)</th><th>Pledged (cents)</th><th>Status</th><th>Deadline</th>
              </tr>
            </thead>
            <tbody>
              #{rows}
            </tbody>
          </table>
        </section>
      </main>
    </body>
    </html>
    """
    Plug.Conn.resp(conn, 200, html)
  end

  def show(conn, params) do
    id = params["id"]
    case Persistence.load_round(id) do
      {:ok, round} ->
        milestones_list =
          for m <- round.milestones do
            verified_tag = if m.verified?, do: " ✓", else: " ○"
            "<li>#{m.id}: #{m.description} - #{m.payout_cents} cents (believability >= #{m.required_believability})#{verified_tag}</li>"
          end
        |> Enum.join("\n")

        html = """
        <!DOCTYPE html>
        <html lang="en">
        <head>
          <meta charset="utf-8" />
          <meta name="viewport" content="width=device-width, initial-scale=1.0" />
          <title>Round #{round.id} - Coop Network</title>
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
            </nav>
          </header>
          <main>
            <section>
              <h2>Escrow Round: #{round.id}</h2>
              <table>
                <tr><th>ID</th><td>#{round.id}</td></tr>
                <tr><th>Node ID</th><td>#{round.node_id}</td></tr>
                <tr><th>Target</th><td>#{round.target_cents} cents</td></tr>
                <tr><th>Pledged</th><td>#{round.pledged_cents} cents</td></tr>
                <tr><th>Status</th><td>#{round.current_state}</td></tr>
                <tr><th>Deadline</th><td>#{round.deadline}</td></tr>
                <tr><th>Milestones</th><td><ul>#{milestones_list}</ul></td></tr>
              </table>
              <p><a href="/rounds">Back to rounds</a></p>
            </section>
          </main>
        </body>
        </html>
        """
        Plug.Conn.resp(conn, 200, html)

      {:error, :not_found} ->
        Plug.Conn.resp(conn, 404, "<h1>Round not found</h1><p><a href='/rounds'>Back</a></p>")
    end
  end
end
