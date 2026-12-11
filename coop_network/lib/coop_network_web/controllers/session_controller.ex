defmodule CoopNetworkWeb.SessionController do
  import Plug.Conn

  def init(opts), do: opts

  def call(conn, :new), do: new(conn)
  def call(conn, :create), do: create(conn)
  def call(conn, :delete), do: delete(conn)

  def new(conn) do
    token = Plug.CSRFProtection.get_csrf_token()

    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head><meta charset="utf-8" /><title>Demo Admin Login</title></head>
    <body>
      <h1>Demo Admin Login</h1>
      <form method="POST" action="/login">
        <input type="hidden" name="_csrf_token" value="#{token}" />
        <label>Password <input type="password" name="password" autocomplete="current-password" /></label>
        <button type="submit">Login</button>
      </form>
    </body>
    </html>
    """

    Plug.Conn.resp(conn, 200, html)
  end

  def create(conn) do
    password = conn.params["password"] || ""
    configured = System.get_env("DEMO_ADMIN_PASSWORD") || ""

    if CoopNetworkWeb.DemoAuth.credentials_configured?() and
         Plug.Crypto.secure_compare(password, configured) do
      conn
      |> put_session("demo_admin", true)
      |> put_resp_header("location", "/members")
      |> Plug.Conn.send_resp(303, "")
    else
      conn
      |> put_resp_content_type("text/plain")
      |> send_resp(401, "Invalid demo admin password")
    end
  end

  def delete(conn) do
    conn
    |> clear_session()
    |> put_resp_header("location", "/")
    |> Plug.Conn.send_resp(303, "")
  end
end
