defmodule CoopNetworkWeb.PageController do
  def init(opts), do: opts

  def call(conn, :index), do: index(conn, %{})
  def call(conn, :favicon), do: favicon(conn, %{})
  def call(conn, :not_found), do: not_found(conn, %{"path" => []})
  def call(conn, _), do: Plug.Conn.resp(conn, 404, "Not found")

  def index(conn, _params) do
    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="utf-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      <title>Coop Network</title>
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
          <h2>Welcome to Coop Network</h2>
          <p>A local-first, federated cooperative network built on the BEAM VM.</p>
          <ul>
            <li><a href="/members">View Members</a></li>
            <li><a href="/rounds">View Escrow Rounds</a></li>
            <li><a href="/nodes">View Coop Nodes</a></li>
          </ul>
        </section>
      </main>
    </body>
    </html>
    """
    Plug.Conn.resp(conn, 200, html)
  end

  def favicon(conn, _params) do
    Plug.Conn.resp(conn, 204, "")
  end

  def not_found(conn, _params) do
    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="utf-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      <title>404 Not Found - Coop Network</title>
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
          <h2>404 Not Found</h2>
          <p>The page you're looking for doesn't exist.</p>
          <p><a href="/">Return home</a></p>
        </section>
      </main>
      <footer>
        <p>Coop Network &mdash; Built with Elixir, OTP, and Phoenix</p>
      </footer>
    </body>
    </html>
    """
    Plug.Conn.resp(conn, 404, html)
  end
end
