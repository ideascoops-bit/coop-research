defmodule CoopNetworkWeb.MemberController do
  alias Coop.Persistence

  @css """
    <style>
      table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 1rem;
      }
      th, td {
        border: 1px solid #ccc;
        padding: 0.5rem;
        text-align: left;
        vertical-align: top;
      }
      th {
        background: #f0f4f8;
      }
      .actions {
        white-space: normal;
      }
      .action-group {
        display: flex;
        flex-direction: column;
        gap: 0.75rem;
      }
      .action-group form,
      .action-group button {
        width: 100%;
        box-sizing: border-box;
        margin: 0;
      }
      .action-inline {
        display: flex;
        flex-direction: column;
        gap: 0.5rem;
        width: 100%;
      }
      .action-inline form,
      .action-inline button {
        width: 100%;
        box-sizing: border-box;
        margin: 0;
      }
      .action-inline input[type="number"],
      .action-inline select {
        width: 100%;
        padding: 0.5rem;
        box-sizing: border-box;
      }
      button {
        padding: 0.5rem 0.75rem;
        font-size: 0.9rem;
        cursor: pointer;
        width: 100%;
        box-sizing: border-box;
        margin-bottom: 0.25rem;
      }
      button.primary {
        background: #0056b3;
        color: white;
        border: none;
        border-radius: 4px;
      }
      button.secondary {
        background: #6c757d;
        color: white;
        border: none;
        border-radius: 4px;
      }
      .status-badge {
        font-weight: bold;
      }
      .status-active { color: #28a745; }
      .status-inactive { color: #dc3545; }
    </style>
  """

  def init(opts), do: opts

  def call(conn, :index), do: index(conn, %{})
  def call(conn, :show), do: show(conn, conn.path_params)
  def call(conn, :deactivate), do: deactivate(conn, conn.path_params)
  def call(conn, :reactivate), do: reactivate(conn, conn.path_params)
  def call(conn, :promote), do: promote(conn, conn.path_params)
  def call(conn, :add_class_b), do: add_class_b(conn, conn.path_params)
  def call(conn, _), do: Plug.Conn.resp(conn, 404, "Not found")

  def index(conn, _params) do
    csrf_token = Plug.CSRFProtection.get_csrf_token()

    members =
      :ets.tab2list(:members)
      |> Enum.map(fn {_id, member} -> member end)
      |> Enum.sort_by(& &1.name)

    rows =
      for member <- members do
        skills =
          if map_size(member.skills) > 0 do
            for {skill, level} <- member.skills do
              "<span>#{skill}: #{level}</span>"
            end
            |> Enum.join("<br />")
          else
            "<em>none</em>"
          end

        active_badge_class =
          if member.active?,
            do: "status-badge status-active",
            else: "status-badge status-inactive"

        active_text = if member.active?, do: "Active", else: "Inactive"
        action = if member.active?, do: "deactivate", else: "reactivate"
        action_label = if member.active?, do: "Deactivate", else: "Reactivate"

        action_class = if member.active?, do: "secondary", else: "primary"

        """
        <tr>
          <td>#{member.id}</td>
          <td><a href="/members/#{member.id}" style="font-weight: bold;">#{member.name}</a></td>
          <td>#{member.email}</td>
          <td>#{member.guild_tier}</td>
          <td>#{:erlang.float_to_binary(member.believability_score, decimals: 2)}</td>
          <td>#{member.class_a_shares}</td>
          <td>#{member.class_b_cents}</td>
          <td><span class="#{active_badge_class}">● #{active_text}</span></td>
          <td>#{skills}</td>
          <td class="actions">
            <div class="action-group">
              <form method="POST" action="/members/#{member.id}/#{action}">
                <input type="hidden" name="_csrf_token" value="#{csrf_token}" />
                <button type="submit" class="#{action_class}">#{action_label}</button>
              </form>
              <div class="action-inline">
                <form method="POST" action="/members/#{member.id}/promote">
                  <input type="hidden" name="_csrf_token" value="#{csrf_token}" />
                  <select name="tier">
                    <option value="apprentice">Apprentice</option>
                    <option value="journeyman">Journeyman</option>
                    <option value="craftsman">Craftsman</option>
                    <option value="master">Master</option>
                  </select>
                  <button type="submit" class="primary">Promote</button>
                </form>
              </div>
              <div class="action-inline">
                <form method="POST" action="/members/#{member.id}/add_class_b">
                  <input type="hidden" name="_csrf_token" value="#{csrf_token}" />
                  <input type="number" name="cents" placeholder="cents" min="0" />
                  <button type="submit" class="primary">Add Class B</button>
                </form>
              </div>
            </div>
          </td>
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
      <title>Members - Coop Network</title>
      <link rel="stylesheet" href="https://cdn.simplecss.org/simple.min.css" />
      #{@css}
    </head>
    <body>
      <header>
        <h1><a href="/" style="text-decoration: none; color: inherit;">Coop Network</a></h1>
        <nav>
          <a href="/">Home</a>
          <a href="/members" style="font-weight: bold;">Members</a>
          <a href="/rounds">Rounds</a>
          <a href="/nodes">Nodes</a>
        </nav>
      </header>
      <main>
        <section>
          <h2>Members</h2>
          <table>
            <thead>
              <tr>
                <th>ID</th><th>Name</th><th>Email</th><th>Guild Tier</th><th>Believability</th><th>Class A Shares</th><th>Class B Cents</th><th>Status</th><th>Skills</th><th>Actions</th>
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
    csrf_token = Plug.CSRFProtection.get_csrf_token()
    id = params["id"]

    case Persistence.load_member(id) do
      {:ok, member} ->
        skills_list =
          for {skill, level} <- member.skills do
            "<li>#{skill}: #{level}</li>"
          end
          |> Enum.join("\n")

        active_badge_class =
          if member.active?,
            do: "status-badge status-active",
            else: "status-badge status-inactive"

        active_text = if member.active?, do: "Active", else: "Inactive"
        action = if member.active?, do: "deactivate", else: "reactivate"
        action_label = if member.active?, do: "Deactivate Member", else: "Reactivate Member"
        action_class = if member.active?, do: "secondary", else: "primary"

        html = """
        <!DOCTYPE html>
        <html lang="en">
        <head>
          <meta charset="utf-8" />
          <meta name="viewport" content="width=device-width, initial-scale=1.0" />
          <title>Member #{member.name} - Coop Network</title>
          <link rel="stylesheet" href="https://cdn.simplecss.org/simple.min.css" />
          #{@css}
        </head>
        <body>
          <header>
            <h1><a href="/" style="text-decoration: none; color: inherit;">Coop Network</a></h1>
            <nav>
              <a href="/">Home</a>
              <a href="/members">Members</a>
              <a href="/rounds">Rounds</a>
              <a href="/nodes">Nodes</a>
            </nav>
          </header>
          <main>
            <section>
              <h2>Member: #{member.name}</h2>
              <table>
                <tr><th>ID</th><td>#{member.id}</td></tr>
                <tr><th>Node ID</th><td>#{member.node_id}</td></tr>
                <tr><th>Public Key</th><td>#{member.public_key}</td></tr>
                <tr><th>Email</th><td>#{member.email}</td></tr>
                <tr><th>Guild Tier</th><td>#{member.guild_tier}</td></tr>
                <tr><th>Believability</th><td>#{:erlang.float_to_binary(member.believability_score, decimals: 2)}</td></tr>
                <tr><th>Class A Shares</th><td>#{member.class_a_shares}</td></tr>
                <tr><th>Class B Cents</th><td>#{member.class_b_cents}</td></tr>
                <tr><th>Active?</th><td><span class="#{active_badge_class}">● #{active_text}</span></td></tr>
                <tr><th>Skills</th><td>
                  #{if map_size(member.skills) > 0 do
          "<ul>#{skills_list}</ul>"
        else
          "<em>none</em>"
        end}
                </td></tr>
              </table>

              <h3>Actions</h3>
              <div class="action-group">
                <form method="POST" action="/members/#{member.id}/#{action}">
                  <input type="hidden" name="_csrf_token" value="#{csrf_token}" />
                  <button type="submit" class="#{action_class}">#{action_label}</button>
                </form>
                <div class="action-inline">
                  <form method="POST" action="/members/#{member.id}/promote">
                    <input type="hidden" name="_csrf_token" value="#{csrf_token}" />
                    <select name="tier">
                      <option value="apprentice">Apprentice</option>
                      <option value="journeyman">Journeyman</option>
                      <option value="craftsman">Craftsman</option>
                      <option value="master">Master</option>
                    </select>
                    <button type="submit" class="primary">Promote</button>
                  </form>
                </div>
                <div class="action-inline">
                  <form method="POST" action="/members/#{member.id}/add_class_b">
                    <input type="hidden" name="_csrf_token" value="#{csrf_token}" />
                    <input type="number" name="cents" placeholder="cents" min="0" />
                    <button type="submit" class="primary">Add Class B Capital</button>
                  </form>
                </div>
              </div>

              <p><a href="/members">Back to members</a></p>
            </section>
          </main>
        </body>
        </html>
        """

        Plug.Conn.resp(conn, 200, html)

      {:error, :not_found} ->
        Plug.Conn.resp(conn, 404, "<h1>Member not found</h1><p><a href='/members'>Back</a></p>")
    end
  end

  def deactivate(conn, params) do
    id = params["id"]

    case Persistence.load_member(id) do
      {:ok, member} ->
        deactivated = Coop.Domain.Member.deactivate(member)
        Persistence.save_member(deactivated)
        Plug.Conn.send_resp(conn, 200, "<script>window.location.href='/members/#{id}';</script>")

      {:error, :not_found} ->
        Plug.Conn.resp(conn, 404, "<h1>Member not found</h1><p><a href='/members'>Back</a></p>")
    end
  end

  def reactivate(conn, params) do
    id = params["id"]

    case Persistence.load_member(id) do
      {:ok, member} ->
        reactivated = Coop.Domain.Member.reactivate(member)
        Persistence.save_member(reactivated)
        Plug.Conn.send_resp(conn, 200, "<script>window.location.href='/members/#{id}';</script>")

      {:error, :not_found} ->
        Plug.Conn.resp(conn, 404, "<h1>Member not found</h1><p><a href='/members'>Back</a></p>")
    end
  end

  def promote(conn, params) do
    id = params["id"]

    tier =
      case params["tier"] do
        "journey" -> :journey
        "journeyman" -> :journeyman
        "craftsman" -> :craftsman
        "master" -> :master
        _ -> :apprentice
      end

    case Persistence.load_member(id) do
      {:ok, member} ->
        promoted = Coop.Domain.Member.promote(member, tier)
        Persistence.save_member(promoted)
        Plug.Conn.send_resp(conn, 200, "<script>window.location.href='/members/#{id}';</script>")

      {:error, :not_found} ->
        Plug.Conn.resp(conn, 404, "<h1>Member not found</h1><p><a href='/members'>Back</a></p>")
    end
  end

  def add_class_b(conn, params) do
    id = params["id"]

    cents =
      case Integer.parse(params["cents"] || "") do
        {value, ""} when value >= 0 -> value
        _ -> nil
      end

    if is_nil(cents) do
      Plug.Conn.resp(conn, 400, "<h1>Invalid capital amount</h1>")
    else
      case Persistence.load_member(id) do
        {:ok, member} ->
          updated = Coop.Domain.Member.add_class_b_capital(member, cents)
          Persistence.save_member(updated)

          Plug.Conn.send_resp(
            conn,
            200,
            "<script>window.location.href='/members/#{id}';</script>"
          )

        {:error, :not_found} ->
          Plug.Conn.resp(conn, 404, "<h1>Member not found</h1><p><a href='/members'>Back</a></p>")
      end
    end
  end
end
