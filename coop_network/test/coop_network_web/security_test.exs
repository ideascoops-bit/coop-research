defmodule CoopNetworkWeb.SecurityTest do
  use ExUnit.Case, async: false

  alias CoopNetworkWeb.DemoAuth
  alias CoopNetworkWeb.Endpoint
  alias CoopNetworkWeb.SessionController

  setup do
    old_password = System.get_env("DEMO_ADMIN_PASSWORD")
    old_secret = System.get_env("SECRET_KEY_BASE")

    old_endpoint_secret =
      Application.get_env(:coop_network, Endpoint, [])
      |> Keyword.get(:secret_key_base)

    on_exit(fn ->
      restore_env("DEMO_ADMIN_PASSWORD", old_password)
      restore_env("SECRET_KEY_BASE", old_secret)

      endpoint_config =
        Application.get_env(:coop_network, Endpoint, [])
        |> Keyword.put(:secret_key_base, old_endpoint_secret)

      Application.put_env(:coop_network, Endpoint, endpoint_config)
    end)

    :ok
  end

  test "mutation credentials are disabled without password and secret" do
    System.delete_env("DEMO_ADMIN_PASSWORD")
    System.delete_env("SECRET_KEY_BASE")

    assert DemoAuth.credentials_configured?() == false

    conn =
      Plug.Test.conn(:get, "/members/m1")
      |> Plug.Test.init_test_session(%{})
      |> DemoAuth.require_admin([])

    assert conn.halted
    assert conn.status == 503
  end

  test "configured credentials require a demo-admin session" do
    secret = String.duplicate("s", 64)
    System.put_env("DEMO_ADMIN_PASSWORD", "test-password")
    System.put_env("SECRET_KEY_BASE", secret)

    endpoint_config =
      Application.get_env(:coop_network, Endpoint, [])
      |> Keyword.put(:secret_key_base, secret)

    Application.put_env(:coop_network, Endpoint, endpoint_config)

    assert DemoAuth.credentials_configured?()

    unauthenticated =
      Plug.Test.conn(:get, "/members/m1")
      |> Plug.Test.init_test_session(%{})
      |> DemoAuth.require_admin([])

    assert unauthenticated.halted
    assert unauthenticated.status == 401

    authenticated =
      Plug.Test.conn(:get, "/members/m1")
      |> Plug.Test.init_test_session(%{"demo_admin" => true})
      |> DemoAuth.require_admin([])

    refute authenticated.halted
  end

  test "login succeeds only with the configured admin password" do
    secret = String.duplicate("s", 64)
    System.put_env("DEMO_ADMIN_PASSWORD", "test-password")
    System.put_env("SECRET_KEY_BASE", secret)

    endpoint_config =
      Application.get_env(:coop_network, Endpoint, [])
      |> Keyword.put(:secret_key_base, secret)

    Application.put_env(:coop_network, Endpoint, endpoint_config)

    success =
      Plug.Test.conn(:post, "/login")
      |> Plug.Test.init_test_session(%{})
      |> Map.put(:params, %{"password" => "test-password"})
      |> SessionController.create()

    assert success.status == 303
    assert Plug.Conn.get_resp_header(success, "location") == ["/members"]
    assert Plug.Conn.get_session(success, "demo_admin") == true

    failure =
      Plug.Test.conn(:post, "/login")
      |> Plug.Test.init_test_session(%{})
      |> Map.put(:params, %{"password" => "wrong-password"})
      |> SessionController.create()

    assert failure.status == 401
  end

  test "environment secret must match the loaded endpoint secret" do
    System.put_env("DEMO_ADMIN_PASSWORD", "test-password")
    System.put_env("SECRET_KEY_BASE", String.duplicate("a", 64))

    endpoint_config =
      Application.get_env(:coop_network, Endpoint, [])
      |> Keyword.put(:secret_key_base, String.duplicate("b", 64))

    Application.put_env(:coop_network, Endpoint, endpoint_config)

    refute DemoAuth.credentials_configured?()
  end

  test "POST without CSRF token returns forbidden" do
    assert_raise Plug.CSRFProtection.InvalidCSRFTokenError, fn ->
      Plug.Test.conn(:post, "/members/m1/deactivate")
      |> Endpoint.call([])
    end
  end

  test "valid CSRF token with no admin session rejects mutation as unauthorized" do
    secret = String.duplicate("s", 64)
    System.put_env("DEMO_ADMIN_PASSWORD", "test-password")
    System.put_env("SECRET_KEY_BASE", secret)

    endpoint_config =
      Application.get_env(:coop_network, Endpoint, [])
      |> Keyword.put(:secret_key_base, secret)

    Application.put_env(:coop_network, Endpoint, endpoint_config)

    login_page =
      Plug.Test.conn(:get, "/login")
      |> Endpoint.call([])

    csrf = csrf_token(login_page)
    csrf_state = Plug.CSRFProtection.dump_state()
    body = URI.encode_query(%{"_csrf_token" => csrf})

    mutation =
      Plug.Test.conn(:post, "/members/m1/deactivate", body)
      |> Plug.Conn.put_req_header("content-type", "application/x-www-form-urlencoded")
      |> Plug.Test.init_test_session(%{"_csrf_token" => csrf_state})
      |> then(fn conn ->
        Plug.CSRFProtection.load_state(secret, csrf_state)
        conn
      end)
      |> Endpoint.call([])

    assert mutation.status == 401
  end

  test "login cookie authorizes member pages and logout clears the browser session" do
    secret = String.duplicate("s", 64)
    System.put_env("DEMO_ADMIN_PASSWORD", "test-password")
    System.put_env("SECRET_KEY_BASE", secret)

    endpoint_config =
      Application.get_env(:coop_network, Endpoint, [])
      |> Keyword.put(:secret_key_base, secret)

    Application.put_env(:coop_network, Endpoint, endpoint_config)

    csrf = Plug.CSRFProtection.get_csrf_token()
    csrf_state = Plug.CSRFProtection.dump_state()
    body = URI.encode_query(%{"_csrf_token" => csrf, "password" => "test-password"})

    login =
      Plug.Test.conn(:post, "/login", body)
      |> Plug.Conn.put_req_header("content-type", "application/x-www-form-urlencoded")
      |> Plug.Test.init_test_session(%{"_csrf_token" => csrf_state})
      |> then(fn conn ->
        Plug.CSRFProtection.load_state(secret, csrf_state)
        conn
      end)
      |> Endpoint.call([])

    assert login.status == 303
    login_cookie = response_cookie(login)
    assert elem(login_cookie, 0) == "_coop_network_session"

    members =
      Plug.Test.conn(:get, "/members")
      |> Plug.Conn.put_req_header("cookie", cookie_header(login_cookie))
      |> then(fn conn ->
        Plug.CSRFProtection.load_state(secret, csrf_state)
        conn
      end)
      |> Endpoint.call([])

    assert members.status == 200

    logout_body = URI.encode_query(%{"_csrf_token" => csrf})

    logout =
      Plug.Test.conn(:post, "/logout", logout_body)
      |> Plug.Conn.put_req_header("content-type", "application/x-www-form-urlencoded")
      |> Plug.Conn.put_req_header("cookie", cookie_header(login_cookie))
      |> then(fn conn ->
        Plug.CSRFProtection.load_state(secret, csrf_state)
        conn
      end)
      |> Endpoint.call([])

    assert logout.status == 303
    logout_cookie = response_cookie(logout)
    assert elem(logout_cookie, 0) == elem(login_cookie, 0)
    refute logout_cookie == login_cookie

    logged_out_members =
      Plug.Test.conn(:get, "/members")
      |> Plug.Conn.put_req_header("cookie", cookie_header(logout_cookie))
      |> Endpoint.call([])

    assert logged_out_members.status == 401
  end

  test "member pages require the demo-admin gate" do
    System.delete_env("DEMO_ADMIN_PASSWORD")
    System.delete_env("SECRET_KEY_BASE")

    conn =
      Plug.Test.conn(:get, "/members")
      |> Endpoint.call([])

    assert conn.status == 503
  end

  defp restore_env(name, nil), do: System.delete_env(name)
  defp restore_env(name, value), do: System.put_env(name, value)

  defp csrf_token(conn) do
    case Regex.run(~r/name="_csrf_token" value="([^"]+)"/, conn.resp_body,
           capture: :all_but_first
         ) do
      [token] -> token
      nil -> raise "CSRF token not found in response"
    end
  end

  defp response_cookie(conn) do
    conn
    |> Plug.Conn.get_resp_header("set-cookie")
    |> Enum.find_value(fn header ->
      header
      |> String.split(";", parts: 2)
      |> hd()
      |> String.split("=", parts: 2)
      |> case do
        [name, value] when name == "_coop_network_session" -> {name, value}
        _ -> nil
      end
    end)
    |> case do
      nil -> flunk("session cookie not found in response")
      cookie -> cookie
    end
  end

  defp cookie_header({name, value}), do: name <> "=" <> value
end
