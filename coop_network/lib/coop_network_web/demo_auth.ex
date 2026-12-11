defmodule CoopNetworkWeb.DemoAuth do
  import Plug.Conn

  @development_secret String.duplicate("coop-network-development-only-", 8)

  def init(opts), do: opts

  def call(conn, _opts), do: require_admin(conn, [])

  def credentials_configured? do
    password = System.get_env("DEMO_ADMIN_PASSWORD")
    secret_key_base = System.get_env("SECRET_KEY_BASE")

    endpoint_secret =
      :coop_network
      |> Application.get_env(CoopNetworkWeb.Endpoint, [])
      |> Keyword.get(:secret_key_base)

    is_binary(password) and password != "" and is_binary(secret_key_base) and
      byte_size(secret_key_base) >= 64 and secret_key_base != @development_secret and
      endpoint_secret == secret_key_base
  end

  def require_admin(conn, _opts) do
    cond do
      not credentials_configured?() ->
        conn
        |> put_resp_content_type("text/plain")
        |> send_resp(
          503,
          "Mutation routes disabled: set DEMO_ADMIN_PASSWORD and a loaded SECRET_KEY_BASE"
        )
        |> halt()

      get_session(conn, "demo_admin") == true ->
        conn

      true ->
        conn
        |> put_resp_content_type("text/plain")
        |> send_resp(401, "Admin login required")
        |> halt()
    end
  end

  def authenticated?(conn), do: get_session(conn, "demo_admin") == true
end
