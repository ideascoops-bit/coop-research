defmodule CoopNetworkWeb.Router do
  use Phoenix.Router

  scope "/", CoopNetworkWeb do
    get("/", PageController, :index)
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
