defmodule CoopNetworkWeb.CoopNodeController do
  alias Coop.Persistence

  def init(opts), do: opts

  def call(conn, :index), do: index(conn, %{})
  def call(conn, :show), do: show(conn, conn.path_params)
  def call(conn, _), do: Plug.Conn.resp(conn, 404, "Not found")

  def index(conn, _params) do
    nodes =
      :ets.tab2list(:coop_nodes)
      |> Enum.map(fn {_id, node} -> node end)
      |> Enum.sort_by(& &1.id)

    rows =
      for node <- nodes do
        dist = Coop.Domain.CoopNode.guild_tier_distribution(node)
        dist_list = Map.to_list(dist)
        dist_str = dist_list |> Enum.map(fn {tier, count} -> "#{inspect(tier)}: #{count}" end) |> Enum.join(", ")

        """
        <tr>
          <td>#{node.id}</td>
          <td><a href="/nodes/#{node.id}">#{node.name}</a></td>
          <td>#{node.escrow_round_id}</td>
          <td>#{inspect(node.status)}</td>
          <td>#{Coop.Domain.CoopNode.founding_member_count(node)}</td>
          <td>#{dist_str}</td>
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
      <title>Nodes - Coop Network</title>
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
          <h2>Coop Nodes</h2>
          <table>
            <thead>
              <tr>
                <th>ID</th><th>Name</th><th>Escrow Round</th><th>Status</th><th>Founding Members</th><th>Tier Distribution</th>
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
    case Persistence.load_node(id) do
      {:ok, node} ->
        members_list =
          for member <- node.founding_members do
            "<li>#{member.name} (#{member.email}) - #{member.guild_tier}</li>"
          end
        |> Enum.join("\n")

        html = """
        <!DOCTYPE html>
        <html lang="en">
        <head>
          <meta charset="utf-8" />
          <meta name="viewport" content="width=device-width, initial-scale=1.0" />
          <title>Node #{node.name} - Coop Network</title>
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
              <h2>Coop Node: #{node.name}</h2>
              <table>
                <tr><th>ID</th><td>#{node.id}</td></tr>
                <tr><th>Escrow Round</th><td>#{node.escrow_round_id}</td></tr>
                <tr><th>Status</th><td>#{node.status}</td></tr>
                <tr><th>Activated At</th><td>#{node.activated_at}</td></tr>
                <tr><th>Founding Members</th><td><ul>#{members_list}</ul></td></tr>
              </table>
              <p><a href="/nodes">Back to nodes</a></p>
            </section>
          </main>
        </body>
        </html>
        """
        Plug.Conn.resp(conn, 200, html)

      {:error, :not_found} ->
        Plug.Conn.resp(conn, 404, "<h1>Coop node not found</h1><p><a href='/nodes'>Back</a></p>")
    end
  end
end
