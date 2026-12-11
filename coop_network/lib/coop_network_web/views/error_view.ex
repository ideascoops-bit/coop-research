defmodule CoopNetworkWeb.ErrorView do
  @moduledoc false

  def render("403.html", _assigns), do: "403 Forbidden: invalid CSRF token"
  def render("401.html", _assigns), do: "401 Unauthorized"
  def render("404.html", _assigns), do: "404 Not Found"
  def render("500.html", _assigns), do: "500 Internal Server Error"
  def render(template, _assigns), do: Phoenix.Controller.status_message_from_template(template)
end
