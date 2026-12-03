defmodule CoopNetworkWeb do
  @moduledoc """
  The entry point for defining your web interface in Phoenix.

  This module is used to define helper macros and convenience functions
  used throughout your web interface.
  """

  def __using__(which) when is_atom(which) do
    apply(__MODULE__, which, [])
  end

  def view do
    quote do
      use Phoenix.View

      import CoopNetworkWeb.Router.Helpers
      import CoopNetworkWeb.ErrorHelpers
      import CoopNetworkWeb.GetText
    end
  end

  def controller do
    quote do
      use Phoenix.Controller

      import CoopNetworkWeb.Router.Helpers
      import CoopNetworkWeb.GetText
    end
  end

  def router do
    quote do
      use Phoenix.Router
    end
  end
end
