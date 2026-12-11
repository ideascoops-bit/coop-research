defmodule CoopNetworkWeb.Router do
  use Phoenix.Router

  pipeline :browser do
    plug(:accepts, ["html"])
    plug(:fetch_session)
    plug(:protect_from_forgery)
  end

  pipeline :admin do
    plug(CoopNetworkWeb.DemoAuth, :require_admin)
  end

  scope "/", CoopNetworkWeb do
    pipe_through(:browser)

    get("/", PageController, :index)
    get("/login", SessionController, :new)
    post("/login", SessionController, :create)
    post("/logout", SessionController, :delete)
  end

  scope "/", CoopNetworkWeb do
    pipe_through([:browser, :admin])

    get("/members", MemberController, :index)
    get("/members/:id", MemberController, :show)

    # Member lifecycle actions (POST)
    post("/members/:id/deactivate", MemberController, :deactivate)
    post("/members/:id/reactivate", MemberController, :reactivate)
    post("/members/:id/promote", MemberController, :promote)
    post("/members/:id/add_class_b", MemberController, :add_class_b)

    get("/rounds", RoundController, :index)
    get("/rounds/:id", RoundController, :show)
    get("/nodes", CoopNodeController, :index)
    get("/nodes/:id", CoopNodeController, :show)
    get("/economics", EconomicController, :index)

    # Favicon - return 204 No Content
    get("/favicon.ico", PageController, :favicon)

    # Catch-all 404
    get("/*path", PageController, :not_found)
  end
end
